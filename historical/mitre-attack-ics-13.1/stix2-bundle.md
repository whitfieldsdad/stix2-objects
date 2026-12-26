# MITRE ATT&CK ICS (13.1)


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 1,054 |
| Total edges      |   885 |
| Types of objects |    13 |
| Types of edges   |    11 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/ics-attack/ics-attack-13.1.json>

## Objects by type

| Type                     | Objects | JSON schema                                                                                                                             |
|--------------------------|--------:|-----------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`           |     781 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                     |
| `course-of-action`       |      85 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)             |
| `attack-pattern`         |      81 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                 |
| `x-mitre-data-component` |      36 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg) |
| `malware`                |      21 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                               |
| `x-mitre-data-source`    |      17 | [JSON](x-mitre-data-source/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-source/stix2-bundle.json.json-schema.dot.svg)       |
| `intrusion-set`          |      14 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                   |
| `x-mitre-tactic`         |      12 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)                 |
| `campaign`               |       3 | [JSON](campaign/stix2-bundle.json.json-schema.json) · [SVG](campaign/stix2-bundle.json.json-schema.dot.svg)                             |
| `identity`               |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                             |
| `marking-definition`     |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-collection`     |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-matrix`         |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)                 |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source                   | Relationship  | Target           | Edges |
|--------------------------|---------------|------------------|------:|
| `course-of-action`       | mitigates     | `attack-pattern` |   324 |
| `x-mitre-data-component` | detects       | `attack-pattern` |   233 |
| `malware`                | uses          | `attack-pattern` |   152 |
| `attack-pattern`         | related-to    | `x-mitre-tactic` |    92 |
| `intrusion-set`          | uses          | `attack-pattern` |    31 |
| `campaign`               | uses          | `attack-pattern` |    22 |
| `intrusion-set`          | uses          | `malware`        |    15 |
| `x-mitre-matrix`         | related-to    | `x-mitre-tactic` |    12 |
| `intrusion-set`          | revoked-by    | `intrusion-set`  |     2 |
| `campaign`               | attributed-to | `intrusion-set`  |     1 |
| `campaign`               | uses          | `malware`        |     1 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source                   | Edges |
|--------------------------|------:|
| `course-of-action`       |   324 |
| `x-mitre-data-component` |   233 |
| `malware`                |   152 |
| `attack-pattern`         |    92 |
| `intrusion-set`          |    48 |
| `campaign`               |    24 |
| `x-mitre-matrix`         |    12 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` |   762 |
| `x-mitre-tactic` |   104 |
| `malware`        |    16 |
| `intrusion-set`  |     3 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
