import collections
from dataclasses import dataclass
from typing import TYPE_CHECKING, Iterable, Iterator, List, Optional

import concurrent.futures
import dataclasses
import datetime
import os
import click
import uuid
import logging
import rfc8785
import requests
import dacite
import json

if TYPE_CHECKING:
    from _typeshed import DataclassInstance

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(message)s",
    datefmt="%Y-%m-%d %H:%M:%S"
)

logger = logging.getLogger(__name__)

JSON_INDENT = 4

# UUID namespace used when calculating object IDs
UUID_NAMESPACE = 'f8abb81f-8c6b-45b0-b315-14efbd7f4322'

DEFAULT_DOWNLOAD_DIR = '.'
DEFAULT_STIX_BUNDLE_FILENAME = 'stix2-bundle.json'

DEFAULT_GENERATE_ONE_BUNDLE_PER_ID = True
DEFAULT_GENERATE_ONE_BUNDLE_PER_TYPE = True

DEFAULT_SKIP_EXISTING = False
DEFAULT_FORCE_OVERWRITE = False
DATASETS_ARE_ENABLED_BY_DEFAULT = False

DEFAULT_INCLUDE_REVOKED = False
DEFAULT_INCLUDE_DEPRECATED = False

DEFAULT_REVOCATION_KEYS = [
    'revoked'
]

DEFAULT_DEPRECATION_KEYS = [
    'x_mitre_deprecated'
]

# Statuses that mean that an object is deprecated (e.g. in MITRE CAPEC)
DEFAULT_DEPRECATION_VALUES = {
    'x_capec_status': {'Deprecated', 'Obsolete'},
}

DOWNLOAD_TIMEOUT = (10, 60) # connect and read timeouts in seconds


class JSONEncoder(json.JSONEncoder):
    """
    JSON encoder with support for dataclasses, sets, datetime.date, datetime.datetime
    """
    def default(self, o):
        if dataclasses.is_dataclass(o) and not isinstance(o, type):
            return dataclasses.asdict(o)
        elif isinstance(o, set):
            return sorted(o)
        elif isinstance(o, (datetime.date, datetime.datetime)):
            return o.isoformat()
        return super().default(o)


@dataclass()
class Dataset:
    name: str
    short_name: str
    path: str
    url: Optional[str] = None
    enabled: Optional[bool] = DATASETS_ARE_ENABLED_BY_DEFAULT

    def get_local_path(self, base_dir: Optional[str] = DEFAULT_DOWNLOAD_DIR) -> str:
        return os.path.join(base_dir or DEFAULT_DOWNLOAD_DIR, self.short_name, DEFAULT_STIX_BUNDLE_FILENAME)

    def download(self, path: str, skip_existing: bool = DEFAULT_SKIP_EXISTING, force_overwrite: bool = DEFAULT_FORCE_OVERWRITE) -> None:
        """
        Download the dataset's STIX 2 bundle to the specified path.

        An existing file is only replaced if its content has changed, or if force_overwrite is set.

        Raises OSError if the download fails, or if the response isn't a STIX 2 bundle (requests' exceptions are
        subclasses of OSError). Any existing file is left untouched on failure.
        """
        # Optionally skip the download if a file already exists at the specified path - and we don't care if it's changed since the last time that we checked
        if skip_existing and os.path.exists(path):
            logger.info(f"Skipping download for {self.name} - file already exists at {path}")
            return

        # We can only download files that we know about
        if not self.url:
            logger.error(f"No URL specified for {self.name} - skipping download")
            return

        logger.info(f"Downloading {self.name} to {path}")
        response = requests.get(self.url, timeout=DOWNLOAD_TIMEOUT)
        response.raise_for_status()

        data = response.json()
        if not isinstance(data, dict) or data.get('type') != 'bundle' or not data.get('objects'):
            raise OSError(f"Not a STIX 2 bundle, or bundle is empty: {self.url}")

        os.makedirs(os.path.dirname(path) or '.', exist_ok=True)

        # Write to a temporary file in the same directory so that the final move is atomic
        tmp_path = f'{path}.{uuid.uuid4().hex}.tmp'
        try:
            with open(tmp_path, 'x') as tmp_file:
                json.dump(data, tmp_file, indent=JSON_INDENT)
                tmp_file.flush()
                os.fsync(tmp_file.fileno())

            if not force_overwrite and os.path.exists(path):
                changed = json_like_files_have_changed(tmp_path, path)
                if not changed:
                    logger.info(f"No changes detected for {self.name} - not overwriting local copy")
                    return

            os.replace(tmp_path, path)
            logger.info(f"Downloaded {self.name} to {path}")
        finally:
            if os.path.exists(tmp_path):
                os.remove(tmp_path)


def read_datasets_from_file(path: str, include_disabled: bool = False) -> list[Dataset]:
    with open(path, 'r') as f:
        data = json.load(f)
    return [dacite.from_dict(Dataset, d) for d in data['datasets'] if include_disabled or d.get('enabled', False)]


def download_datasets(
        datasets: list,
        output_dir: Optional[str] = None, 
        skip_existing: bool = DEFAULT_SKIP_EXISTING, 
        force_overwrite: bool = DEFAULT_FORCE_OVERWRITE) -> list[str]:

    failed = []
    with concurrent.futures.ThreadPoolExecutor() as executor:
        futures = {}
        for dataset in datasets:
            if dataset.enabled:
                path = dataset.get_local_path(output_dir)
                future = executor.submit(dataset.download, path, skip_existing, force_overwrite)
                futures[future] = dataset

        for future in concurrent.futures.as_completed(futures):
            dataset = futures[future]
            try:
                future.result()
            except Exception as e:
                logger.error(f"Error downloading dataset {dataset.name}: {e}")
                failed.append(dataset)

    return failed


def json_like_files_have_changed(path_a: str, path_b: str) -> bool:
    hash_a = get_deterministic_uuid_from_json_like_data(json.load(open(path_a)))
    hash_b = get_deterministic_uuid_from_json_like_data(json.load(open(path_b)))
    return hash_a != hash_b


def get_deterministic_uuid_from_json_like_data(data: dict | list | DataclassInstance) -> uuid.UUID:
    plain_data = json.loads(json.dumps(data, cls=JSONEncoder))
    canonical_json = rfc8785.dumps(plain_data)
    return uuid.uuid5(uuid.UUID(UUID_NAMESPACE), canonical_json)


def new_stix_bundle_file(path: str, objects: List[dict]):
    bundle = new_stix_bundle(objects)
    with open(path, 'w') as fp:
        json.dump(bundle, fp, indent=JSON_INDENT)


def new_stix_bundle(objects: List[dict]) -> dict:
    bundle_id = get_deterministic_uuid_from_json_like_data(objects)
    bundle_id_str = f'bundle--{bundle_id}'
    return {
        'id': bundle_id_str,
        'type': 'bundle',
        'objects': objects,
    }


def read_stix_objects(
        path: str, 
        include_revoked: bool = DEFAULT_INCLUDE_REVOKED, 
        include_deprecated: bool = DEFAULT_INCLUDE_DEPRECATED,
        revocation_keys: Optional[Iterable[str]] = None,
        deprecation_keys: Optional[Iterable[str]] = None) -> Iterator[dict]:

    if include_deprecated is False:
        deprecation_keys = deprecation_keys or DEFAULT_DEPRECATION_KEYS
    
    if include_revoked is False:
        revocation_keys = revocation_keys or DEFAULT_REVOCATION_KEYS

    with open(path) as fp:
        bundle = json.load(fp)
        for o in bundle['objects']:
            
            if include_revoked is False and any(k in o and o[k] for k in revocation_keys):
                continue

            if include_deprecated is False and (
                any(k in o and o[k] for k in deprecation_keys)
                or any(o.get(k) in values for k, values in DEFAULT_DEPRECATION_VALUES.items())
            ):
                continue

            yield o


def expand_stix_bundle_file(
        input_file: str,
        output_dir: str,
        generate_one_bundle_per_object_id: bool = DEFAULT_GENERATE_ONE_BUNDLE_PER_ID,
        generate_one_bundle_per_object_type: bool = DEFAULT_GENERATE_ONE_BUNDLE_PER_TYPE,
        include_revoked: bool = DEFAULT_INCLUDE_REVOKED,
        include_deprecated: bool = DEFAULT_INCLUDE_DEPRECATED,
        revocation_keys: Iterable[str] = DEFAULT_REVOCATION_KEYS,
        deprecation_keys: Iterable[str] = DEFAULT_DEPRECATION_KEYS, 
        skip_existing: bool = DEFAULT_SKIP_EXISTING):

    if skip_existing and os.path.exists(os.path.join(output_dir, DEFAULT_STIX_BUNDLE_FILENAME)):
        logger.info("Skipping already unpacked bundle at %s", os.path.join(output_dir, DEFAULT_STIX_BUNDLE_FILENAME))
        return

    objects = list(read_stix_objects(
        path=input_file,
        include_revoked=include_revoked,
        include_deprecated=include_deprecated,
        revocation_keys=revocation_keys,
        deprecation_keys=deprecation_keys
    ))

    # Create the output directory if it doesn't exist
    os.makedirs(output_dir, exist_ok=True)

    # Write the filtered set of objects to the output directory as a single STIX 2 bundle
    new_stix_bundle_file(os.path.join(output_dir, DEFAULT_STIX_BUNDLE_FILENAME), objects)

    # Group objects by type
    objects_by_type = collections.defaultdict(list)
    for o in objects:
        t = o['type']
        objects_by_type[t].append(o)
    
    for t, objects_of_type in objects_by_type.items():
        object_dir = os.path.join(output_dir, t)
        os.makedirs(object_dir, exist_ok=True)

        # Generate one STIX 2 bundle per object type
        if generate_one_bundle_per_object_type:
            output_path = os.path.join(object_dir, DEFAULT_STIX_BUNDLE_FILENAME)
            if skip_existing and os.path.exists(output_path):
                logger.info("Skipping already unpacked bundle at %s", output_path)
            else:
                new_stix_bundle_file(output_path, objects_of_type)

        # Generate one STIX 2 bundle per object
        if generate_one_bundle_per_object_id:
            for o in objects_of_type:
                object_id = o['id']
                output_path = os.path.join(object_dir, f'{object_id}.json')
                if skip_existing and os.path.exists(output_path):
                    logger.info("Skipping already unpacked object at %s", output_path)
                    continue

                with open(output_path, 'w') as fp:
                    bundle = new_stix_bundle([o])
                    json.dump(bundle, fp, indent=JSON_INDENT)

    return objects


@click.group()
def main():
    """
    Perform graph and set operations over directories of STIX 2 objects
    """


@main.command('download')
@click.argument('datasets_file', type=click.Path(exists=True), required=True)
@click.option('--output-dir', '-o', type=click.Path(), required=False, default=DEFAULT_DOWNLOAD_DIR)
@click.option('--skip-existing', default=DEFAULT_SKIP_EXISTING, help="Skip downloading if the file already exists")
@click.option('--force-overwrite', default=DEFAULT_FORCE_OVERWRITE, help="Force overwrite existing files - even if they haven't changed (column order independent)")
def _download_bundles(datasets_file: str, output_dir: Optional[str], skip_existing: bool, force_overwrite: bool):
    datasets = read_datasets_from_file(datasets_file, include_disabled=True)
    failed = download_datasets(
        datasets,
        output_dir=output_dir,
        skip_existing=skip_existing,
        force_overwrite=force_overwrite
    )
    if failed:
        raise click.ClickException(f"Failed to download {len(failed)} dataset(s): {', '.join(d.name for d in failed)}")



@main.command('expand')
@click.argument('input_file', type=click.Path(exists=True), required=True)
@click.option('--output-dir', '-o', type=click.Path(), required=False, default=DEFAULT_DOWNLOAD_DIR)
@click.option('--include-revoked', is_flag=True, default=DEFAULT_INCLUDE_REVOKED, help="Include revoked objects")
@click.option('--include-deprecated', is_flag=True, default=DEFAULT_INCLUDE_DEPRECATED, help="Include deprecated objects")
@click.option('--generate-one-bundle-per-object-type/--no-generate-one-bundle-per-object-type', default=DEFAULT_GENERATE_ONE_BUNDLE_PER_TYPE, help="Generate one bundle per object type")
@click.option('--generate-one-bundle-per-object-id/--no-generate-one-bundle-per-object-id', default=DEFAULT_GENERATE_ONE_BUNDLE_PER_ID, help="Generate one bundle per object ID")
@click.option('--skip-existing', is_flag=True, default=DEFAULT_SKIP_EXISTING, help="Skip expanding if the bundle has already been unpacked")
def _expand_bundle(
    input_file: str, 
    output_dir: Optional[str], 
    include_revoked: bool, include_deprecated: bool, 
    generate_one_bundle_per_object_type: bool, 
    generate_one_bundle_per_object_id: bool, 
    skip_existing: bool):
    """
    Expand a STIX 2 bundle into a directory partitioning objects by type and ID.

    - The input STIX 2 bundle is filtered to optionally remove revoked and deprecated objects
    - One STIX 2 bundle is created per object type (e.g. mitre-attack-enterprise/attack-pattern)
    - One directory of STIX 2 objects by ID per object type (e.g. mitre-attack-enterprise/attack-pattern/attack-pattern--1234abcd)
    """
    expand_stix_bundle_file(
        input_file=input_file,
        output_dir=output_dir,
        include_revoked=include_revoked,
        include_deprecated=include_deprecated,
        generate_one_bundle_per_object_type=generate_one_bundle_per_object_type,
        generate_one_bundle_per_object_id=generate_one_bundle_per_object_id,
        skip_existing=skip_existing
    )


if __name__ == "__main__":
    main()
