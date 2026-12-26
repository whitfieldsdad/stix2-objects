import contextlib
import fnmatch
import glob
import itertools
import os
from typing import Iterable, Iterator, List, Optional, Set, Union


def iter_file_paths(
        roots: Union[str, Iterable[str]], 
        include_files: bool = True,
        include_directories: bool = False,
        filename_patterns: Optional[Iterable[str]] = None,
        excluded_filename_patterns: Optional[Iterable[str]] = None,
        follow_symlinks: bool = False) -> Iterator[str]:
    """
    Search for files and directories matching the provided criteria.

    Roots can be files, directories, or glob patterns (e.g. `~/data/2024-*`, `data/**/*.json`). Directories, including
    those matched by a glob pattern, are searched recursively.
    """
    if not (include_files or include_directories):
        raise ValueError('At least one of include_files or include_directories must be True')

    roots = [roots] if isinstance(roots, str) else roots
    roots = list(itertools.chain.from_iterable(expand_glob(root) for root in roots))

    if len(roots) > 1:
        roots = get_non_overlapping_paths(roots)

    for root in roots:
        for path in _iter_file_paths(
            root=root,
            follow_symlinks=follow_symlinks,
            include_files=include_files,
            include_directories=include_directories,
        ):
            if filename_patterns or excluded_filename_patterns:
                filename = os.path.basename(path)
                if filename_patterns and not any(fnmatch.fnmatch(filename, pattern) for pattern in filename_patterns):
                    continue
            
                if excluded_filename_patterns and any(fnmatch.fnmatch(filename, pattern) for pattern in excluded_filename_patterns):
                    continue
            
            yield path


def _iter_file_paths(
        root: str,
        follow_symlinks: bool = False,
        include_files: bool = True,
        include_directories: bool = False) -> Iterator[str]:

    if os.path.exists(root):
        if not os.path.isdir(root):
            yield root
        else:
            for directory, subdirectories, filenames in os.walk(root, followlinks=follow_symlinks):
                if include_directories:
                    for subdirectory in subdirectories:
                        yield os.path.join(directory, subdirectory)

                if include_files:
                    for filename in filenames:
                        yield os.path.join(directory, filename)


def expand_glob(path: str) -> List[str]:
    """
    Get the real paths of the files and directories matching a path or glob pattern (e.g. `~/data/2024-*`).

    Environment variables and `~` are expanded, and `**` matches any number of nested directories.

    Paths that exist are never treated as patterns, so names containing glob characters (e.g. `data[1].json`) can be
    used as is.
    """
    path = os.path.expanduser(os.path.expandvars(path))
    if glob.has_magic(path) and not os.path.lexists(path):
        return sorted({os.path.realpath(match) for match in glob.iglob(path, recursive=True)})
    return [os.path.realpath(path)]


def get_non_overlapping_paths(paths: Iterable[str]) -> Set[str]:
    """
    Returns a set of non-overlapping paths from the given iterable of paths.
    
    A path is considered overlapping if it is a subpath of another path in the set.
    """
    paths = sorted(set(paths))
    non_overlapping_paths = set()
    for path in paths:
        if not any(path_overlaps(path, other) for other in non_overlapping_paths):
            non_overlapping_paths.add(path)
    return non_overlapping_paths


def path_overlaps(a: str, b: str, resolve: bool = False) -> bool:
    """
    Checks if path `a` overlaps with path `b`. 
    
    Paths are considered to overlap if one is a subpath of the other. 
    
    For example:

    `/usr/local/bin` overlaps with `/usr/local` as they share a common prefix of `/usr/local`.
    """
    if resolve:
        a = get_real_path(a)
        b = get_real_path(b)

    a = os.path.join(a, '')
    b = os.path.join(b, '')
    return a.startswith(b) or b.startswith(a)


def get_real_path(path: str) -> str:
    """
    Get the real path of `path` by:

    - Expanding environment variables
    - Expanding user home directory
    - Resolving symbolic links
    """
    fs = [ 
        os.path.expandvars,
        os.path.expanduser,
        os.path.realpath,
    ]
    for f in fs:
        path = f(path)
    return path


@contextlib.contextmanager
def replace_file_when_complete(path: str) -> Iterator[str]:
    """
    Yield a temporary path to write to, and move it to the provided path on success.

    This way, a file that exists is always complete, even if an earlier run was interrupted.
    """
    directory, filename = os.path.split(path)

    # Keep the file extension, since it can determine the output format (e.g. PNG or SVG)
    temp_path = os.path.join(directory, f'.tmp-{filename}')
    try:
        yield temp_path
        os.replace(temp_path, path)
    finally:
        with contextlib.suppress(FileNotFoundError):
            os.remove(temp_path)
