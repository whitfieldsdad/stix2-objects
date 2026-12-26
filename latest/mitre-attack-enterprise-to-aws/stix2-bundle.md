# MITRE ATT&CK Enterprise to AWS


## Overview

|                  |     |
|------------------|----:|
| Total objects    | 552 |
| Total edges      | 507 |
| Types of objects |   2 |
| Types of edges   |   1 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://ctid.mitre.org/mappings/data/aws/attack-19.1/aws-11.06.2026/enterprise/aws-11.06.2026_attack-19.1-enterprise_stix.json>

## Objects by type

| Type             | Objects | JSON schema                                                                                                             |
|------------------|--------:|-------------------------------------------------------------------------------------------------------------------------|
| `relationship`   |     522 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)     |
| `infrastructure` |      30 | [JSON](infrastructure/stix2-bundle.json.json-schema.json) · [SVG](infrastructure/stix2-bundle.json.json-schema.dot.svg) |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source           | Relationship     | Target           | Edges |
|------------------|------------------|------------------|------:|
| `infrastructure` | technique-scores | `attack-pattern` |   507 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source           | Edges |
|------------------|------:|
| `infrastructure` |   507 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` |   507 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
