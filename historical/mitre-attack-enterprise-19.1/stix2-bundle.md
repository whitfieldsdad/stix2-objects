# MITRE ATT&CK Enterprise (19.1)


## Overview

|                  |        |
|------------------|-------:|
| Total objects    | 25,397 |
| Total edges      | 27,826 |
| Types of objects |     15 |
| Types of edges   |     20 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-19.1.json>

## Objects by type

| Type                         | Objects | JSON schema                                                                                                                                     |
|------------------------------|--------:|-------------------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`               |  21,025 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                             |
| `x-mitre-analytic`           |   1,758 | [JSON](x-mitre-analytic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-analytic/stix2-bundle.json.json-schema.dot.svg)                     |
| `malware`                    |     726 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                                       |
| `attack-pattern`             |     697 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                         |
| `x-mitre-detection-strategy` |     697 | [JSON](x-mitre-detection-strategy/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-detection-strategy/stix2-bundle.json.json-schema.dot.svg) |
| `intrusion-set`              |     174 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                           |
| `x-mitre-data-component`     |     106 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg)         |
| `tool`                       |      95 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                                             |
| `campaign`                   |      56 | [JSON](campaign/stix2-bundle.json.json-schema.json) · [SVG](campaign/stix2-bundle.json.json-schema.dot.svg)                                     |
| `course-of-action`           |      44 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)                     |
| `x-mitre-tactic`             |      15 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)                         |
| `identity`                   |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                                     |
| `marking-definition`         |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)                 |
| `x-mitre-collection`         |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg)                 |
| `x-mitre-matrix`             |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)                         |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source                       | Relationship    | Target                       |  Edges |
|------------------------------|-----------------|------------------------------|-------:|
| `malware`                    | uses            | `attack-pattern`             | 10,342 |
| `intrusion-set`              | uses            | `attack-pattern`             |  4,546 |
| `x-mitre-analytic`           | related-to      | `x-mitre-data-component`     |  4,170 |
| `x-mitre-analytic`           | related-to      | `x-mitre-detection-strategy` |  1,745 |
| `course-of-action`           | mitigates       | `attack-pattern`             |  1,448 |
| `campaign`                   | uses            | `attack-pattern`             |  1,146 |
| `attack-pattern`             | related-to      | `x-mitre-tactic`             |    872 |
| `tool`                       | uses            | `attack-pattern`             |    869 |
| `x-mitre-detection-strategy` | detects         | `attack-pattern`             |    697 |
| `intrusion-set`              | uses            | `malware`                    |    673 |
| `attack-pattern`             | subtechnique-of | `attack-pattern`             |    476 |
| `intrusion-set`              | uses            | `tool`                       |    472 |
| `attack-pattern`             | revoked-by      | `attack-pattern`             |    149 |
| `campaign`                   | uses            | `malware`                    |     91 |
| `campaign`                   | uses            | `tool`                       |     81 |
| `campaign`                   | attributed-to   | `intrusion-set`              |     26 |
| `x-mitre-matrix`             | related-to      | `x-mitre-tactic`             |     15 |
| `intrusion-set`              | revoked-by      | `intrusion-set`              |      6 |
| `malware`                    | revoked-by      | `malware`                    |      1 |
| `malware`                    | revoked-by      | `tool`                       |      1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source                       |  Edges |
|------------------------------|-------:|
| `malware`                    | 10,344 |
| `x-mitre-analytic`           |  5,915 |
| `intrusion-set`              |  5,697 |
| `attack-pattern`             |  1,497 |
| `course-of-action`           |  1,448 |
| `campaign`                   |  1,344 |
| `tool`                       |    869 |
| `x-mitre-detection-strategy` |    697 |
| `x-mitre-matrix`             |     15 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target                       |  Edges |
|------------------------------|-------:|
| `attack-pattern`             | 19,673 |
| `x-mitre-data-component`     |  4,170 |
| `x-mitre-detection-strategy` |  1,745 |
| `x-mitre-tactic`             |    887 |
| `malware`                    |    765 |
| `tool`                       |    554 |
| `intrusion-set`              |     32 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
