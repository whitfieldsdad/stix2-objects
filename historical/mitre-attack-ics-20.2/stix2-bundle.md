# MITRE ATT&CK ICS (20.2)


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 2,508 |
| Total edges      | 2,687 |
| Types of objects |    15 |
| Types of edges   |    16 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/ics-attack/ics-attack-20.2.json>

## Objects by type

| Type                         | Objects | JSON schema                                                                                                                                     |
|------------------------------|--------:|-------------------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`               |   1,823 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                             |
| `x-mitre-analytic`           |     300 | [JSON](x-mitre-analytic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-analytic/stix2-bundle.json.json-schema.dot.svg)                     |
| `attack-pattern`             |     104 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                         |
| `x-mitre-detection-strategy` |     104 | [JSON](x-mitre-detection-strategy/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-detection-strategy/stix2-bundle.json.json-schema.dot.svg) |
| `course-of-action`           |      53 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)                     |
| `x-mitre-data-component`     |      40 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg)         |
| `malware`                    |      25 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                                       |
| `x-mitre-asset`              |      18 | [JSON](x-mitre-asset/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-asset/stix2-bundle.json.json-schema.dot.svg)                           |
| `intrusion-set`              |      14 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                           |
| `x-mitre-tactic`             |      12 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)                         |
| `campaign`                   |      11 | [JSON](campaign/stix2-bundle.json.json-schema.json) · [SVG](campaign/stix2-bundle.json.json-schema.dot.svg)                                     |
| `identity`                   |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                                     |
| `marking-definition`         |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)                 |
| `x-mitre-collection`         |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg)                 |
| `x-mitre-matrix`             |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)                         |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source                       | Relationship    | Target                       | Edges |
|------------------------------|-----------------|------------------------------|------:|
| `attack-pattern`             | targets         | `x-mitre-asset`              |   933 |
| `x-mitre-analytic`           | related-to      | `x-mitre-data-component`     |   429 |
| `course-of-action`           | mitigates       | `attack-pattern`             |   424 |
| `x-mitre-analytic`           | related-to      | `x-mitre-detection-strategy` |   300 |
| `malware`                    | uses            | `attack-pattern`             |   174 |
| `attack-pattern`             | related-to      | `x-mitre-tactic`             |   123 |
| `x-mitre-detection-strategy` | detects         | `attack-pattern`             |   104 |
| `campaign`                   | uses            | `attack-pattern`             |   102 |
| `attack-pattern`             | subtechnique-of | `attack-pattern`             |    26 |
| `intrusion-set`              | uses            | `attack-pattern`             |    22 |
| `intrusion-set`              | uses            | `malware`                    |    16 |
| `x-mitre-matrix`             | related-to      | `x-mitre-tactic`             |    12 |
| `attack-pattern`             | revoked-by      | `attack-pattern`             |     9 |
| `campaign`                   | uses            | `malware`                    |     6 |
| `campaign`                   | attributed-to   | `intrusion-set`              |     5 |
| `intrusion-set`              | revoked-by      | `intrusion-set`              |     2 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source                       | Edges |
|------------------------------|------:|
| `attack-pattern`             | 1,091 |
| `x-mitre-analytic`           |   729 |
| `course-of-action`           |   424 |
| `malware`                    |   174 |
| `campaign`                   |   113 |
| `x-mitre-detection-strategy` |   104 |
| `intrusion-set`              |    40 |
| `x-mitre-matrix`             |    12 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target                       | Edges |
|------------------------------|------:|
| `x-mitre-asset`              |   933 |
| `attack-pattern`             |   861 |
| `x-mitre-data-component`     |   429 |
| `x-mitre-detection-strategy` |   300 |
| `x-mitre-tactic`             |   135 |
| `malware`                    |    22 |
| `intrusion-set`              |     7 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
