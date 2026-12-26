# MITRE ATT&CK Enterprise to CISA KEV


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 1,602 |
| Total edges      | 1,183 |
| Types of objects |     2 |
| Types of edges   |     3 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://ctid.mitre.org/mappings/data/kev/attack-16.1/kev-07.28.2025/enterprise/kev-07.28.2025_attack-16.1-enterprise_stix.json>

## Objects by type

| Type            | Objects | JSON schema                                                                                                           |
|-----------------|--------:|-----------------------------------------------------------------------------------------------------------------------|
| `relationship`  |   1,183 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)   |
| `vulnerability` |     419 | [JSON](vulnerability/stix2-bundle.json.json-schema.json) · [SVG](vulnerability/stix2-bundle.json.json-schema.dot.svg) |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source          | Relationship           | Target           | Edges |
|-----------------|------------------------|------------------|------:|
| `vulnerability` | exploitation-technique | `attack-pattern` |   460 |
| `vulnerability` | primary-impact         | `attack-pattern` |   407 |
| `vulnerability` | secondary-impact       | `attack-pattern` |   316 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source          | Edges |
|-----------------|------:|
| `vulnerability` | 1,183 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` | 1,183 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
