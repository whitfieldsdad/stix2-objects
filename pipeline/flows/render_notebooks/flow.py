import os

from hodgepodge.concurrency import map_with_threads
from metaflow import FlowSpec, Parameter, step

from pipeline.notebooks import get_dataset_bundle_paths, get_markdown_path, get_notebook_path, render_notebook


def is_markdown_up_to_date(notebook_path: str) -> bool:
    path = get_markdown_path(notebook_path)
    return os.path.exists(path) and os.path.getmtime(path) >= os.path.getmtime(notebook_path)


class RenderNotebooksFlow(FlowSpec):
    """
    Render the Quarto notebook of each dataset as Markdown. Run this after the `generate_notebooks` flow.
    """
    overwrite = Parameter(
        "overwrite",
        help="Render notebooks again, even if their Markdown files are up to date (e.g. because Quarto has changed)",
        is_flag=True,
        default=False,
    )

    @step
    def start(self):
        paths = [get_notebook_path(path) for path in get_dataset_bundle_paths()]
        self.input_files = [path for path in paths if os.path.exists(path)]
        if not self.input_files:
            raise FileNotFoundError("No notebooks found: run `poetry run pipeline generate-notebooks` first")

        print(f"Found {len(self.input_files)} notebooks ({len(paths) - len(self.input_files)} datasets don't have one)")
        self.next(self.render)

    @step
    def render(self):
        self.pending = [path for path in self.input_files if self.overwrite or not is_markdown_up_to_date(path)]

        # Render every notebook before failing, so that one bad notebook doesn't hold up the rest
        self.markdown_files = []
        failed = 0
        for result in map_with_threads(render_notebook, self.pending):
            if result.error:
                failed += 1
                print(f"Failed to render {result.item}: {result.error}", flush=True)
            else:
                self.markdown_files.append(result.value)

        if failed:
            raise RuntimeError(f"Failed to render {failed} of {len(self.pending)} notebooks")

        self.next(self.end)

    @step
    def end(self):
        skipped = len(self.input_files) - len(self.markdown_files)
        print(f"Rendered {len(self.markdown_files)} of {len(self.input_files)} notebooks ({skipped} already up to date)")


if __name__ == "__main__":
    RenderNotebooksFlow()
