from collections import defaultdict
import os
import shutil
from typing import Iterable

from metaflow import FlowSpec, Parameter, step
from networkx import MultiDiGraph
from stix2graph.graph_builder import GraphBuilder
from stix2graph.graphviz import convert_directed_graph_to_image_file
from stix2graph.stix import get_external_id, get_latest_versions, get_type_from_stix_id

from pipeline.concurrency import map_with_threads
from pipeline.constants import (
    IGNORED_NODE_TYPES,
    MITRE_ATTACK_ENTERPRISE_BUNDLE,
    PROJECT_ROOT_DIR,
    STIX_BUNDLE_FILENAME,
)
from pipeline.files import replace_file_when_complete
from pipeline.revocations import get_revocation_context, is_mapping, read_objects

OUTPUT_DIR_NAME = "by-external-id"

# Historical versions are left out, since they'd add about 290,000 files (6 GB)
OBJECT_GRAPH_DATASETS_DIR = os.path.join(PROJECT_ROOT_DIR, "latest")

# Every type of object gets a graph with one hop, and these types get larger graphs too
DEFAULT_HOPS = (1,)
HOPS_BY_TYPE = {"intrusion-set": (1, 2), "malware": (1, 2), "tool": (1, 2)}

# Leave enough space between columns for hundreds of edges to fan out
GRAPH_ATTRIBUTES = {"ranksep": 2, "nodesep": 0.08}


def get_ids_by_external_id(objects: Iterable[dict]) -> dict[str, list[str]]:
    """
    Get the STIX 2 IDs of the objects with each external ID, since they aren't always unique (e.g. some versions of MITRE
    ATT&CK Mobile have two matrices named `mobile-attack`). Objects without an external ID are left out.
    """
    ids = defaultdict(set)
    for o in objects:
        external_id = get_external_id(o)
        if external_id:
            # External IDs are used as directory names
            if external_id in {".", ".."} or "/" in external_id or "\\" in external_id:
                raise ValueError(f"External ID can't be used as a directory name: {external_id}")
            ids[external_id].add(o["id"])
    return {external_id: sorted(ids[external_id]) for external_id in sorted(ids)}


def get_label(stix_id: str, o: dict | None) -> str:
    """
    Get the label of an object (e.g. `T1003: OS Credential Dumping`), or its STIX 2 ID if nothing else is known about it.
    """
    o = o or {}
    return ": ".join(s for s in (get_external_id(o) if o else None, o.get("name")) if s) or stix_id


def get_graph_name(hops: int) -> str:
    return f"related-objects-{hops}-hop"


def get_related_objects_graph(
        graph: MultiDiGraph,
        ids: Iterable[str],
        objects: dict[str, dict],
        hops: int = 1) -> MultiDiGraph:
    """
    Get a graph of the provided objects, and everything within the provided number of hops.

    The first hop follows edges in either direction. After that, edges are only followed forwards (e.g. from malware to the
    techniques that it uses), since almost everything is related to everything else through techniques that they share.
    """
    ids = [stix_id for stix_id in ids if stix_id in graph]
    edges = {*graph.in_edges(ids, keys=True), *graph.out_edges(ids, keys=True)}
    for _ in range(hops - 1):
        edges |= set(graph.out_edges({node for edge in edges for node in edge[:2]}, keys=True))

    # Sort everything so that the same objects always have the same graph
    nodes = {
        stix_id: (get_type_from_stix_id(stix_id), get_label(stix_id, objects.get(stix_id)))
        for stix_id in {node for source, target, _ in edges for node in (source, target)}
    }
    related = MultiDiGraph()
    for stix_id, (object_type, label) in sorted(nodes.items(), key=lambda item: (item[1], item[0])):
        # Draw a box around each type of object, except for the objects that the graph is about
        related.add_node(stix_id, label=label, group=None if stix_id in ids else object_type)
    for source, target, relationship in sorted(edges, key=lambda e: (nodes[e[0]], nodes[e[1]], e)):
        related.add_edge(source, target, key=relationship, label=relationship)
    return related


def write_related_objects_graph(graph: MultiDiGraph, ids: Iterable[str], directory: str, hops: int = 1):
    os.makedirs(directory, exist_ok=True)
    path = os.path.join(directory, get_graph_name(hops))

    # The SVG file is moved into place last, since it's how we know that both files are complete
    with replace_file_when_complete(f"{path}.svg") as svg_file, replace_file_when_complete(f"{path}.dot") as dot_file:
        convert_directed_graph_to_image_file(
            graph,
            svg_file,
            dot_file_path=dot_file,
            key_for_node_labels="label",
            key_for_edge_labels="label",
            highlighted_nodes=ids,
            graph_attributes=GRAPH_ATTRIBUTES,
            key_for_subgraphs="group",
            rankdir="LR",
        )


def generate_object_graphs(dataset_dir: str, overwrite: bool = False) -> int:
    """
    Draw what each object in a dataset is related to, and return the number of graphs that were written.

    Relationships come from the whole dataset, since bundles with one type of object don't include them.
    """
    objects = read_objects(os.path.join(dataset_dir, STIX_BUNDLE_FILENAME))
    context = get_revocation_context(dataset_dir)
    graph = GraphBuilder().get_directed_graph_from_stix_objects(objects, context)

    # Datasets can refer to MITRE ATT&CK objects without including them
    names = [*context, *objects]
    if is_mapping(dataset_dir):
        names = [*read_objects(MITRE_ATTACK_ENTERPRISE_BUNDLE), *names]
    objects_by_id = {o["id"]: o for o in get_latest_versions(names)}

    jobs = []
    for object_type in sorted(os.listdir(dataset_dir)):
        type_dir = os.path.join(dataset_dir, object_type)
        bundle_path = os.path.join(type_dir, STIX_BUNDLE_FILENAME)
        if object_type in IGNORED_NODE_TYPES or not os.path.exists(bundle_path):
            continue

        output_dir = os.path.join(type_dir, OUTPUT_DIR_NAME)
        if overwrite:
            # Don't keep graphs of objects that have been removed, or aren't related to anything anymore
            shutil.rmtree(output_dir, ignore_errors=True)

        for external_id, ids in get_ids_by_external_id(read_objects(bundle_path)).items():
            directory = os.path.join(output_dir, external_id)
            for hops in HOPS_BY_TYPE.get(object_type, DEFAULT_HOPS):
                if os.path.exists(os.path.join(directory, f"{get_graph_name(hops)}.svg")):
                    continue
                jobs.append((ids, directory, hops))

    def draw(job: tuple[list[str], str, int]) -> bool:
        ids, directory, hops = job
        related = get_related_objects_graph(graph, ids, objects_by_id, hops)
        if not related.number_of_edges():
            return False
        write_related_objects_graph(related, ids, directory, hops)
        return True

    # Draw every graph before failing, so that one bad graph doesn't hold up the rest
    results = list(map_with_threads(draw, jobs))
    errors = [result.error for result in results if result.error]
    if errors:
        raise RuntimeError(f"Failed to draw {len(errors)} of {len(jobs)} graphs") from errors[0]
    return sum(result.value for result in results)


class GenerateObjectGraphsFlow(FlowSpec):
    """
    Draw everything that's one hop away from each object with an external ID in the latest version of each dataset (e.g. the
    malware, tools, and techniques used by an intrusion set). Run this after bundles have been split up by type of object.

    These files are written next to each bundle with one type of object:

    - `by-external-id/$external_id/related-objects-1-hop.{dot,svg}`
    - `by-external-id/$external_id/related-objects-2-hop.{dot,svg}`: only for intrusion sets, malware, and tools, and includes what the
      objects that they're related to are related to (e.g. the techniques used by malware that's used by Wizard Spider)

    Objects that aren't related to anything are left out.
    """
    overwrite = Parameter(
        "overwrite",
        help="Regenerate files that already exist (e.g. because the bundles have changed)",
        is_flag=True,
        default=False,
    )

    @step
    def start(self):
        self.dataset_dirs = sorted(
            entry.path for entry in os.scandir(OBJECT_GRAPH_DATASETS_DIR)
            if os.path.exists(os.path.join(entry.path, STIX_BUNDLE_FILENAME))
        )
        if not self.dataset_dirs:
            raise FileNotFoundError(f"No {STIX_BUNDLE_FILENAME} files found in: {OBJECT_GRAPH_DATASETS_DIR}")

        print(f"Found {len(self.dataset_dirs)} datasets")
        self.next(self.generate)

    @step
    def generate(self):
        # Process every dataset before failing, so that one bad dataset doesn't hold up the rest
        self.total, failed = 0, 0
        for i, path in enumerate(self.dataset_dirs, start=1):
            name = os.path.relpath(path, PROJECT_ROOT_DIR)
            try:
                total = generate_object_graphs(path, self.overwrite)
            except Exception as e:
                failed += 1
                print(f"Failed to process {name}: {e} ({e.__cause__})", flush=True)
            else:
                self.total += total
                print(f"{name}: {total:,} graphs ({i} of {len(self.dataset_dirs)} datasets)", flush=True)

        if failed:
            raise RuntimeError(f"Failed to process {failed} of {len(self.dataset_dirs)} datasets")

        self.next(self.end)

    @step
    def end(self):
        print(f"Generated {self.total:,} graphs")


if __name__ == "__main__":
    GenerateObjectGraphsFlow()
