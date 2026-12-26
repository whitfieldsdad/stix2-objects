from collections import Counter
import json
import os

from metaflow import FlowSpec, Parameter, step
from stix2graph.graph_builder import GraphBuilder
from stix2graph.graph_operations import summarize_by_type

from pipeline.constants import DATASET_DIRS, PROJECT_ROOT_DIR, STIX_BUNDLE_FILENAME
from pipeline.csv_utils import write_csv_file_unless_empty
from pipeline.files import iter_file_paths
from pipeline.revocations import get_revocation_context

OBJECTS_BY_TYPE_FILENAME = "total-objects-by-type.csv"


def get_rows(totals: Counter) -> list:
    # The most common types are first
    return [[*key, total] for key, total in sorted(totals.items(), key=lambda item: (-item[1], item[0]))]


def count_objects_by_type(objects: list[dict]) -> Counter:
    """
    Count the objects of each type. Objects that are listed more than once are only counted once (e.g. MITRE ATT&CK ICS 11.0
    has two mitigations that are listed twice).
    """
    types = {o["id"]: o["type"] for o in objects}
    return Counter((object_type,) for object_type in types.values())


def summarize_stix_bundle(bundle_path: str):
    """
    Count the objects and edges in a STIX 2 bundle by type, and write the results next to it.
    """
    with open(bundle_path) as f:
        objects = json.load(f)["objects"]

    objects_by_type = count_objects_by_type(objects)
    edges_by_type, edges_by_source, edges_by_target = Counter(), Counter(), Counter()
    directory = os.path.dirname(bundle_path)
    graph = GraphBuilder().get_directed_graph_from_stix_objects(objects, get_revocation_context(directory))
    summary = summarize_by_type(graph)
    for source, target, relationship, count in summary.edges(keys=True, data="count"):
        edges_by_type[source, relationship, target] += count
        edges_by_source[source,] += count
        edges_by_target[target,] += count

    prefix = os.path.join(directory, "total-")
    write_csv_file_unless_empty(prefix + "edges-by-edge-type.csv", ["source_object_type", "relationship_type", "target_object_type", "total_edges"], get_rows(edges_by_type))
    write_csv_file_unless_empty(prefix + "edges-by-source-object-type.csv", ["source_object_type", "total_edges"], get_rows(edges_by_source))
    write_csv_file_unless_empty(prefix + "edges-by-target-object-type.csv", ["target_object_type", "total_edges"], get_rows(edges_by_target))

    # Write this file last, since every bundle has one, and it's how we know that the other files are complete
    write_csv_file_unless_empty(os.path.join(directory, OBJECTS_BY_TYPE_FILENAME), ["object_type", "total_objects"], get_rows(objects_by_type))


class SummarizeSTIXBundlesFlow(FlowSpec):
    """
    Count the objects and edges in each STIX 2 bundle by type, and write the totals to CSV files.
    """
    overwrite = Parameter(
        "overwrite",
        help="Regenerate files that already exist (e.g. because the bundles have changed)",
        is_flag=True,
        default=False,
    )

    @step
    def start(self):
        self.input_files = sorted(iter_file_paths(DATASET_DIRS, filename_patterns=[STIX_BUNDLE_FILENAME]))
        self.next(self.generate)

    @step
    def generate(self):
        self.processed_files = [
            path for path in self.input_files
            if self.overwrite or not os.path.exists(os.path.join(os.path.dirname(path), OBJECTS_BY_TYPE_FILENAME))
        ]
        for i, path in enumerate(self.processed_files, start=1):
            print(f"[{i}/{len(self.processed_files)}] Summarizing {os.path.relpath(path, PROJECT_ROOT_DIR)}", flush=True)
            summarize_stix_bundle(path)

        self.next(self.end)

    @step
    def end(self):
        skipped = len(self.input_files) - len(self.processed_files)
        print(f"Summarized {len(self.processed_files)} STIX 2 bundles ({skipped} skipped)")


if __name__ == "__main__":
    SummarizeSTIXBundlesFlow()
