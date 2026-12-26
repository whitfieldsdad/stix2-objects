import os

PROJECT_ROOT_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

# Either directories of datasets, or individual datasets
DATASET_DIRS = [os.path.join(PROJECT_ROOT_DIR, name) for name in ("latest", "historical")]
#DATASET_DIRS = [
#    os.path.join(PROJECT_ROOT_DIR, "latest", name)
#    for name in ("mitre-attack-enterprise", "mitre-attack-enterprise-to-cisa-kev")
#]

LATEST_DATASET_INDEX_FILE = os.path.join(PROJECT_ROOT_DIR, "latest-datasets.json")
HISTORICAL_DATASET_INDEX_FILE = os.path.join(PROJECT_ROOT_DIR, "historical-datasets.json")
DATASET_INDEX_FILES = [LATEST_DATASET_INDEX_FILE, HISTORICAL_DATASET_INDEX_FILE]

# Graphs of how every dataset is related
DOCS_DIR = os.path.join(PROJECT_ROOT_DIR, "docs")
METRICS_FILE = os.path.join(DOCS_DIR, "metrics.json")
FRAMEWORKS_CHART_NAME = "nodes-and-edges-by-framework"
MAPPINGS_CHART_NAME = "nodes-and-edges-by-mapping"
EXTRACTED_DATASETS_CHART_NAME = "nodes-by-extracted-dataset"
DATASET_GRAPH_NAME = "relationships-between-datasets"
DATASET_OBJECT_TYPE_GRAPH_NAME = "relationships-between-datasets-by-object-type"

STIX_BUNDLE_FILENAME = "stix2-bundle.json"

# These types of objects aren't nodes in graphs
IGNORED_NODE_TYPES = {"relationship", "identity", "marking-definition", "extension-definition"}

MITRE_ATTACK_ENTERPRISE_BUNDLE = os.path.join(PROJECT_ROOT_DIR, "latest", "mitre-attack-enterprise", STIX_BUNDLE_FILENAME)

# These datasets refer to MITRE ATT&CK objects, but don't include them
DATASETS_WITH_MITRE_ATTACK_REFERENCES = {"mitre-capec", "mitre-mbc"}
MITRE_ATTACK_SHORT_NAMES = ["mitre-attack-enterprise", "mitre-attack-mobile", "mitre-attack-ics"]

# Mappings are named after both datasets (e.g. `mitre-attack-enterprise-to-nist-800-53`)
MITRE_ATTACK_ENTERPRISE_NAME = "MITRE ATT&CK Enterprise"
MAPPING_NAME_PREFIX = f"{MITRE_ATTACK_ENTERPRISE_NAME} to "
MAPPING_SHORT_NAME_PREFIX = "mitre-attack-enterprise-to-"
