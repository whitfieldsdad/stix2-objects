# MITRE ATT&CK Enterprise to VERIS


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 1,448 |
| Total edges      | 1,250 |
| Types of objects |     2 |
| Types of edges   |     1 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://ctid.mitre.org/mappings/data/veris/attack-19.1/veris-1.4.1/enterprise/veris-1.4.1_attack-19.1-enterprise_stix.json>

## Objects by type

| Type             | Objects | JSON schema                                                                                                             |
|------------------|--------:|-------------------------------------------------------------------------------------------------------------------------|
| `relationship`   |   1,255 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)     |
| `attack-pattern` |     193 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg) |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source           | Relationship | Target           | Edges |
|------------------|--------------|------------------|------:|
| `attack-pattern` | related-to   | `attack-pattern` | 1,250 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source           | Edges |
|------------------|------:|
| `attack-pattern` | 1,250 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` | 1,250 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
