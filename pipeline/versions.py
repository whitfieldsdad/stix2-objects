import re


def split_name(name: str) -> tuple[str, str | None]:
    """
    Split the name of a dataset into its name and version (e.g. `MITRE ATT&CK Enterprise (1.0)`). Only historical datasets have
    versions in their names.
    """
    match = re.fullmatch(r"(.+) \((\d+(?:\.\d+)*(?:-[^()]+)?)\)", name)
    return (match[1], match[2]) if match else (name, None)


def get_version_key(version: str) -> tuple[tuple[int, ...], bool, str]:
    """
    Convert a version into something that can be sorted (e.g. 9.0, 10.0-beta, 10.0, 10.1). As with semantic versioning,
    pre-releases come before the release with the same number.
    """
    number, _, pre_release = version.partition("-")
    numbers = [int(part) for part in number.split(".")]
    numbers += [0] * (3 - len(numbers))
    return tuple(numbers), not pre_release, pre_release


def sort_datasets(datasets: list[dict]) -> list[dict]:
    """
    Sort datasets by name, and then by version, from newest to oldest. Use this for anything that lists datasets, so that they're
    always in the same order.
    """
    def get_version(dataset: dict) -> tuple:
        version = split_name(dataset["name"])[1]
        return (version is None, get_version_key(version or "0"))

    datasets = sorted(datasets, key=get_version, reverse=True)
    return sorted(datasets, key=lambda dataset: split_name(dataset["name"])[0].casefold())


def group_by_version(datasets: list[dict]) -> dict[str, list[dict]]:
    """
    Group versions of the same dataset by name (e.g. `MITRE ATT&CK Enterprise` for `MITRE ATT&CK Enterprise (1.0)`), and sort
    them from newest to oldest.
    """
    groups = {}
    for dataset in datasets:
        groups.setdefault(split_name(dataset["name"])[0], []).append(dataset)
    return {name: sort_datasets(versions) for name, versions in groups.items()}


def get_versions_chart_name(name: str) -> str:
    """
    Get the filename of the chart for every version of a dataset (e.g. `nodes-and-edges-by-version-of-mitre-attack-ics`).
    """
    return f"nodes-and-edges-by-version-of-{name.lower().replace('att&ck', 'attack').replace(' ', '-')}"
