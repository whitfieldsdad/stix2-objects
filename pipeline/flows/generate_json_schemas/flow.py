import os

from hodgepodge.json_schema import (
    get_json_schema_from_file,
    json_schema_to_dot_file,
    json_schema_to_image_file,
    to_json_file,
)
from metaflow import FlowSpec, Parameter, step

from pipeline.concurrency import map_with_threads
from pipeline.constants import DATASET_DIRS, STIX_BUNDLE_FILENAME
from pipeline.files import iter_file_paths, replace_file_when_complete


def generate_json_schema_files(input_file: str, overwrite: bool) -> list[str]:
    """
    Write the JSON schema of a file next to it as JSON, and as a graph in DOT and SVG format. Returns the paths of the files
    written.
    """
    writers = {
        f"{input_file}.json-schema.json": lambda schema, path: to_json_file(schema, path, indent=4),
        f"{input_file}.json-schema.dot": json_schema_to_dot_file,
        f"{input_file}.json-schema.dot.svg": json_schema_to_image_file,
    }
    if not overwrite:
        writers = {path: write for path, write in writers.items() if not os.path.exists(path)}
    if not writers:
        return []

    schema = get_json_schema_from_file(input_file)
    for output_file, write in writers.items():
        with replace_file_when_complete(output_file) as path:
            write(schema, path)
    return list(writers)


class GenerateJSONSchemasFlow(FlowSpec):
    """
    Generate a JSON schema for each STIX 2 bundle, and visualize it as a DOT and SVG file.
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
        # Process every bundle before failing, so that one bad bundle doesn't hold up the rest
        self.output_files = []
        failed = 0
        for i, result in enumerate(map_with_threads(lambda path: generate_json_schema_files(path, self.overwrite), self.input_files), start=1):
            if result.error:
                failed += 1
                print(f"Failed to process {result.item}: {result.error}", flush=True)
            else:
                self.output_files.extend(result.value)

            if i % 100 == 0 or i == len(self.input_files):
                print(f"Processed {i} of {len(self.input_files)} bundles", flush=True)

        if failed:
            raise RuntimeError(f"Failed to process {failed} of {len(self.input_files)} bundles")

        self.next(self.end)

    @step
    def end(self):
        print(f"Wrote {len(self.output_files)} files for {len(self.input_files)} STIX 2 bundles")


if __name__ == "__main__":
    GenerateJSONSchemasFlow()
