# MITRE ATT&CK Enterprise (7.2)


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 9,350 |
| Total edges      | 8,690 |
| Types of objects |    11 |
| Types of edges   |    12 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-7.2.json>

## Objects by type

| Type                 | Objects | JSON schema                                                                                                                     |
|----------------------|--------:|---------------------------------------------------------------------------------------------------------------------------------|
| `relationship`       |   8,347 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)             |
| `attack-pattern`     |     428 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)         |
| `malware`            |     350 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                       |
| `intrusion-set`      |     107 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)           |
| `tool`               |      61 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                             |
| `course-of-action`   |      41 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)     |
| `x-mitre-tactic`     |      12 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)         |
| `identity`           |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                     |
| `marking-definition` |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg) |
| `x-mitre-collection` |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg) |
| `x-mitre-matrix`     |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)         |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source             | Relationship    | Target           | Edges |
|--------------------|-----------------|------------------|------:|
| `malware`          | uses            | `attack-pattern` | 3,911 |
| `intrusion-set`    | uses            | `attack-pattern` | 1,747 |
| `course-of-action` | mitigates       | `attack-pattern` | 1,068 |
| `attack-pattern`   | related-to      | `x-mitre-tactic` |   575 |
| `tool`             | uses            | `attack-pattern` |   438 |
| `intrusion-set`    | uses            | `malware`        |   299 |
| `attack-pattern`   | subtechnique-of | `attack-pattern` |   272 |
| `intrusion-set`    | uses            | `tool`           |   236 |
| `attack-pattern`   | revoked-by      | `attack-pattern` |   129 |
| `x-mitre-matrix`   | related-to      | `x-mitre-tactic` |    12 |
| `intrusion-set`    | revoked-by      | `intrusion-set`  |     2 |
| `malware`          | revoked-by      | `malware`        |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source             | Edges |
|--------------------|------:|
| `malware`          | 3,912 |
| `intrusion-set`    | 2,284 |
| `course-of-action` | 1,068 |
| `attack-pattern`   |   976 |
| `tool`             |   438 |
| `x-mitre-matrix`   |    12 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` | 7,565 |
| `x-mitre-tactic` |   587 |
| `malware`        |   300 |
| `tool`           |   236 |
| `intrusion-set`  |     2 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
