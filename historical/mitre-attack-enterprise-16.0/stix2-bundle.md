# MITRE ATT&CK Enterprise (16.0)


## Overview

|                  |        |
|------------------|-------:|
| Total objects    | 20,930 |
| Total edges      | 20,029 |
| Types of objects |     14 |
| Types of edges   |     18 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-16.0.json>

## Objects by type

| Type                     | Objects | JSON schema                                                                                                                             |
|--------------------------|--------:|-----------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`           |  19,164 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                     |
| `attack-pattern`         |     656 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                 |
| `malware`                |     623 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                               |
| `intrusion-set`          |     160 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                   |
| `x-mitre-data-component` |     106 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg) |
| `tool`                   |      88 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                                     |
| `course-of-action`       |      44 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)             |
| `x-mitre-data-source`    |      37 | [JSON](x-mitre-data-source/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-source/stix2-bundle.json.json-schema.dot.svg)       |
| `campaign`               |      34 | [JSON](campaign/stix2-bundle.json.json-schema.json) · [SVG](campaign/stix2-bundle.json.json-schema.dot.svg)                             |
| `x-mitre-tactic`         |      14 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)                 |
| `identity`               |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                             |
| `marking-definition`     |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-collection`     |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-matrix`         |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)                 |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source                   | Relationship    | Target           | Edges |
|--------------------------|-----------------|------------------|------:|
| `malware`                | uses            | `attack-pattern` | 8,720 |
| `intrusion-set`          | uses            | `attack-pattern` | 3,769 |
| `x-mitre-data-component` | detects         | `attack-pattern` | 2,049 |
| `course-of-action`       | mitigates       | `attack-pattern` | 1,372 |
| `attack-pattern`         | related-to      | `x-mitre-tactic` |   851 |
| `tool`                   | uses            | `attack-pattern` |   784 |
| `campaign`               | uses            | `attack-pattern` |   735 |
| `intrusion-set`          | uses            | `malware`        |   579 |
| `attack-pattern`         | subtechnique-of | `attack-pattern` |   454 |
| `intrusion-set`          | uses            | `tool`           |   421 |
| `attack-pattern`         | revoked-by      | `attack-pattern` |   131 |
| `campaign`               | uses            | `malware`        |    72 |
| `campaign`               | uses            | `tool`           |    54 |
| `campaign`               | attributed-to   | `intrusion-set`  |    16 |
| `x-mitre-matrix`         | related-to      | `x-mitre-tactic` |    14 |
| `intrusion-set`          | revoked-by      | `intrusion-set`  |     6 |
| `malware`                | revoked-by      | `malware`        |     1 |
| `malware`                | revoked-by      | `tool`           |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source                   | Edges |
|--------------------------|------:|
| `malware`                | 8,722 |
| `intrusion-set`          | 4,775 |
| `x-mitre-data-component` | 2,049 |
| `attack-pattern`         | 1,436 |
| `course-of-action`       | 1,372 |
| `campaign`               |   877 |
| `tool`                   |   784 |
| `x-mitre-matrix`         |    14 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           |  Edges |
|------------------|-------:|
| `attack-pattern` | 18,014 |
| `x-mitre-tactic` |    865 |
| `malware`        |    652 |
| `tool`           |    476 |
| `intrusion-set`  |     22 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
