# MITRE ATT&CK Enterprise (6.2)


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 6,786 |
| Total edges      | 6,360 |
| Types of objects |    11 |
| Types of edges   |    10 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-6.2.json>

## Objects by type

| Type                 | Objects | JSON schema                                                                                                                     |
|----------------------|--------:|---------------------------------------------------------------------------------------------------------------------------------|
| `relationship`       |   6,005 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)             |
| `malware`            |     306 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                       |
| `attack-pattern`     |     266 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)         |
| `intrusion-set`      |      94 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)           |
| `tool`               |      58 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                             |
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
| `malware`          | uses         | `attack-pattern` | 3,159 |
| `intrusion-set`    | uses         | `attack-pattern` | 1,319 |
| `course-of-action` | mitigates    | `attack-pattern` |   697 |
| `tool`             | uses         | `attack-pattern` |   350 |
| `attack-pattern`   | related-to   | `x-mitre-tactic` |   343 |
| `intrusion-set`    | uses         | `malware`        |   264 |
| `intrusion-set`    | uses         | `tool`           |   213 |
| `x-mitre-matrix`   | related-to   | `x-mitre-tactic` |    12 |
| `intrusion-set`    | revoked-by   | `intrusion-set`  |     2 |
| `malware`          | revoked-by   | `malware`        |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source             | Edges |
|--------------------|------:|
| `malware`          | 3,160 |
| `intrusion-set`    | 1,798 |
| `course-of-action` |   697 |
| `tool`             |   350 |
| `attack-pattern`   |   343 |
| `x-mitre-matrix`   |    12 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` | 5,525 |
| `x-mitre-tactic` |   355 |
| `malware`        |   265 |
| `tool`           |   213 |
| `intrusion-set`  |     2 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
