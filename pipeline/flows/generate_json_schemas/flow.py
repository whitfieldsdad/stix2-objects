from hodgepodge.concurrency import map_with_threads
from hodgepodge.files import iter_file_paths
from hodgepodge.json_schema import generate_json_schema_views_of_file
from metaflow import FlowSpec, Parameter, step

from pipeline.constants import DATASET_DIRS, STIX_BUNDLE_FILENAME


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
        def generate(path):
            return generate_json_schema_views_of_file(
                path,
                generate_json_schema_file=True,
                generate_dot_file=True,
                generate_svg_file=True,
                overwrite=self.overwrite,
                quiet=True,
            )

        # Process every bundle before failing, so that one bad bundle doesn't hold up the rest
        self.output_files = []
        failed = 0
        for i, result in enumerate(map_with_threads(generate, self.input_files), start=1):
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
