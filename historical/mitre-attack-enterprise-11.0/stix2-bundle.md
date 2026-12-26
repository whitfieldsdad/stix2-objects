# MITRE ATT&CK Enterprise (11.0)


## Overview

|                  |        |
|------------------|-------:|
| Total objects    | 16,736 |
| Total edges      | 15,673 |
| Types of objects |     13 |
| Types of edges   |     13 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-11.0.json>

## Objects by type

| Type                     | Objects | JSON schema                                                                                                                             |
|--------------------------|--------:|-----------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`           |  15,236 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                     |
| `attack-pattern`         |     576 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                 |
| `malware`                |     506 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                               |
| `intrusion-set`          |     132 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                   |
| `x-mitre-data-component` |     109 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg) |
| `tool`                   |      78 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                                     |
| `course-of-action`       |      43 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)             |
| `x-mitre-data-source`    |      38 | [JSON](x-mitre-data-source/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-source/stix2-bundle.json.json-schema.dot.svg)       |
| `x-mitre-tactic`         |      14 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)                 |
| `identity`               |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                             |
| `marking-definition`     |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-collection`     |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-matrix`         |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)                 |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source                   | Relationship    | Target           | Edges |
|--------------------------|-----------------|------------------|------:|
| `malware`                | uses            | `attack-pattern` | 6,892 |
| `intrusion-set`          | uses            | `attack-pattern` | 2,954 |
| `x-mitre-data-component` | detects         | `attack-pattern` | 1,732 |
| `course-of-action`       | mitigates       | `attack-pattern` | 1,396 |
| `attack-pattern`         | related-to      | `x-mitre-tactic` |   745 |
| `tool`                   | uses            | `attack-pattern` |   623 |
| `intrusion-set`          | uses            | `malware`        |   468 |
| `attack-pattern`         | subtechnique-of | `attack-pattern` |   386 |
| `intrusion-set`          | uses            | `tool`           |   326 |
| `attack-pattern`         | revoked-by      | `attack-pattern` |   131 |
| `x-mitre-matrix`         | related-to      | `x-mitre-tactic` |    14 |
| `intrusion-set`          | revoked-by      | `intrusion-set`  |     5 |
| `malware`                | revoked-by      | `malware`        |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source                   | Edges |
|--------------------------|------:|
| `malware`                | 6,893 |
| `intrusion-set`          | 3,753 |
| `x-mitre-data-component` | 1,732 |
| `course-of-action`       | 1,396 |
| `attack-pattern`         | 1,262 |
| `tool`                   |   623 |
| `x-mitre-matrix`         |    14 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           |  Edges |
|------------------|-------:|
| `attack-pattern` | 14,114 |
| `x-mitre-tactic` |    759 |
| `malware`        |    469 |
| `tool`           |    326 |
| `intrusion-set`  |      5 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
