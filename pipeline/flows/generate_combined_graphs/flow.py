from collections import Counter
from itertools import combinations
import json
import os
from typing import Iterable, NamedTuple

from metaflow import FlowSpec, Parameter, step
from networkx import MultiDiGraph
from stix2graph.colors import get_distinct_colors
from stix2graph.constants import REVOKED_BY
from stix2graph.graph_builder import GraphBuilder
from stix2graph.graphviz import convert_directed_graph_to_dot_file, convert_directed_graph_to_image_file

from pipeline.constants import (
    DATASET_GRAPH_NAME,
    DATASET_OBJECT_TYPE_GRAPH_NAME,
    DOCS_DIR,
    LATEST_DATASET_INDEX_FILE,
    MAPPING_NAME_PREFIX,
    MAPPING_SHORT_NAME_PREFIX,
    PROJECT_ROOT_DIR,
    STIX_BUNDLE_FILENAME,
)
from pipeline.files import replace_file_when_complete
from pipeline.revocations import get_revocation_context, read_revoked_techniques

# These aren't nodes in the graphs of each bundle either
IGNORED_TYPES = {"relationship", "identity", "marking-definition", "extension-definition"}

# Colors are easier to see on lines that are a bit thicker than usual
EDGE_WIDTH = 1.5

GRAPH_ATTRIBUTES = {"ranksep": 0.5, "nodesep": 0.1}


class Node(NamedTuple):
    """
    A type of object in a dataset (e.g. MITRE CAPEC attack patterns).
    """
    dataset: str
    object_type: str


# Totals for each pair of nodes, from source to target
Totals = Counter[tuple[Node, Node]]


def read_objects(directory: str) -> list[dict]:
    with open(os.path.join(directory, STIX_BUNDLE_FILENAME)) as f:
        return json.load(f)["objects"]


def get_types_by_id(objects: Iterable[dict]) -> dict[str, str]:
    return {o["id"]: o["type"] for o in objects if o["type"] not in IGNORED_TYPES}


def count_edges_between_datasets(
        triples: Iterable[tuple[str, str, str]],
        types_by_dataset: dict[str, dict[str, str]],
        dataset: str) -> Totals:
    """
    Count the edges from one dataset's bundle that connect it to other datasets.

    Some objects are in more than one dataset (e.g. APT29 is in MITRE ATT&CK Enterprise and Mobile). They're treated as part
    of the dataset that the edge is from if they're in it, or the first dataset that has them if they aren't.
    """
    datasets = [dataset, *types_by_dataset]

    def find_node(stix_id: str) -> Node | None:
        return next((Node(name, types_by_dataset[name][stix_id]) for name in datasets if stix_id in types_by_dataset[name]), None)

    edges = Counter()
    for source_id, _, target_id in triples:
        source, target = find_node(source_id), find_node(target_id)
        if source and target and source.dataset != target.dataset:
            edges[source, target] += 1
    return edges


def count_shared_nodes_and_edges(
        types_by_dataset: dict[str, dict[str, str]],
        triples_by_dataset: dict[str, set[tuple[str, str, str]]]) -> tuple[Totals, Totals]:
    """
    Count the objects, and the edges between them, that are in both of two datasets (e.g. MITRE ATT&CK ICS and Enterprise).

    Neither dataset is the source, so pairs go from the dataset that's listed last to the one that's listed first.
    """
    nodes, edges = Counter(), Counter()
    for target, source in combinations(types_by_dataset, 2):
        source_types, target_types = types_by_dataset[source], types_by_dataset[target]
        shared = source_types.keys() & target_types.keys()
        for stix_id in shared:
            nodes[Node(source, source_types[stix_id]), Node(target, target_types[stix_id])] += 1

        for a, _, b in triples_by_dataset.get(source, set()) & triples_by_dataset.get(target, set()):
            if a in shared and b in shared:
                edges[Node(source, source_types[a]), Node(target, target_types[b])] += 1
    return nodes, edges


def get_label(nodes: int, edges: int) -> str:
    """
    Get the label of an edge between two datasets (e.g. `(75 nodes, 1 edge)`). Zeros are left out.
    """
    totals = ((nodes, "node"), (edges, "edge"))
    return f"({', '.join(f'{n:,} {name}{'' if n == 1 else 's'}' for n, name in totals if n)})"


def add_labelled_edges(graph: MultiDiGraph, nodes: Counter, edges: Counter):
    for pair in sorted(nodes.keys() | edges.keys()):
        graph.add_edge(*pair, label=get_label(nodes[pair], edges[pair]))


def get_dataset_graph(nodes: Totals, edges: Totals, types_by_dataset: dict[str, dict[str, str]]) -> MultiDiGraph:
    """
    Get a graph with one node per dataset, including datasets that aren't related to any others.

    Edges have the number of objects that are in both datasets, and the number of relationships that are either in both
    datasets or go from one to the other.
    """
    graph = MultiDiGraph()
    for name, types in types_by_dataset.items():
        graph.add_node(name, label=f"{name} ({len(types):,})")

    totals = Counter(), Counter()
    for total, counts in zip(totals, (nodes, edges)):
        for (source, target), count in counts.items():
            total[source.dataset, target.dataset] += count
    add_labelled_edges(graph, *totals)
    return graph


def get_dataset_object_type_graph(nodes: Totals, edges: Totals, types_by_dataset: dict[str, dict[str, str]]) -> MultiDiGraph:
    """
    Get a graph with one node per type of object in each dataset. Types that aren't related to other datasets are left out.
    """
    totals = {name: Counter(types.values()) for name, types in types_by_dataset.items()}
    names = {node: "/".join(node) for pair in nodes.keys() | edges.keys() for node in pair}

    graph = MultiDiGraph()
    for node in sorted(names):
        graph.add_node(names[node], label=f"{node.dataset}: {node.object_type} ({totals[node.dataset][node.object_type]:,})")

    add_labelled_edges(graph, *(
        Counter({(names[source], names[target]): count for (source, target), count in counts.items()})
        for counts in (nodes, edges)
    ))
    return graph


def color_edges(graph: MultiDiGraph):
    """
    Give each edge its own color, so that it's easier to follow edges that end at the same node.
    """
    colors = get_distinct_colors(graph.number_of_edges())
    for (*_, data), color in zip(graph.edges(data=True), colors):
        data.update(color=color, penwidth=EDGE_WIDTH)


def write_graph(graph: MultiDiGraph, name: str) -> list[str]:
    color_edges(graph)
    output_files = []
    for extension, convert in (
        ("dot", convert_directed_graph_to_dot_file),
        ("svg", convert_directed_graph_to_image_file),
    ):
        output_file = os.path.join(DOCS_DIR, f"{name}.{extension}")
        with replace_file_when_complete(output_file) as path:
            # Most datasets are only related to MITRE ATT&CK Enterprise, so they'd be side by side from top to bottom
            convert(
                graph,
                path,
                key_for_node_labels="label",
                key_for_edge_labels="label",
                rankdir="LR",
                graph_attributes=GRAPH_ATTRIBUTES,
                labels_on_edges=True,
            )
        output_files.append(output_file)
    return output_files


class GenerateCombinedGraphsFlow(FlowSpec):
    """
    Draw how the latest version of every dataset is related, including the datasets that were extracted from mappings to
    MITRE ATT&CK Enterprise. Run this after the `extract_datasets` flow. These files are written to `docs`:

    - `relationships-between-datasets.{dot,svg}`: one node per dataset (e.g. MITRE CAPEC to MITRE ATT&CK Enterprise)
    - `relationships-between-datasets-by-object-type.{dot,svg}`: one node per type of object in each dataset (e.g. MITRE
      CAPEC attack patterns to MITRE ATT&CK Enterprise attack patterns)

    Only relationships between different datasets are included, along with objects that are in more than one (e.g. groups in both
    MITRE ATT&CK Enterprise and ICS). Historical versions are left out, since they're the same datasets.
    """
    overwrite = Parameter(
        "overwrite",
        help="Has no effect, since these files are always regenerated (every flow in the pipeline needs this option)",
        is_flag=True,
        default=False,
    )

    @step
    def start(self):
        with open(LATEST_DATASET_INDEX_FILE) as f:
            datasets = [dataset for dataset in json.load(f)["datasets"] if dataset.get("enabled", True)]

        # Mappings connect two datasets, instead of being datasets themselves
        self.bundles = []
        for dataset in datasets:
            directory = os.path.join(PROJECT_ROOT_DIR, os.path.dirname(dataset["path"]))
            self.bundles.append({
                "name": dataset["name"].removeprefix(MAPPING_NAME_PREFIX),
                "bundle_dir": directory,
                "dataset_dir": directory.replace(MAPPING_SHORT_NAME_PREFIX, ""),
            })
        print(f"Found {len(self.bundles)} datasets")
        self.next(self.count_edges)

    @step
    def count_edges(self):
        objects_by_dataset = {bundle["name"]: read_objects(bundle["dataset_dir"]) for bundle in self.bundles}
        self.types_by_dataset = {name: get_types_by_id(objects) for name, objects in objects_by_dataset.items()}

        # MITRE CAPEC refers to MITRE ATT&CK techniques by their external IDs, which can only be followed using the techniques,
        # including the ones that have been revoked
        all_objects = [o for objects in objects_by_dataset.values() for o in objects] + read_revoked_techniques()
        known = {o["id"] for o in all_objects}

        self.edges = Counter()
        triples_by_dataset = {}
        for bundle in self.bundles:
            name, bundle_dir = bundle["name"], bundle["bundle_dir"]
            if bundle_dir == bundle["dataset_dir"]:
                objects, context = objects_by_dataset[name], all_objects
            else:
                objects, context = read_objects(bundle_dir), get_revocation_context(bundle_dir)

            graph = GraphBuilder().get_directed_graph_from_stix_objects(objects, context)
            triples = {(source, relationship, target) for source, target, relationship in graph.edges(keys=True)}
            triples_by_dataset[name] = triples
            edges = count_edges_between_datasets(triples, self.types_by_dataset, name)
            print(f"{name}: {sum(edges.values()):,} edges to other datasets", flush=True)
            missing = sum(r != REVOKED_BY and not (a in known and b in known) for a, r, b in triples)
            if missing:
                print(f"{name}: {missing:,} edges refer to objects that can't be found", flush=True)
            self.edges.update(edges)

        # Edges between datasets, and edges that are in both of them, are never the same ones
        self.nodes, shared_edges = count_shared_nodes_and_edges(self.types_by_dataset, triples_by_dataset)
        self.edges.update(shared_edges)
        print(f"{self.nodes.total():,} nodes and {shared_edges.total():,} edges in common", flush=True)
        self.next(self.draw)

    @step
    def draw(self):
        os.makedirs(DOCS_DIR, exist_ok=True)
        self.output_files = [
            *write_graph(get_dataset_graph(self.nodes, self.edges, self.types_by_dataset), DATASET_GRAPH_NAME),
            *write_graph(get_dataset_object_type_graph(self.nodes, self.edges, self.types_by_dataset), DATASET_OBJECT_TYPE_GRAPH_NAME),
        ]
        self.next(self.end)

    @step
    def end(self):
        for path in self.output_files:
            print(f"Wrote {os.path.relpath(path, PROJECT_ROOT_DIR)}")


if __name__ == "__main__":
    GenerateCombinedGraphsFlow()
