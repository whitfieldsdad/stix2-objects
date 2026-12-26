from functools import lru_cache
from glob import glob
import json
import os
import re

from stix2graph.revocations import get_revoked_by_relationships

from pipeline.constants import (
    DATASETS_WITH_MITRE_ATTACK_REFERENCES,
    MAPPING_SHORT_NAME_PREFIX,
    MITRE_ATTACK_ENTERPRISE_BUNDLE,
    MITRE_ATTACK_SHORT_NAMES,
    PROJECT_ROOT_DIR,
    STIX_BUNDLE_FILENAME,
)


def get_dataset_names(directory: str) -> tuple[str, str]:
    """
    Get the names that a dataset could have, since a directory holds either a dataset, or one of its types of objects.
    """
    return os.path.basename(directory), os.path.basename(os.path.dirname(directory))


def is_mapping(directory: str) -> bool:
    """
    Check if a directory holds a mapping to MITRE ATT&CK Enterprise, or one of its types of objects (e.g. `relationship`).
    """
    return any(name.startswith(MAPPING_SHORT_NAME_PREFIX) for name in get_dataset_names(directory))


def refers_to_mitre_attack(directory: str) -> bool:
    """
    Check if a directory holds a dataset that refers to MITRE ATT&CK objects without including them (e.g. MITRE CAPEC), or
    one of its types of objects.
    """
    return any(name in DATASETS_WITH_MITRE_ATTACK_REFERENCES for name in get_dataset_names(directory))


def get_revocation_context(directory: str) -> list[dict]:
    """
    Get the objects that are needed to follow references to MITRE ATT&CK, if they aren't in the bundle itself.

    - Mappings can be based on an older version of MITRE ATT&CK Enterprise, but don't say which techniques have been revoked
    - MITRE CAPEC and MBC can refer to revoked objects too, and MITRE CAPEC refers to techniques by their external IDs

    Everything else is left alone, so that historical datasets aren't changed by newer ones.
    """
    if is_mapping(directory):
        return read_revoked_by_relationships(MITRE_ATTACK_ENTERPRISE_BUNDLE)
    elif refers_to_mitre_attack(directory):
        return read_mitre_attack_objects() + read_revoked_techniques()
    return []


@lru_cache(maxsize=1)
def read_revoked_by_relationships(bundle_path: str) -> list[dict]:
    return list(get_revoked_by_relationships(read_objects(bundle_path)).values())


@lru_cache(maxsize=1)
def read_mitre_attack_objects() -> list[dict]:
    """
    Read the latest version of each MITRE ATT&CK dataset.
    """
    return [
        o for name in MITRE_ATTACK_SHORT_NAMES
        for o in read_objects(os.path.join(PROJECT_ROOT_DIR, "latest", name, STIX_BUNDLE_FILENAME))
    ]


@lru_cache(maxsize=1)
def read_revoked_techniques() -> list[dict]:
    """
    Read the MITRE ATT&CK techniques that have been revoked from the last version that they were in, since the latest version
    has the relationships that say what they were revoked by, but not the techniques themselves (or their external IDs).
    """
    techniques = {}
    for name in MITRE_ATTACK_SHORT_NAMES:
        latest = read_objects(os.path.join(PROJECT_ROOT_DIR, "latest", name, STIX_BUNDLE_FILENAME))
        missing = {stix_id for stix_id in get_revoked_by_relationships(latest) if stix_id.startswith("attack-pattern--")}
        for bundle_path in get_historical_bundle_paths(name):
            missing -= techniques.keys()
            if not missing:
                break
            for o in read_objects(bundle_path):
                if o["id"] in missing:
                    techniques[o["id"]] = {**o, "revoked": True}
    return list(techniques.values())


def get_historical_bundle_paths(name: str) -> list[str]:
    """
    Get the path of the bundle for each version of a dataset, from newest to oldest. Beta versions are ignored.
    """
    versions = {}
    for path in glob(os.path.join(PROJECT_ROOT_DIR, "historical", f"{name}-*", STIX_BUNDLE_FILENAME)):
        match = re.fullmatch(re.escape(name) + r"-(\d+)\.(\d+)", os.path.basename(os.path.dirname(path)))
        if match:
            versions[int(match[1]), int(match[2])] = path
    return [versions[version] for version in sorted(versions, reverse=True)]


def read_objects(bundle_path: str) -> list[dict]:
    with open(bundle_path) as f:
        return json.load(f)["objects"]
