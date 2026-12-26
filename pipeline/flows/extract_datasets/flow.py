from collections import defaultdict
import json
import os

from hodgepodge.files import replace_file_when_complete
from hodgepodge.json_schema import to_json_file
from hodgepodge.stix import new_bundle
from metaflow import FlowSpec, Parameter, step
from stix2graph.graph_builder import GraphBuilder, GraphBuilderConfig
from stix2graph.stix_bundles import get_objects_from_edges
from stix2graph.uniqueness import get_deterministic_uuid_from_json_like_data

from pipeline.constants import (
    DATASET_DIRS,
    DATASET_INDEX_FILES,
    MAPPING_SHORT_NAME_PREFIX,
    MITRE_ATTACK_ENTERPRISE_BUNDLE,
    PROJECT_ROOT_DIR,
    STIX_BUNDLE_FILENAME,
)


def log(message: str):
    # Flush, so that messages are shown as they happen
    print(message, flush=True)


def get_relative_path(path: str) -> str:
    return os.path.relpath(path, PROJECT_ROOT_DIR)


class ExtractDatasetsFlow(FlowSpec):
    """
    Extract the other dataset from each mapping to MITRE ATT&CK Enterprise (e.g. NIST 800-53), by subtracting MITRE
    ATT&CK Enterprise from the mapping and dropping any relationships that are left dangling.
    """
    overwrite = Parameter(
        "overwrite",
        help="Regenerate datasets that already exist (e.g. because the mappings have changed)",
        is_flag=True,
        default=False,
    )

    @step
    def start(self):
        # Each mapping is extracted to a sibling directory (e.g. latest/nist-800-53)
        self.mappings = {}
        for index_file in DATASET_INDEX_FILES:
            with open(index_file) as f:
                for dataset in json.load(f)["datasets"]:
                    if dataset["short_name"].startswith(MAPPING_SHORT_NAME_PREFIX):
                        input_file = os.path.join(PROJECT_ROOT_DIR, dataset["path"])
                        dataset_dir = os.path.dirname(input_file)
                        parent_dir = os.path.dirname(dataset_dir)
                        if dataset_dir not in DATASET_DIRS and parent_dir not in DATASET_DIRS:
                            continue

                        target = dataset["short_name"].removeprefix(MAPPING_SHORT_NAME_PREFIX)
                        self.mappings[input_file] = os.path.join(parent_dir, target)

        log(f"Found {len(self.mappings)} mappings")
        self.next(self.extract)

    @step
    def extract(self):
        builder = GraphBuilder(GraphBuilderConfig(include_dangling_references=False))
        log(f"Reading MITRE ATT&CK Enterprise from {get_relative_path(MITRE_ATTACK_ENTERPRISE_BUNDLE)}")
        enterprise = builder.get_directed_graph_from_stix_bundle_file(MITRE_ATTACK_ENTERPRISE_BUNDLE)

        self.output_dirs = []
        for i, (input_file, output_dir) in enumerate(self.mappings.items(), start=1):
            progress = f"[{i}/{len(self.mappings)}]"
            output_file = os.path.join(output_dir, STIX_BUNDLE_FILENAME)
            if not self.overwrite and os.path.exists(output_file):
                log(f"{progress} Skipping {get_relative_path(input_file)}: {get_relative_path(output_file)} already exists")
                continue

            log(f"{progress} Reading {get_relative_path(input_file)}")
            with open(input_file) as f:
                objects = json.load(f)["objects"]

            # Subtract by ID, since mappings can be based on a different version of MITRE ATT&CK Enterprise
            graph = builder.get_directed_graph_from_stix_objects(objects)
            graph.remove_nodes_from(list(enterprise))
            if not graph:
                raise ValueError(f"Nothing is left after subtracting MITRE ATT&CK Enterprise from {input_file}")

            edges = [(source, relationship, target) for source, target, relationship in graph.edges(keys=True)]
            total = len(objects)
            objects = get_objects_from_edges(edges, objects, nodes=graph)
            log(f"{progress} Kept {len(objects):,} of {total:,} objects after subtracting MITRE ATT&CK Enterprise")

            # Like every other dataset, write one bundle for the dataset, and one for each type of object
            bundles = defaultdict(list, {output_dir: objects})
            for o in objects:
                bundles[os.path.join(output_dir, o["type"])].append(o)

            # Write the dataset's own bundle last, since it's how we know that the dataset is complete
            for directory, objects_in_bundle in reversed(bundles.items()):
                os.makedirs(directory, exist_ok=True)
                bundle = new_bundle(objects_in_bundle)
                bundle["id"] = f"bundle--{get_deterministic_uuid_from_json_like_data(bundle['objects'])}"
                bundle_path = os.path.join(directory, STIX_BUNDLE_FILENAME)
                with replace_file_when_complete(bundle_path) as path:
                    to_json_file(bundle, path, indent=4)
                log(f"{progress} Wrote {len(objects_in_bundle):,} objects to {get_relative_path(bundle_path)}")

            self.output_dirs.append(output_dir)

        self.next(self.end)

    @step
    def end(self):
        skipped = len(self.mappings) - len(self.output_dirs)
        log(f"Extracted {len(self.output_dirs)} datasets from {len(self.mappings)} mappings ({skipped} skipped)")
        if skipped:
            log("To regenerate datasets that already exist, run `poetry run pipeline extract-datasets --overwrite`")


if __name__ == "__main__":
    ExtractDatasetsFlow()
