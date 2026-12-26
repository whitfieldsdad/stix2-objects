# MITRE ATT&CK Enterprise (5.0)


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 6,419 |
| Total edges      | 5,999 |
| Types of objects |    11 |
| Types of edges   |    10 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-5.0.json>

## Objects by type

| Type                 | Objects | JSON schema                                                                                                                     |
|----------------------|--------:|---------------------------------------------------------------------------------------------------------------------------------|
| `relationship`       |   5,675 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)             |
| `malware`            |     296 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                       |
| `attack-pattern`     |     244 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)         |
| `intrusion-set`      |      91 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)           |
| `tool`               |      56 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                             |
| `course-of-action`   |      41 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)     |
| `x-mitre-tactic`     |      12 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)         |
| `identity`           |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                     |
| `marking-definition` |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg) |
| `x-mitre-collection` |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg) |
| `x-mitre-matrix`     |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)         |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source             | Relationship | Target           | Edges |
|--------------------|--------------|------------------|------:|
| `malware`          | uses         | `attack-pattern` | 3,006 |
| `intrusion-set`    | uses         | `attack-pattern` | 1,220 |
| `course-of-action` | mitigates    | `attack-pattern` |   656 |
| `tool`             | uses         | `attack-pattern` |   339 |
| `attack-pattern`   | related-to   | `x-mitre-tactic` |   314 |
| `intrusion-set`    | uses         | `malware`        |   245 |
| `intrusion-set`    | uses         | `tool`           |   204 |
| `x-mitre-matrix`   | related-to   | `x-mitre-tactic` |    12 |
| `intrusion-set`    | revoked-by   | `intrusion-set`  |     2 |
| `malware`          | revoked-by   | `malware`        |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source             | Edges |
|--------------------|------:|
| `malware`          | 3,007 |
| `intrusion-set`    | 1,671 |
| `course-of-action` |   656 |
| `tool`             |   339 |
| `attack-pattern`   |   314 |
| `x-mitre-matrix`   |    12 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` | 5,221 |
| `x-mitre-tactic` |   326 |
| `malware`        |   246 |
| `tool`           |   204 |
| `intrusion-set`  |     2 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
