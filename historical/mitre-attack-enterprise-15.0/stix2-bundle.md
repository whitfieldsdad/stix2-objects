# MITRE ATT&CK Enterprise (15.0)


## Overview

|                  |        |
|------------------|-------:|
| Total objects    | 19,596 |
| Total edges      | 18,744 |
| Types of objects |     14 |
| Types of edges   |     18 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-15.0.json>

## Objects by type

| Type                     | Objects | JSON schema                                                                                                                             |
|--------------------------|--------:|-----------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`           |  17,900 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                     |
| `attack-pattern`         |     637 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                 |
| `malware`                |     593 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                               |
| `intrusion-set`          |     149 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                   |
| `x-mitre-data-component` |     106 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg) |
| `tool`                   |      85 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                                     |
| `course-of-action`       |      43 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)             |
| `x-mitre-data-source`    |      37 | [JSON](x-mitre-data-source/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-source/stix2-bundle.json.json-schema.dot.svg)       |
| `campaign`               |      28 | [JSON](campaign/stix2-bundle.json.json-schema.json) · [SVG](campaign/stix2-bundle.json.json-schema.dot.svg)                             |
| `x-mitre-tactic`         |      14 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)                 |
| `identity`               |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                             |
| `marking-definition`     |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-collection`     |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-matrix`         |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)                 |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source                   | Relationship    | Target           | Edges |
|--------------------------|-----------------|------------------|------:|
| `malware`                | uses            | `attack-pattern` | 8,218 |
| `intrusion-set`          | uses            | `attack-pattern` | 3,387 |
| `x-mitre-data-component` | detects         | `attack-pattern` | 1,987 |
| `course-of-action`       | mitigates       | `attack-pattern` | 1,295 |
| `attack-pattern`         | related-to      | `x-mitre-tactic` |   830 |
| `tool`                   | uses            | `attack-pattern` |   749 |
| `campaign`               | uses            | `attack-pattern` |   645 |
| `intrusion-set`          | uses            | `malware`        |   540 |
| `attack-pattern`         | subtechnique-of | `attack-pattern` |   436 |
| `intrusion-set`          | uses            | `tool`           |   382 |
| `attack-pattern`         | revoked-by      | `attack-pattern` |   131 |
| `campaign`               | uses            | `malware`        |    61 |
| `campaign`               | uses            | `tool`           |    49 |
| `x-mitre-matrix`         | related-to      | `x-mitre-tactic` |    14 |
| `campaign`               | attributed-to   | `intrusion-set`  |    12 |
| `intrusion-set`          | revoked-by      | `intrusion-set`  |     6 |
| `malware`                | revoked-by      | `malware`        |     1 |
| `malware`                | revoked-by      | `tool`           |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source                   | Edges |
|--------------------------|------:|
| `malware`                | 8,220 |
| `intrusion-set`          | 4,315 |
| `x-mitre-data-component` | 1,987 |
| `attack-pattern`         | 1,397 |
| `course-of-action`       | 1,295 |
| `campaign`               |   767 |
| `tool`                   |   749 |
| `x-mitre-matrix`         |    14 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           |  Edges |
|------------------|-------:|
| `attack-pattern` | 16,848 |
| `x-mitre-tactic` |    844 |
| `malware`        |    602 |
| `tool`           |    432 |
| `intrusion-set`  |     18 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
