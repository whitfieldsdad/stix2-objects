# MITRE ATT&CK Enterprise to Azure


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 1,009 |
| Total edges      |   938 |
| Types of objects |     2 |
| Types of edges   |     1 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://ctid.mitre.org/mappings/data/azure/attack-16.1/azure-04.26.2025/enterprise/azure-04.26.2025_attack-16.1-enterprise_stix.json>

## Objects by type

| Type             | Objects | JSON schema                                                                                                             |
|------------------|--------:|-------------------------------------------------------------------------------------------------------------------------|
| `relationship`   |     971 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)     |
| `infrastructure` |      38 | [JSON](infrastructure/stix2-bundle.json.json-schema.json) · [SVG](infrastructure/stix2-bundle.json.json-schema.dot.svg) |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source           | Relationship     | Target           | Edges |
|------------------|------------------|------------------|------:|
| `infrastructure` | technique-scores | `attack-pattern` |   938 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source           | Edges |
|------------------|------:|
| `infrastructure` |   938 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` |   938 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
