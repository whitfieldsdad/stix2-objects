# MITRE ATT&CK Enterprise to CIS Controls


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 1,295 |
| Total edges      | 1,140 |
| Types of objects |     2 |
| Types of edges   |     1 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://ctid.mitre.org/mappings/data/cis/attack-19.1/cis-8.1.2/enterprise/cis-8.1.2_attack-19.1-enterprise_stix.json>

## Objects by type

| Type             | Objects | JSON schema                                                                                                             |
|------------------|--------:|-------------------------------------------------------------------------------------------------------------------------|
| `relationship`   |   1,143 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)     |
| `infrastructure` |     152 | [JSON](infrastructure/stix2-bundle.json.json-schema.json) · [SVG](infrastructure/stix2-bundle.json.json-schema.dot.svg) |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source           | Relationship | Target           | Edges |
|------------------|--------------|------------------|------:|
| `infrastructure` | mitigates    | `attack-pattern` | 1,140 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source           | Edges |
|------------------|------:|
| `infrastructure` | 1,140 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` | 1,140 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
