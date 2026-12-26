import csv
import os

from hodgepodge.files import replace_file_when_complete


def write_csv_file(path: str, header: list[str], rows: list):
    with replace_file_when_complete(path) as temp_path:
        with open(temp_path, "w", newline="") as f:
            writer = csv.writer(f, lineterminator="\n")
            writer.writerow(header)
            writer.writerows(rows)


def write_csv_file_unless_empty(path: str, header: list[str], rows: list):
    # Some bundles don't have any edges (any more, if there's a file left over from a previous run)
    if rows:
        write_csv_file(path, header, rows)
    elif os.path.exists(path):
        os.remove(path)
