# MITRE ATT&CK Mobile (3.0)


## Overview

|                  |     |
|------------------|----:|
| Total objects    | 443 |
| Total edges      | 394 |
| Types of objects |  11 |
| Types of edges   |   7 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/mobile-attack/mobile-attack-3.0.json>

## Objects by type

| Type                 | Objects | JSON schema                                                                                                                     |
|----------------------|--------:|---------------------------------------------------------------------------------------------------------------------------------|
| `relationship`       |     299 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)             |
| `attack-pattern`     |      66 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)         |
| `malware`            |      44 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                       |
| `course-of-action`   |      14 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)     |
| `x-mitre-tactic`     |      13 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-matrix`     |       2 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)         |
| `identity`           |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                     |
| `intrusion-set`      |       1 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)           |
| `marking-definition` |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg) |
| `tool`               |       1 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                             |
| `x-mitre-collection` |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg) |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source             | Relationship | Target           | Edges |
|--------------------|--------------|------------------|------:|
| `malware`          | uses         | `attack-pattern` |   173 |
| `course-of-action` | mitigates    | `attack-pattern` |   106 |
| `attack-pattern`   | related-to   | `x-mitre-tactic` |    82 |
| `attack-pattern`   | revoked-by   | `attack-pattern` |    15 |
| `x-mitre-matrix`   | related-to   | `x-mitre-tactic` |    13 |
| `tool`             | uses         | `attack-pattern` |     4 |
| `intrusion-set`    | uses         | `malware`        |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source             | Edges |
|--------------------|------:|
| `malware`          |   173 |
| `course-of-action` |   106 |
| `attack-pattern`   |    97 |
| `x-mitre-matrix`   |    13 |
| `tool`             |     4 |
| `intrusion-set`    |     1 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` |   298 |
| `x-mitre-tactic` |    95 |
| `malware`        |     1 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
