# MITRE ATT&CK ICS (17.0)


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 1,663 |
| Total edges      | 1,473 |
| Types of objects |    14 |
| Types of edges   |    12 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre-attack/attack-stix-data/refs/heads/master/ics-attack/ics-attack-17.0.json>

## Objects by type

| Type                     | Objects | JSON schema                                                                                                                             |
|--------------------------|--------:|-----------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`           |   1,367 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                     |
| `course-of-action`       |      85 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)             |
| `attack-pattern`         |      83 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)                 |
| `x-mitre-data-component` |      36 | [JSON](x-mitre-data-component/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-component/stix2-bundle.json.json-schema.dot.svg) |
| `malware`                |      23 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                               |
| `x-mitre-data-source`    |      17 | [JSON](x-mitre-data-source/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-data-source/stix2-bundle.json.json-schema.dot.svg)       |
| `intrusion-set`          |      15 | [JSON](intrusion-set/stix2-bundle.json.json-schema.json) · [SVG](intrusion-set/stix2-bundle.json.json-schema.dot.svg)                   |
| `x-mitre-asset`          |      14 | [JSON](x-mitre-asset/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-asset/stix2-bundle.json.json-schema.dot.svg)                   |
| `x-mitre-tactic`         |      12 | [JSON](x-mitre-tactic/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-tactic/stix2-bundle.json.json-schema.dot.svg)                 |
| `campaign`               |       7 | [JSON](campaign/stix2-bundle.json.json-schema.json) · [SVG](campaign/stix2-bundle.json.json-schema.dot.svg)                             |
| `identity`               |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                             |
| `marking-definition`     |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-collection`     |       1 | [JSON](x-mitre-collection/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-collection/stix2-bundle.json.json-schema.dot.svg)         |
| `x-mitre-matrix`         |       1 | [JSON](x-mitre-matrix/stix2-bundle.json.json-schema.json) · [SVG](x-mitre-matrix/stix2-bundle.json.json-schema.dot.svg)                 |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source                   | Relationship  | Target           | Edges |
|--------------------------|---------------|------------------|------:|
| `attack-pattern`         | targets       | `x-mitre-asset`  |   524 |
| `course-of-action`       | mitigates     | `attack-pattern` |   331 |
| `x-mitre-data-component` | detects       | `attack-pattern` |   238 |
| `malware`                | uses          | `attack-pattern` |   163 |
| `attack-pattern`         | related-to    | `x-mitre-tactic` |    94 |
| `campaign`               | uses          | `attack-pattern` |    63 |
| `intrusion-set`          | uses          | `attack-pattern` |    20 |
| `intrusion-set`          | uses          | `malware`        |    16 |
| `x-mitre-matrix`         | related-to    | `x-mitre-tactic` |    12 |
| `campaign`               | attributed-to | `intrusion-set`  |     5 |
| `campaign`               | uses          | `malware`        |     5 |
| `intrusion-set`          | revoked-by    | `intrusion-set`  |     2 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source                   | Edges |
|--------------------------|------:|
| `attack-pattern`         |   618 |
| `course-of-action`       |   331 |
| `x-mitre-data-component` |   238 |
| `malware`                |   163 |
| `campaign`               |    73 |
| `intrusion-set`          |    38 |
| `x-mitre-matrix`         |    12 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` |   815 |
| `x-mitre-asset`  |   524 |
| `x-mitre-tactic` |   106 |
| `malware`        |    21 |
| `intrusion-set`  |     7 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
