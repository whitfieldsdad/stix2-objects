# MITRE CAPEC


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 2,609 |
| Total edges      | 2,156 |
| Types of objects |     5 |
| Types of edges   |     5 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/mitre/cti/refs/heads/master/capec/2.1/stix-capec.json>

## Objects by type

| Type                 | Objects | JSON schema                                                                                                                     |
|----------------------|--------:|---------------------------------------------------------------------------------------------------------------------------------|
| `relationship`       |   1,172 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)             |
| `course-of-action`   |     877 | [JSON](course-of-action/stix2-bundle.json.json-schema.json) · [SVG](course-of-action/stix2-bundle.json.json-schema.dot.svg)     |
| `attack-pattern`     |     558 | [JSON](attack-pattern/stix2-bundle.json.json-schema.json) · [SVG](attack-pattern/stix2-bundle.json.json-schema.dot.svg)         |
| `identity`           |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                     |
| `marking-definition` |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg) |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source             | Relationship | Target           | Edges |
|--------------------|--------------|------------------|------:|
| `course-of-action` | mitigates    | `attack-pattern` | 1,172 |
| `attack-pattern`   | child-of     | `attack-pattern` |   532 |
| `attack-pattern`   | related-to   | `attack-pattern` |   271 |
| `attack-pattern`   | can-precede  | `attack-pattern` |   162 |
| `attack-pattern`   | peer-of      | `attack-pattern` |    19 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source             | Edges |
|--------------------|------:|
| `course-of-action` | 1,172 |
| `attack-pattern`   |   984 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target           | Edges |
|------------------|------:|
| `attack-pattern` | 2,156 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities, and
marking definitions are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
