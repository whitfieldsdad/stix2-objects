import json
import os

import altair as alt
from metaflow import FlowSpec, Parameter, step
import polars as pl

from pipeline.constants import (
    DOCS_DIR,
    EXTRACTED_DATASETS_CHART_NAME,
    FRAMEWORKS_CHART_NAME,
    IGNORED_NODE_TYPES,
    HISTORICAL_DATASET_INDEX_FILE,
    LATEST_DATASET_INDEX_FILE,
    MAPPING_NAME_PREFIX,
    MAPPING_SHORT_NAME_PREFIX,
    MAPPINGS_CHART_NAME,
    PROJECT_ROOT_DIR,
)
from pipeline.files import replace_file_when_complete
from pipeline.versions import get_versions_chart_name, group_by_version, sort_datasets

COLORS = {"Nodes": "#257de0", "Edges": "#f47230"}
TEXT_COLOR = "#444444"
GRID_COLOR = "#e6e6e6"

BAR_HEIGHT = 13
CHART_WIDTH = 560


def read_datasets(index_file: str) -> list[dict]:
    with open(index_file) as f:
        return [dataset for dataset in json.load(f)["datasets"] if dataset.get("enabled", True)]


def get_directories(datasets: list[dict]) -> dict[str, str]:
    return {dataset["name"]: os.path.join(PROJECT_ROOT_DIR, os.path.dirname(dataset["path"])) for dataset in datasets}


def group_datasets(datasets: dict[str, str]) -> dict[str, dict[str, str]]:
    """
    Group the latest version of each dataset by the chart that it's in, including the datasets that the `extract_datasets` flow extracts from mappings.

    Args:
        datasets: Directories by dataset name.
    """
    mappings = {name: directory for name, directory in datasets.items() if name.startswith(MAPPING_NAME_PREFIX)}
    return {
        FRAMEWORKS_CHART_NAME: {name: directory for name, directory in datasets.items() if name not in mappings},
        MAPPINGS_CHART_NAME: mappings,
        EXTRACTED_DATASETS_CHART_NAME: {
            name.removeprefix(MAPPING_NAME_PREFIX): directory.replace(MAPPING_SHORT_NAME_PREFIX, "")
            for name, directory in mappings.items()
        },
    }


def count_nodes_and_edges(datasets: dict[str, str]) -> pl.DataFrame:
    """
    Count the nodes and edges in each dataset, using the files that the `summarize_stix_bundles` flow writes to its directory.

    Args:
        datasets: Directories by dataset name.
    """
    rows = []
    for name, directory in datasets.items():
        nodes = pl.read_csv(os.path.join(directory, "total-objects-by-type.csv"))
        nodes = nodes.filter(~pl.col("object_type").is_in(list(IGNORED_NODE_TYPES)))["total_objects"].sum()

        # Datasets without any edges don't have this file
        path = os.path.join(directory, "total-edges-by-edge-type.csv")
        edges = pl.read_csv(path)["total_edges"].sum() if os.path.exists(path) else 0
        rows.append({"dataset": name, "Nodes": nodes, "Edges": edges})
    return pl.DataFrame(rows)


def get_chart(totals: pl.DataFrame) -> alt.LayerChart:
    """
    Get a horizontal bar chart with two bars per dataset: one for nodes, and one for edges. If none of them have
    any edges, there's only one bar. Datasets are in the
    same order as the totals.
    """
    names = totals["dataset"].to_list()
    kinds = [kind for kind in COLORS if totals[kind].sum()]
    df = totals.unpivot(on=kinds, index="dataset", variable_name="kind", value_name="total")

    # Leave room for the label of the longest bar
    x = alt.X("total:Q", title=None, scale=alt.Scale(domain=[0, df["total"].max() * 1.1], nice=False), axis=alt.Axis(
        format=",d", tickCount=6, ticks=False, domain=False, gridColor=GRID_COLOR, labelFlush=False))
    y = alt.Y("dataset:N", title=None, sort=names, scale=alt.Scale(paddingInner=0.3), axis=alt.Axis(
        labelLimit=400, labelPadding=6, ticks=False))
    offset = alt.YOffset("kind:N", sort=kinds, scale=alt.Scale(paddingInner=0.12))
    color = alt.Color("kind:N", title=None, sort=kinds, scale=alt.Scale(domain=kinds, range=[COLORS[kind] for kind in kinds]),
                      legend=alt.Legend(orient="top", symbolType="square"))

    bars = df.plot.bar(x=x, y=y, yOffset=offset, color=color)
    labels = alt.Chart(df).mark_text(align="left", dx=4, fontSize=10, color=TEXT_COLOR).encode(
        x=x, y=y, yOffset=offset, text=alt.Text("total:Q", format=",d"))
    return (
        alt.layer(bars, labels)
        .properties(width=CHART_WIDTH, height=alt.Step(BAR_HEIGHT), background="white", title=alt.Title(
            f"Total {' and '.join(kinds).lower()} by bundle", anchor="start", fontSize=14, color=TEXT_COLOR, offset=8))
        .configure_view(stroke=None)
        .configure_axis(labelFontSize=12, labelColor=TEXT_COLOR)
        .configure_legend(labelFontSize=12, labelColor=TEXT_COLOR)
    )


class GenerateChartsFlow(FlowSpec):
    """
    Draw the number of nodes and edges in each version of each dataset. Run this after the `summarize_stix_bundles`
    flow, since it uses its totals. These files are written to `docs`:

    - `nodes-and-edges-by-framework.svg`: individual frameworks (e.g. MITRE CAPEC)
    - `nodes-and-edges-by-mapping.svg`: mappings to MITRE ATT&CK Enterprise
    - `nodes-by-extracted-dataset.svg`: datasets that were extracted from the mappings, which don't have any edges
    - `nodes-and-edges-by-version-of-*.svg`: historical versions of a dataset (e.g. MITRE ATT&CK ICS), from newest to oldest
    """
    overwrite = Parameter(
        "overwrite",
        help="Has no effect, since these files are always regenerated (every flow in the pipeline needs this option)",
        is_flag=True,
        default=False,
    )

    @step
    def start(self):
        self.charts = group_datasets(get_directories(sort_datasets(read_datasets(LATEST_DATASET_INDEX_FILE))))
        for name, versions in group_by_version(read_datasets(HISTORICAL_DATASET_INDEX_FILE)).items():
            self.charts[get_versions_chart_name(name)] = get_directories(versions)
        print(f"Found datasets for {len(self.charts)} charts")
        self.next(self.draw)

    @step
    def draw(self):
        os.makedirs(DOCS_DIR, exist_ok=True)
        self.output_files = []
        for name, datasets in self.charts.items():
            output_file = os.path.join(DOCS_DIR, f"{name}.svg")
            with replace_file_when_complete(output_file) as path:
                get_chart(count_nodes_and_edges(datasets)).save(path)
            self.output_files.append(output_file)
        self.next(self.end)

    @step
    def end(self):
        for path in self.output_files:
            print(f"Wrote {os.path.relpath(path, PROJECT_ROOT_DIR)}")


if __name__ == "__main__":
    GenerateChartsFlow()
