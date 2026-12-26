import json
import os
import time
from typing import NamedTuple

from hodgepodge.json_schema import to_json_file
from metaflow import FlowSpec, Parameter, step
import requests
from stix2graph.graph_builder import GraphBuilder, GraphBuilderConfig

from pipeline.concurrency import map_with_threads
from pipeline.constants import (
    DATASET_DIRS,
    DATASET_INDEX_FILES,
    METRICS_FILE,
    PROJECT_ROOT_DIR,
    STIX_BUNDLE_FILENAME,
)
from pipeline.files import iter_file_paths, replace_file_when_complete
from pipeline.revocations import get_revocation_context, read_objects

DOWNLOAD_TIMEOUT = (10, 60)  # Connect and read timeouts in seconds
MAX_DOWNLOAD_ATTEMPTS = 4


class NodesAndEdges(NamedTuple):
    nodes: set[str]
    edges: set[tuple[str, str, str]]


def get_nodes_and_edges(objects: list[dict], context: list[dict], follow_revoked_references: bool) -> NodesAndEdges:
    """
    Get the IDs of the objects in a bundle, and the edges from them. Objects that are only referred to aren't included, and
    neither are relationships, identities, or marking definitions, since they aren't nodes.
    """
    config = GraphBuilderConfig(follow_revoked_references=follow_revoked_references)
    graph = GraphBuilder(config).get_directed_graph_from_stix_objects(objects, context)
    return NodesAndEdges(
        nodes={node for node, data in graph.nodes(data=True) if data},
        edges={(source, relationship, target) for source, target, relationship in graph.edges(keys=True)},
    )


def download_objects(url: str) -> list[dict]:
    """
    Download the objects in a STIX 2 bundle, and try again if the download fails, since there are more than a hundred of them.
    """
    for attempt in range(1, MAX_DOWNLOAD_ATTEMPTS + 1):
        try:
            response = requests.get(url, timeout=DOWNLOAD_TIMEOUT)
            response.raise_for_status()
            return response.json()["objects"]
        except requests.RequestException:
            if attempt == MAX_DOWNLOAD_ATTEMPTS:
                raise
            time.sleep(2 ** attempt)


def read_input(dataset: dict) -> NodesAndEdges:
    """
    Download the original version of a dataset, which still has revoked and deprecated objects. It isn't saved.
    """
    directory = os.path.join(PROJECT_ROOT_DIR, os.path.dirname(dataset["path"]))
    return get_nodes_and_edges(download_objects(dataset["url"]), get_revocation_context(directory), False)


def read_output(bundle_path: str) -> NodesAndEdges:
    return get_nodes_and_edges(read_objects(bundle_path), get_revocation_context(os.path.dirname(bundle_path)), True)


def count_unique(function, items: list) -> dict[str, int]:
    """
    Count the nodes and edges in every item. Ones that are in more than one item (e.g. two versions of a dataset) are only
    counted once.
    """
    nodes, edges, failed = set(), set(), []
    for i, result in enumerate(map_with_threads(function, items), start=1):
        if result.error:
            failed.append(f"{result.item}: {result.error}")
        else:
            nodes |= result.value.nodes
            edges |= result.value.edges

        if i % 25 == 0 or i == len(items):
            print(f"Processed {i} of {len(items)} bundles", flush=True)

    # Totals would be too low without every bundle
    if failed:
        raise RuntimeError(f"Failed to process {len(failed)} of {len(items)} bundles: {'; '.join(failed)}")
    return {"nodes": len(nodes), "edges": len(edges)}


class CountNodesAndEdgesFlow(FlowSpec):
    """
    Count the STIX 2 bundles, unique nodes, and unique edges that go into this repository, and that come out of it, and write
    the totals to `docs/metrics.json`. The input is the original version of every dataset, which is downloaded again.
    """
    overwrite = Parameter(
        "overwrite",
        help="Count everything again, even if the totals already exist",
        is_flag=True,
        default=False,
    )

    @step
    def start(self):
        self.metrics = None
        if self.overwrite or not os.path.exists(METRICS_FILE):
            datasets = []
            for path in DATASET_INDEX_FILES:
                with open(path) as f:
                    datasets += [dataset for dataset in json.load(f)["datasets"] if dataset.get("enabled", True)]

            # Bundles with one type of object have the same nodes and edges as the dataset that they're part of
            output_files = list(iter_file_paths(DATASET_DIRS, filename_patterns=[STIX_BUNDLE_FILENAME]))
            whole_datasets = [path for path in output_files if os.path.dirname(os.path.dirname(path)) in DATASET_DIRS]
            self.metrics = {
                "input": {"bundles": len(datasets), **count_unique(read_input, datasets)},
                "output": {"bundles": len(output_files), **count_unique(read_output, whole_datasets)},
            }
        self.next(self.end)

    @step
    def end(self):
        if self.metrics:
            with replace_file_when_complete(METRICS_FILE) as path:
                to_json_file(self.metrics, path, indent=4)
        print(f"{'Wrote' if self.metrics else 'Skipped'} {os.path.relpath(METRICS_FILE, PROJECT_ROOT_DIR)}: {self.metrics}")


if __name__ == "__main__":
    CountNodesAndEdgesFlow()
