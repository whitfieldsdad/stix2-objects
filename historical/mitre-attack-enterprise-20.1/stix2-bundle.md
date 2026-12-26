# MITRE ATT&CK Enterprise (20.1)


## Overview

|                  |        |
|------------------|-------:|
| Total objects    | 26,253 |
| Total edges      | 28,665 |
| Types of objects |     15 |
| Types of edges   |     20 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-20.1.json>

## Objects by type

| Type                         | Objects | JSON schema                                                                                                                                     |
|------------------------------|--------:|-------------------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`               |  21,822 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                             |
| `x-mitre-analytic`           |   1,773 | [JSON](x-mitre-analytic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-analytic/stix2-bundle.json.json-schema.dot.svg)                     |
| `malware`                    |     747 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                                       |
| `attack-pattern`             |     706 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                         |
| `x-mitre-detection-strategy` |     706 | [JSON](x-mitre-detection-strategy/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-detection-strategy/stix2-bundle.json.json-schema.dot.svg) |
| `intrusion-set`              |     178 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                           |
| `x-mitre-data-component`     |     106 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg)         |
| `tool`                       |      95 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                                             |
| `campaign`                   |      57 | [JSON](campaign/stix2-bundle.json.json-schema.json) · [SVG](campaign/stix2-bundle.json.json-schema.dot.svg)                                     |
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
| `malware`                    | uses            | `attack-pattern`             | 10,739 |
| `intrusion-set`              | uses            | `attack-pattern`             |  4,815 |
| `x-mitre-analytic`           | related-to      | `x-mitre-data-component`     |  4,190 |
| `x-mitre-analytic`           | related-to      | `x-mitre-detection-strategy` |  1,758 |
| `course-of-action`           | mitigates       | `attack-pattern`             |  1,477 |
| `campaign`                   | uses            | `attack-pattern`             |  1,213 |
| `attack-pattern`             | related-to      | `x-mitre-tactic`             |    881 |
| `tool`                       | uses            | `attack-pattern`             |    869 |
| `x-mitre-detection-strategy` | detects         | `attack-pattern`             |    706 |
| `intrusion-set`              | uses            | `malware`                    |    691 |
| `attack-pattern`             | subtechnique-of | `attack-pattern`             |    480 |
| `intrusion-set`              | uses            | `tool`                       |    475 |
| `attack-pattern`             | revoked-by      | `attack-pattern`             |    149 |
| `campaign`                   | uses            | `malware`                    |     92 |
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
| `malware`                    | 10,741 |
| `intrusion-set`              |  5,987 |
| `x-mitre-analytic`           |  5,948 |
| `attack-pattern`             |  1,510 |
| `course-of-action`           |  1,477 |
| `campaign`                   |  1,412 |
| `tool`                       |    869 |
| `x-mitre-detection-strategy` |    706 |
| `x-mitre-matrix`             |     15 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target                       |  Edges |
|------------------------------|-------:|
| `attack-pattern`             | 20,448 |
| `x-mitre-data-component`     |  4,190 |
| `x-mitre-detection-strategy` |  1,758 |
| `x-mitre-tactic`             |    896 |
| `malware`                    |    784 |
| `tool`                       |    557 |
| `intrusion-set`              |     32 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
