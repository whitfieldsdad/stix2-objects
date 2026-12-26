# Features

- Everything is a file

| File type | Example usage |
| --------- | ----- |
| STIX 2 | Used to represent cyber threat intelligence in a structured format (e.g. information about threat actors, malware families, vulnerabilities, etc.). |
| JSON schemas | Used to describe and visualize the structure of any JSON-like file (i.e. any file in JSON, JSONL, YAML, CSV, or Parquet format). |
| CSV files | Used to store tabular data for further analysis, display in tables, etc. (e.g. within Quarto notebooks) |

## Self-documenting

- The structure of every JSON-like file is visualized as a directed acyclic graph using NetworkX, GenSON, and JSON schema
    - This makes it easier for us to understand the structure of each file, what information is available, where that information is located, etc.
    - Allows us to visually compare structural differences in objects over time (e.g. to see how the structure of `attack-pattern` objects changed from MITRE ATT&CK Enterprise V1.0 to v19.0 - or, how the structure of the entire framework changed)

- For every JSON-like file we generate a CSV file that tracks:
    - How often each key appears in the file
    - How many unique values exist for the key
    - How often the value of the key is null

- Input STIX 2 bundles are automatically partitioned by type (i.e. one output bundle is created for per object type every input bundle)
    - Makes it easy to search for objects by type
    - Allows you to see which fields are available for different types of objects (e.g. which fields are available for `attack-pattern` objects from MITRE ATT&CK, MBC, or CAPEC)

- Quarto notebooks are used to document the structure and content of each bundle
    - Notebooks are automatically generated from each STIX 2 bundle and contain information like:
        - Directed graphs for visualizing the structure and content of each bundle
        - Total objects
        - Total objects by type
        - Total edges
        - Total edges by type (e.g. `malware uses attack-pattern`, `intrusion-set uses malware`)
        - Total unique source and target objects by edge type

## Extract datasets from MITRE ATT&CK Enterprise mappings

### Cloud infrastructure

| Extracted dataset | Original dataset | Status |
|------------------|------------------|--------|
| AWS | MITRE ATT&CK Enterprise to AWS | |
| Azure | MITRE ATT&CK Enterprise to Azure | |
| GCP | MITRE ATT&CK Enterprise to GCP | |
| Microsoft 365 | MITRE ATT&CK Enterprise to Microsoft 365 | |

### Target framework

| Extracted dataset | Original dataset | Status |
|------------------|------------------|--------|
| NIST 800-53 | MITRE ATT&CK Enterprise to NIST 800-53 | |
| CIS Controls | MITRE ATT&CK Enterprise to CIS Controls | |
| CRI Profile | MITRE ATT&CK Enterprise to CRI Profile | |
| CSA CCM | MITRE ATT&CK Enterprise to CSA CCM | |
| ISO 27001 | MITRE ATT&CK Enterprise to ISO 27001 | |
| Intel vPro | MITRE ATT&CK Enterprise to Intel vPro | |
| VERIS | MITRE ATT&CK Enterprise to VERIS | |

Vulnerability groupings:

| Extracted dataset | Original dataset | Status |
|------------------|------------------|--------|
| CISA KEV | MITRE ATT&CK Enterprise to CISA KEV | |
