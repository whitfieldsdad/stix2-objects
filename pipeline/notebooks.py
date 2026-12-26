import glob
import os
import subprocess

from pipeline.constants import DATASET_DIRS, STIX_BUNDLE_FILENAME
from pipeline.files import replace_file_when_complete

FILE_EXTENSIONS = {"gfm": ".md", "html": ".html"}


def get_dataset_bundle_paths() -> list[str]:
    """
    Get the path of each dataset's STIX 2 bundle. Datasets are the top-level directories: their subdirectories hold the
    same objects, split up by type.
    """
    paths = []
    for directory in DATASET_DIRS:
        bundle_path = os.path.join(directory, STIX_BUNDLE_FILENAME)
        if os.path.exists(bundle_path):
            paths.append(bundle_path)
        else:
            paths.extend(glob.glob(os.path.join(directory, "*", STIX_BUNDLE_FILENAME)))

    if not paths:
        raise FileNotFoundError(f"No datasets found in: {', '.join(DATASET_DIRS)}")
    return sorted(paths)


def get_notebook_path(bundle_path: str) -> str:
    return os.path.splitext(bundle_path)[0] + ".qmd"


def render_notebook(notebook_path: str, output_format: str = "gfm") -> str:
    """
    Render a Quarto notebook next to it as either Markdown (`gfm`) or HTML (`html`). Markdown can be read while browsing the
    repository on GitHub, which only shows the source of Quarto notebooks.
    """
    output_file = get_output_path(notebook_path, output_format)
    with replace_file_when_complete(output_file) as path:
        # Quarto only accepts a filename here: the output is always written next to the notebook
        result = subprocess.run(
            [
                "quarto", "render", os.path.basename(notebook_path),
                "--to", output_format,
                "--output", os.path.basename(path),
            ],
            cwd=os.path.dirname(notebook_path),
            stdin=subprocess.DEVNULL,
            stdout=subprocess.PIPE,
            stderr=subprocess.STDOUT,
            text=True,
        )
        if result.returncode:
            raise RuntimeError(f"Quarto failed with exit code {result.returncode}: {result.stdout.strip()}")
    return output_file


def get_output_path(notebook_path: str, output_format: str) -> str:
    return os.path.splitext(notebook_path)[0] + FILE_EXTENSIONS[output_format]


def get_markdown_path(notebook_path: str) -> str:
    return get_output_path(notebook_path, "gfm")
