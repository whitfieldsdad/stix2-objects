# MITRE ATT&CK Enterprise (17.0)


## Overview

|                  |        |
|------------------|-------:|
| Total objects    | 22,264 |
| Total edges      | 21,297 |
| Types of objects |     14 |
| Types of edges   |     18 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-17.0.json>

## Objects by type

| Type                     | Objects | JSON schema                                                                                                                             |
|--------------------------|--------:|-----------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`           |  20,410 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                     |
| `attack-pattern`         |     679 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                 |
| `malware`                |     665 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                               |
| `intrusion-set`          |     167 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                   |
| `x-mitre-data-component` |     106 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg) |
| `tool`                   |      91 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                                     |
| `campaign`               |      47 | [JSON](campaign/stix2-bundle.json.json-schema.json) · [SVG](campaign/stix2-bundle.json.json-schema.dot.svg)                             |
| `course-of-action`       |      44 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)             |
| `x-mitre-data-source`    |      37 | [JSON](x-mitre-data-source/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-source/stix2-bundle.json.json-schema.dot.svg)       |
| `x-mitre-tactic`         |      14 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)                 |
| `identity`               |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                             |
| `marking-definition`     |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-collection`     |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-matrix`         |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)                 |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source                   | Relationship    | Target           | Edges |
|--------------------------|-----------------|------------------|------:|
| `malware`                | uses            | `attack-pattern` | 9,303 |
| `intrusion-set`          | uses            | `attack-pattern` | 4,045 |
| `x-mitre-data-component` | detects         | `attack-pattern` | 2,116 |
| `course-of-action`       | mitigates       | `attack-pattern` | 1,421 |
| `campaign`               | uses            | `attack-pattern` |   902 |
| `attack-pattern`         | related-to      | `x-mitre-tactic` |   874 |
| `tool`                   | uses            | `attack-pattern` |   798 |
| `intrusion-set`          | uses            | `malware`        |   614 |
| `attack-pattern`         | subtechnique-of | `attack-pattern` |   469 |
| `intrusion-set`          | uses            | `tool`           |   438 |
| `attack-pattern`         | revoked-by      | `attack-pattern` |   132 |
| `campaign`               | uses            | `malware`        |    82 |
| `campaign`               | uses            | `tool`           |    58 |
| `campaign`               | attributed-to   | `intrusion-set`  |    23 |
| `x-mitre-matrix`         | related-to      | `x-mitre-tactic` |    14 |
| `intrusion-set`          | revoked-by      | `intrusion-set`  |     6 |
| `malware`                | revoked-by      | `malware`        |     1 |
| `malware`                | revoked-by      | `tool`           |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source                   | Edges |
|--------------------------|------:|
| `malware`                | 9,305 |
| `intrusion-set`          | 5,103 |
| `x-mitre-data-component` | 2,116 |
| `attack-pattern`         | 1,475 |
| `course-of-action`       | 1,421 |
| `campaign`               | 1,065 |
| `tool`                   |   798 |
| `x-mitre-matrix`         |    14 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           |  Edges |
|------------------|-------:|
| `attack-pattern` | 19,186 |
| `x-mitre-tactic` |    888 |
| `malware`        |    697 |
| `tool`           |    497 |
| `intrusion-set`  |     29 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
