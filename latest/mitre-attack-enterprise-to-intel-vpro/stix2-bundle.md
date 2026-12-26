# MITRE ATT&CK Enterprise to Intel vPro


## Overview

|                  |     |
|------------------|----:|
| Total objects    | 267 |
| Total edges      | 231 |
| Types of objects |   2 |
| Types of edges   |  12 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://ctid.mitre.org/mappings/data/intel-vpro/attack-15.1/intel-vpro-08.20.2024/enterprise/intel-vpro-08.20.2024_attack-15.1-enterprise_stix.json>

## Objects by type

| Type             | Objects | JSON schema                                                                                                             |
|------------------|--------:|-------------------------------------------------------------------------------------------------------------------------|
| `relationship`   |     261 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)     |
| `infrastructure` |       6 | [JSON](infrastructure/stix2-bundle.json.json-schema.json) · [SVG](infrastructure/stix2-bundle.json.json-schema.dot.svg) |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source           | Relationship     | Target           | Edges |
|------------------|------------------|------------------|------:|
| `infrastructure` | crwd-ams         | `attack-pattern` |    80 |
| `infrastructure` | win11-ess-hello  | `attack-pattern` |    29 |
| `infrastructure` | win11-def        | `attack-pattern` |    18 |
| `infrastructure` | win11-hwesp      | `attack-pattern` |    17 |
| `infrastructure` | win11-vbs-mi     | `attack-pattern` |    17 |
| `infrastructure` | win11-sb         | `attack-pattern` |    15 |
| `infrastructure` | crowdstrike-heed | `attack-pattern` |    11 |
| `infrastructure` | win11-kdp        | `attack-pattern` |    11 |
| `infrastructure` | win11-bl         | `attack-pattern` |    10 |
| `infrastructure` | win11-cg         | `attack-pattern` |     9 |
| `infrastructure` | win11-sgsl       | `attack-pattern` |     8 |
| `infrastructure` | win11-pde        | `attack-pattern` |     6 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source           | Edges |
|------------------|------:|
| `infrastructure` |   231 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` |   231 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
