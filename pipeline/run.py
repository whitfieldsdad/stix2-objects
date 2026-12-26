import os
from typing import List

import click
from metaflow import Runner

FLOWS_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), "flows")

FLOWS = [
    "hello_world",
    "extract_datasets",
    "summarize_stix_bundles",
    "generate_json_schemas",
    "generate_directed_graphs",
    "generate_object_graphs",
    "generate_notebooks",
    "render_notebooks",
    "generate_combined_graphs",
    "count_nodes_and_edges",
    "generate_charts",
    "generate_datasets_markdown_file",
]

# Click rewraps paragraphs, unless they start with \b
HELP = "\n".join([
    "Run the provided flows in the order given, or every flow if none are provided.",
    "",
    "\b",
    "Flows (in the order that they run by default):",
    *(f"  {name.replace('_', '-')}" for name in FLOWS),
])


@click.command(help=HELP)
@click.argument("stages", metavar="[FLOW]...", nargs=-1, required=False)
@click.option("--overwrite", is_flag=True, help="Regenerate files that already exist (e.g. because the bundles have changed)")
def main(stages: List[str], overwrite: bool):
    stages = list(stages) if stages else FLOWS
    stages = [stage.replace('-', '_') for stage in stages]

    # Ensure that all specified stages are valid
    invalid_stages = [stage for stage in stages if stage not in FLOWS]
    if invalid_stages:
        raise SystemExit(f"Unknown flows: {', '.join(invalid_stages)} (see --help)")

    for name in stages:
        with Runner(os.path.join(FLOWS_DIR, name, "flow.py")).run(overwrite=overwrite) as running:
            print(f"{name}: {running.status}")
            if running.status != "successful":
                raise SystemExit(f"{name} failed")


if __name__ == "__main__":
    main()
