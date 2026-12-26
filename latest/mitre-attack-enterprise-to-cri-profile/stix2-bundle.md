# MITRE ATT&CK Enterprise to CRI Profile


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 2,212 |
| Total edges      | 2,146 |
| Types of objects |     2 |
| Types of edges   |     1 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://ctid.mitre.org/mappings/data/cri_profile/attack-16.1/cri_profile-v2.1/enterprise/cri_profile-v2.1_attack-16.1-enterprise_stix.json>

## Objects by type

| Type             | Objects | JSON schema                                                                                                             |
|------------------|--------:|-------------------------------------------------------------------------------------------------------------------------|
| `relationship`   |   2,152 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)     |
| `infrastructure` |      60 | [JSON](infrastructure/stix2-bundle.json.json-schema.json) · [SVG](infrastructure/stix2-bundle.json.json-schema.dot.svg) |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source           | Relationship | Target           | Edges |
|------------------|--------------|------------------|------:|
| `infrastructure` | mitigates    | `attack-pattern` | 2,146 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source           | Edges |
|------------------|------:|
| `infrastructure` | 2,146 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` | 2,146 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
