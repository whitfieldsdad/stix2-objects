from functools import lru_cache
import json
import os

from hodgepodge.json_schema import to_json_file
from metaflow import FlowSpec, Parameter, step
from networkx import MultiDiGraph
from stix2graph.constants import REVOKED_BY
from stix2graph.graph_builder import GraphBuilder
from stix2graph.graph_nodes import format_object
from stix2graph.graph_operations import merge_loops, summarize_by_type
from stix2graph.graphviz import convert_directed_graph_to_dot_file, convert_directed_graph_to_image_file
from stix2graph.stix import get_latest_versions, get_type_from_stix_id

from pipeline.concurrency import map_with_threads
from pipeline.constants import (
    DATASET_DIRS,
    MITRE_ATTACK_ENTERPRISE_BUNDLE,
    PROJECT_ROOT_DIR,
    STIX_BUNDLE_FILENAME,
)
from pipeline.csv_utils import write_csv_file_unless_empty
from pipeline.files import iter_file_paths, replace_file_when_complete
from pipeline.revocations import get_revocation_context, is_mapping, refers_to_mitre_attack

NODES_FILENAME = "nodes-basic.json"
EDGE_TRIPLES_HEADER = ["source", "relationship", "target"]

RELATIONSHIP_GRAPH_NAME = "relationships-between-objects-by-type"

RELATIONSHIP_GRAPH_ATTRIBUTES = {"ranksep": 0.35, "nodesep": 0.15}


def get_basic_objects(objects: list[dict]) -> dict[str, dict]:
    """
    Get the basic details of each object by STIX 2 ID. Relationships are left out, since they're edges.
    """
    return {o["id"]: format_object(o, "basic") for o in get_latest_versions(objects) if o["type"] != "relationship"}


@lru_cache(maxsize=4)
def read_basic_objects(bundle_path: str) -> dict[str, dict]:
    with open(bundle_path) as f:
        return get_basic_objects(json.load(f)["objects"])


def get_nodes(graph: MultiDiGraph, objects: list[dict], directory: str) -> dict[str, dict]:
    """
    Get the basic details of each node by STIX 2 ID. Only the ID and type are known for objects that can't be found (e.g.
    because they've been revoked, and are only referred to by the object that replaced them).
    """
    known = get_basic_objects(objects)
    if any(node not in known for node in graph):
        parent_dir = os.path.dirname(directory)

        # Mappings refer to techniques, but don't include them
        if is_mapping(directory):
            known = {**read_basic_objects(MITRE_ATTACK_ENTERPRISE_BUNDLE), **known}

        # Bundles with one type of object (e.g. `relationship`) can refer to anything in the dataset that they're part of
        parent_bundle = os.path.join(parent_dir, STIX_BUNDLE_FILENAME)
        if os.path.exists(parent_bundle):
            known = {**read_basic_objects(parent_bundle), **known}

    return {
        node: known.get(node) or format_object({"id": node, "type": get_type_from_stix_id(node)}, "basic")
        for node in sorted(graph)
    }


def count_missing_references(graph: MultiDiGraph, known: set[str]) -> int:
    """
    Count the edges to or from objects that can't be found. `revoked-by` edges aren't counted, since revoked objects are
    supposed to be left out.
    """
    return sum(
        relationship != REVOKED_BY and not (source in known and target in known)
        for source, target, relationship in graph.edges(keys=True)
    )


def get_mitre_attack_types(graph: MultiDiGraph, context: list[dict]) -> dict[str, str]:
    """
    Get a name for the type of each MITRE ATT&CK object that a dataset refers to (e.g. `MITRE ATT&CK: malware`), so that it
    isn't mistaken for the same type of object in the dataset itself.
    """
    ids = {o["id"] for o in context}
    return {
        node: f"MITRE ATT&CK: {get_type_from_stix_id(node)}"
        for node, data in graph.nodes(data=True) if not data and node in ids
    }


def get_relationship_graph_direction(summary: MultiDiGraph) -> str:
    """
    Choose which direction to draw a graph in, based on how many types of objects it has.

    Graphs are more compact from top to bottom, since labels go beside edges instead of between nodes. With one or two types,
    every edge is between the same nodes, and their labels are easier to read when they're stacked from left to right.
    """
    return "LR" if len(summary) <= 2 else "TB"


def write_relationship_graph(graph: MultiDiGraph, directory: str, types: dict[str, str]):
    """
    Draw how each type of object is related, with the number of objects and edges (e.g. malware uses attack-pattern), since
    graphs with thousands of objects are too large to draw.

    Only objects in the bundle are counted. Use `types` to replace the types of some objects.
    """
    summary = merge_loops(summarize_by_type(graph, types))
    for extension, convert in (
        ("dot", convert_directed_graph_to_dot_file),
        ("svg", convert_directed_graph_to_image_file),
    ):
        output_file = os.path.join(directory, f"{RELATIONSHIP_GRAPH_NAME}.{extension}")
        if graph.number_of_edges():
            with replace_file_when_complete(output_file) as path:
                convert(
                    summary,
                    path,
                    key_for_node_labels="label",
                    key_for_edge_labels="label",
                    rankdir=get_relationship_graph_direction(summary),
                    graph_attributes=RELATIONSHIP_GRAPH_ATTRIBUTES,
                )
        elif os.path.exists(output_file):
            os.remove(output_file)


def generate_directed_graph_files(bundle_path: str):
    """
    Convert a STIX 2 bundle into a directed graph, and write these files next to it:

    - `nodes-basic.json`: basic details of each object in the graph, including objects that are only referred to
    - `edge-triples.csv`: each edge, with the STIX 2 IDs of the objects at both ends
    - `relationships-between-objects-by-type.{dot,svg}`: how each type of object is related, with the number of objects and
      edges

    References to revoked objects are replaced with the objects that they were revoked by.

    Relationships, identities, and marking definitions aren't nodes. If there aren't any edges, only `nodes-basic.json` is written.
    """
    with open(bundle_path) as f:
        objects = json.load(f)["objects"]

    directory = os.path.dirname(bundle_path)
    context = get_revocation_context(directory)
    graph = GraphBuilder().get_directed_graph_from_stix_objects(objects, context)
    nodes = get_nodes(graph, objects, directory)

    # Bundles with one type of object usually refer to objects that aren't in them, so only check whole datasets
    if os.path.dirname(directory) in DATASET_DIRS:
        known = {o["id"] for o in [*objects, *context]}
        if is_mapping(directory):
            known |= read_basic_objects(MITRE_ATTACK_ENTERPRISE_BUNDLE).keys()
        missing = count_missing_references(graph, known)
        if missing:
            print(f"{os.path.relpath(directory, PROJECT_ROOT_DIR)}: {missing:,} edges refer to objects that can't be found", flush=True)

    triples = sorted((source, relationship, target) for source, target, relationship in graph.edges(keys=True))
    write_csv_file_unless_empty(os.path.join(directory, "edge-triples.csv"), EDGE_TRIPLES_HEADER, triples)
    types = get_mitre_attack_types(graph, context) if refers_to_mitre_attack(directory) else {}
    write_relationship_graph(graph, directory, types)

    # Write this file last, since every bundle has one, and it's how we know that the other files are complete
    with replace_file_when_complete(os.path.join(directory, NODES_FILENAME)) as path:
        to_json_file(list(nodes.values()), path, indent=4)


class GenerateDirectedGraphsFlow(FlowSpec):
    """
    Convert each STIX 2 bundle into a directed graph, list its nodes and edges, and draw how its types of objects are
    related.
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
        if not self.input_files:
            raise FileNotFoundError(f"No {STIX_BUNDLE_FILENAME} files found in: {', '.join(DATASET_DIRS)}")

        print(f"Found {len(self.input_files)} STIX 2 bundles")
        self.next(self.generate)

    @step
    def generate(self):
        self.processed_files = [
            path for path in self.input_files
            if self.overwrite or not os.path.exists(os.path.join(os.path.dirname(path), NODES_FILENAME))
        ]

        # Process every bundle before failing, so that one bad bundle doesn't hold up the rest
        failed = 0
        for i, result in enumerate(map_with_threads(generate_directed_graph_files, self.processed_files), start=1):
            if result.error:
                failed += 1
                print(f"Failed to process {os.path.relpath(result.item, PROJECT_ROOT_DIR)}: {result.error}", flush=True)

            if i % 100 == 0 or i == len(self.processed_files):
                print(f"Processed {i} of {len(self.processed_files)} bundles", flush=True)

        if failed:
            raise RuntimeError(f"Failed to process {failed} of {len(self.processed_files)} bundles")

        self.next(self.end)

    @step
    def end(self):
        skipped = len(self.input_files) - len(self.processed_files)
        print(f"Generated directed graphs for {len(self.processed_files)} STIX 2 bundles ({skipped} skipped)")


if __name__ == "__main__":
    GenerateDirectedGraphsFlow()
