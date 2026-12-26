# MITRE ATT&CK Mobile (6.1)


## Overview

|                  |     |
|------------------|----:|
| Total objects    | 606 |
| Total edges      | 555 |
| Types of objects |  11 |
| Types of edges   |   8 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/mobile-attack/mobile-attack-6.1.json>

## Objects by type

| Type                 | Objects | JSON schema                                                                                                                     |
|----------------------|--------:|---------------------------------------------------------------------------------------------------------------------------------|
| `relationship`       |     443 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)             |
| `attack-pattern`     |      78 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)         |
| `malware`            |      50 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                       |
| `course-of-action`   |      13 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)     |
| `x-mitre-tactic`     |      13 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)         |
| `intrusion-set`      |       2 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)           |
| `tool`               |       2 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                             |
| `x-mitre-matrix`     |       2 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)         |
| `identity`           |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                     |
| `marking-definition` |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg) |
| `x-mitre-collection` |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg) |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source             | Relationship | Target           | Edges |
|--------------------|--------------|------------------|------:|
| `malware`          | uses         | `attack-pattern` |   279 |
| `course-of-action` | mitigates    | `attack-pattern` |   124 |
| `attack-pattern`   | related-to   | `x-mitre-tactic` |    99 |
| `tool`             | uses         | `attack-pattern` |    22 |
| `attack-pattern`   | revoked-by   | `attack-pattern` |    15 |
| `x-mitre-matrix`   | related-to   | `x-mitre-tactic` |    13 |
| `intrusion-set`    | uses         | `attack-pattern` |     2 |
| `intrusion-set`    | uses         | `malware`        |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source             | Edges |
|--------------------|------:|
| `malware`          |   279 |
| `course-of-action` |   124 |
| `attack-pattern`   |   114 |
| `tool`             |    22 |
| `x-mitre-matrix`   |    13 |
| `intrusion-set`    |     3 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` |   442 |
| `x-mitre-tactic` |   112 |
| `malware`        |     1 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
