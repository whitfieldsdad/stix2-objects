# MITRE ATT&CK Enterprise (9.0)


## Overview

|                  |        |
|------------------|-------:|
| Total objects    | 12,215 |
| Total edges      | 11,412 |
| Types of objects |     11 |
| Types of edges   |     12 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-9.0.json>

## Objects by type

| Type                 | Objects | JSON schema                                                                                                                     |
|----------------------|--------:|---------------------------------------------------------------------------------------------------------------------------------|
| `relationship`       |  10,987 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)             |
| `attack-pattern`     |     552 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)         |
| `malware`            |     424 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                       |
| `intrusion-set`      |     122 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)           |
| `tool`               |      70 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                             |
| `course-of-action`   |      42 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)     |
| `x-mitre-tactic`     |      14 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)         |
| `identity`           |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                     |
| `marking-definition` |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg) |
| `x-mitre-collection` |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg) |
| `x-mitre-matrix`     |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)         |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source             | Relationship    | Target           | Edges |
|--------------------|-----------------|------------------|------:|
| `malware`          | uses            | `attack-pattern` | 5,335 |
| `intrusion-set`    | uses            | `attack-pattern` | 2,414 |
| `course-of-action` | mitigates       | `attack-pattern` | 1,297 |
| `attack-pattern`   | related-to      | `x-mitre-tactic` |   718 |
| `tool`             | uses            | `attack-pattern` |   479 |
| `intrusion-set`    | uses            | `malware`        |   376 |
| `attack-pattern`   | subtechnique-of | `attack-pattern` |   367 |
| `intrusion-set`    | uses            | `tool`           |   279 |
| `attack-pattern`   | revoked-by      | `attack-pattern` |   129 |
| `x-mitre-matrix`   | related-to      | `x-mitre-tactic` |    14 |
| `intrusion-set`    | revoked-by      | `intrusion-set`  |     3 |
| `malware`          | revoked-by      | `malware`        |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source             | Edges |
|--------------------|------:|
| `malware`          | 5,336 |
| `intrusion-set`    | 3,072 |
| `course-of-action` | 1,297 |
| `attack-pattern`   | 1,214 |
| `tool`             |   479 |
| `x-mitre-matrix`   |    14 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           |  Edges |
|------------------|-------:|
| `attack-pattern` | 10,021 |
| `x-mitre-tactic` |    732 |
| `malware`        |    377 |
| `tool`           |    279 |
| `intrusion-set`  |      3 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
