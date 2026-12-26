# MITRE ATT&CK Enterprise (14.1)


## Overview

|                  |        |
|------------------|-------:|
| Total objects    | 18,846 |
| Total edges      | 18,029 |
| Types of objects |     14 |
| Types of edges   |     18 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/enterprise-attack/enterprise-attack-14.1.json>

## Objects by type

| Type                     | Objects | JSON schema                                                                                                                             |
|--------------------------|--------:|-----------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`           |  17,203 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                     |
| `attack-pattern`         |     625 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                 |
| `malware`                |     564 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                               |
| `intrusion-set`          |     142 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                   |
| `x-mitre-data-component` |     106 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg) |
| `tool`                   |      85 | [JSON](tool/stix2-bundle.json.json-schema.json) · [SVG](tool/stix2-bundle.json.json-schema.dot.svg)                                     |
| `course-of-action`       |      43 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)             |
| `x-mitre-data-source`    |      37 | [JSON](x-mitre-data-source/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-source/stix2-bundle.json.json-schema.dot.svg)       |
| `campaign`               |      23 | [JSON](campaign/stix2-bundle.json.json-schema.json) · [SVG](campaign/stix2-bundle.json.json-schema.dot.svg)                             |
| `x-mitre-tactic`         |      14 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)                 |
| `identity`               |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                             |
| `marking-definition`     |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-collection`     |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-matrix`         |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)                 |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source                   | Relationship    | Target           | Edges |
|--------------------------|-----------------|------------------|------:|
| `malware`                | uses            | `attack-pattern` | 7,923 |
| `intrusion-set`          | uses            | `attack-pattern` | 3,232 |
| `x-mitre-data-component` | detects         | `attack-pattern` | 1,946 |
| `course-of-action`       | mitigates       | `attack-pattern` | 1,238 |
| `attack-pattern`         | related-to      | `x-mitre-tactic` |   812 |
| `tool`                   | uses            | `attack-pattern` |   749 |
| `campaign`               | uses            | `attack-pattern` |   577 |
| `intrusion-set`          | uses            | `malware`        |   509 |
| `attack-pattern`         | subtechnique-of | `attack-pattern` |   425 |
| `intrusion-set`          | uses            | `tool`           |   362 |
| `attack-pattern`         | revoked-by      | `attack-pattern` |   131 |
| `campaign`               | uses            | `malware`        |    50 |
| `campaign`               | uses            | `tool`           |    45 |
| `x-mitre-matrix`         | related-to      | `x-mitre-tactic` |    14 |
| `campaign`               | attributed-to   | `intrusion-set`  |     8 |
| `intrusion-set`          | revoked-by      | `intrusion-set`  |     6 |
| `malware`                | revoked-by      | `malware`        |     1 |
| `malware`                | revoked-by      | `tool`           |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source                   | Edges |
|--------------------------|------:|
| `malware`                | 7,925 |
| `intrusion-set`          | 4,109 |
| `x-mitre-data-component` | 1,946 |
| `attack-pattern`         | 1,368 |
| `course-of-action`       | 1,238 |
| `tool`                   |   749 |
| `campaign`               |   680 |
| `x-mitre-matrix`         |    14 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           |  Edges |
|------------------|-------:|
| `attack-pattern` | 16,221 |
| `x-mitre-tactic` |    826 |
| `malware`        |    560 |
| `tool`           |    408 |
| `intrusion-set`  |     14 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
