from functools import lru_cache
import json
import os

from stix2graph.revocations import get_revoked_by_relationships

from pipeline.constants import MAPPING_SHORT_NAME_PREFIX, MITRE_ATTACK_ENTERPRISE_BUNDLE


def is_mapping(directory: str) -> bool:
    """
    Check if a directory holds a mapping to MITRE ATT&CK Enterprise, or one of its types of objects (e.g. `relationship`).
    """
    names = (os.path.basename(directory), os.path.basename(os.path.dirname(directory)))
    return any(name.startswith(MAPPING_SHORT_NAME_PREFIX) for name in names)


def get_revocation_context(directory: str) -> list[dict]:
    """
    Get the relationships that are needed to follow references to revoked objects, if they aren't in the bundle itself.

    Mappings can be based on an older version of MITRE ATT&CK Enterprise, but don't say which techniques have been revoked.
    Everything else is left alone, so that historical datasets aren't changed by newer ones.
    """
    return read_revoked_by_relationships(MITRE_ATTACK_ENTERPRISE_BUNDLE) if is_mapping(directory) else []


@lru_cache(maxsize=1)
def read_revoked_by_relationships(bundle_path: str) -> list[dict]:
    with open(bundle_path) as f:
        return list(get_revoked_by_relationships(json.load(f)["objects"]).values())
