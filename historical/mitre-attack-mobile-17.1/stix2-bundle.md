# MITRE ATT&CK Mobile (17.1)


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 2,075 |
| Total edges      | 1,917 |
| Types of objects |    14 |
| Types of edges   |    13 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/mobile-attack/mobile-attack-17.1.json>

## Objects by type

| Type                     | Objects | JSON schema                                                                                                                             |
|--------------------------|--------:|-----------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`           |   1,766 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                     |
| `attack-pattern`         |     121 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                 |
| `malware`                |     116 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                               |
| `x-mitre-data-component` |      17 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg) |
| `intrusion-set`          |      15 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                   |
| `course-of-action`       |      13 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)             |
| `x-mitre-tactic`         |      12 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)                 |
| `x-mitre-data-source`    |       6 | [JSON](x-mitre-data-source/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-source/stix2-bundle.json.json-schema.dot.svg)       |
| `campaign`               |       3 | [JSON](campaign/stix2-bundle.json.json-schema.json) · [SVG](campaign/stix2-bundle.json.json-schema.dot.svg)                             |
| `tool`                   |       2 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                                     |
| `identity`               |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                             |
| `marking-definition`     |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-collection`     |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-matrix`         |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)                 |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source                   | Relationship    | Target           | Edges |
|--------------------------|-----------------|------------------|------:|
| `malware`                | uses            | `attack-pattern` | 1,228 |
| `x-mitre-data-component` | detects         | `attack-pattern` |   168 |
| `course-of-action`       | mitigates       | `attack-pattern` |   163 |
| `attack-pattern`         | related-to      | `x-mitre-tactic` |   139 |
| `attack-pattern`         | revoked-by      | `attack-pattern` |    50 |
| `attack-pattern`         | subtechnique-of | `attack-pattern` |    46 |
| `campaign`               | uses            | `attack-pattern` |    44 |
| `intrusion-set`          | uses            | `attack-pattern` |    29 |
| `tool`                   | uses            | `attack-pattern` |    22 |
| `intrusion-set`          | uses            | `malware`        |    13 |
| `x-mitre-matrix`         | related-to      | `x-mitre-tactic` |    12 |
| `campaign`               | uses            | `malware`        |     2 |
| `campaign`               | attributed-to   | `intrusion-set`  |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source                   | Edges |
|--------------------------|------:|
| `malware`                | 1,228 |
| `attack-pattern`         |   235 |
| `x-mitre-data-component` |   168 |
| `course-of-action`       |   163 |
| `campaign`               |    47 |
| `intrusion-set`          |    42 |
| `tool`                   |    22 |
| `x-mitre-matrix`         |    12 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` | 1,750 |
| `x-mitre-tactic` |   151 |
| `malware`        |    15 |
| `intrusion-set`  |     1 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
