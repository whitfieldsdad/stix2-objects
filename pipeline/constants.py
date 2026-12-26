import os

PROJECT_ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Either directories of datasets, or individual datasets
DATASET_DIRS = [os.path.join(PROJECT_ROOT_DIR, name) for name in ("latest", "historical")]
#DATASET_DIRS = [
#    os.path.join(PROJECT_ROOT_DIR, "latest", name)
#    for name in ("mitre-attack-enterprise", "mitre-attack-enterprise-to-cisa-kev")
#]

DATASET_INDEX_FILES = [os.path.join(PROJECT_ROOT_DIR, f"{name}-datasets.json") for name in ("latest", "historical")]

STIX_BUNDLE_FILENAME = "stix2-bundle.json"

MITRE_ATTACK_ENTERPRISE_BUNDLE = os.path.join(PROJECT_ROOT_DIR, "latest", "mitre-attack-enterprise", STIX_BUNDLE_FILENAME)

# Mappings are named after both datasets (e.g. `mitre-attack-enterprise-to-nist-800-53`)
MITRE_ATTACK_ENTERPRISE_NAME = "MITRE ATT&CK Enterprise"
MAPPING_NAME_PREFIX = f"{MITRE_ATTACK_ENTERPRISE_NAME} to "
MAPPING_SHORT_NAME_PREFIX = "mitre-attack-enterprise-to-"
