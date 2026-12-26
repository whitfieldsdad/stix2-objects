# MITRE MBC


## Overview

|                  |       |
|------------------|------:|
| Total objects    | 1,905 |
| Total edges      | 1,682 |
| Types of objects |     9 |
| Types of edges   |     8 |

- STIX 2 bundle: [stix2-bundle.json](stix2-bundle.json)
- Source:
  <https://raw.githubusercontent.com/MBCProject/mbc-stix2.1/refs/heads/main/mbc/mbc.json>

## Objects by type

| Type                   | Objects | JSON schema                                                                                                                         |
|------------------------|--------:|-------------------------------------------------------------------------------------------------------------------------------------|
| `relationship`         |   1,015 | [JSON](relationship/stix2-bundle.json.json-schema.json) · [SVG](relationship/stix2-bundle.json.json-schema.dot.svg)                 |
| `malware-method`       |     482 | [JSON](malware-method/stix2-bundle.json.json-schema.json) · [SVG](malware-method/stix2-bundle.json.json-schema.dot.svg)             |
| `indicator`            |     183 | [JSON](indicator/stix2-bundle.json.json-schema.json) · [SVG](indicator/stix2-bundle.json.json-schema.dot.svg)                       |
| `malware-behavior`     |     150 | [JSON](malware-behavior/stix2-bundle.json.json-schema.json) · [SVG](malware-behavior/stix2-bundle.json.json-schema.dot.svg)         |
| `malware`              |      50 | [JSON](malware/stix2-bundle.json.json-schema.json) · [SVG](malware/stix2-bundle.json.json-schema.dot.svg)                           |
| `malware-objective`    |      21 | [JSON](malware-objective/stix2-bundle.json.json-schema.json) · [SVG](malware-objective/stix2-bundle.json.json-schema.dot.svg)       |
| `extension-definition` |       2 | [JSON](extension-definition/stix2-bundle.json.json-schema.json) · [SVG](extension-definition/stix2-bundle.json.json-schema.dot.svg) |
| `identity`             |       1 | [JSON](identity/stix2-bundle.json.json-schema.json) · [SVG](identity/stix2-bundle.json.json-schema.dot.svg)                         |
| `marking-definition`   |       1 | [JSON](marking-definition/stix2-bundle.json.json-schema.json) · [SVG](marking-definition/stix2-bundle.json.json-schema.dot.svg)     |

Data: [total-objects-by-type.csv](total-objects-by-type.csv)

## Edges by type

| Source             | Relationship | Target              | Edges |
|--------------------|--------------|---------------------|------:|
| `malware-method`   | related-to   | `malware-behavior`  |   482 |
| `malware`          | uses         | `malware-behavior`  |   396 |
| `malware`          | uses         | `malware-method`    |   205 |
| `indicator`        | indicates    | `malware`           |   183 |
| `malware-behavior` | related-to   | `malware-objective` |   182 |
| `malware`          | uses         | `attack-pattern`    |   149 |
| `malware-behavior` | related-to   | `attack-pattern`    |    65 |
| `malware`          | related-to   | `malware`           |    20 |

Data: [total-edges-by-edge-type.csv](total-edges-by-edge-type.csv)

## Edges by source type

| Source             | Edges |
|--------------------|------:|
| `malware`          |   770 |
| `malware-method`   |   482 |
| `malware-behavior` |   247 |
| `indicator`        |   183 |

Data:
[total-edges-by-source-object-type.csv](total-edges-by-source-object-type.csv)

## Edges by target type

| Target              | Edges |
|---------------------|------:|
| `malware-behavior`  |   878 |
| `attack-pattern`    |   214 |
| `malware-method`    |   205 |
| `malware`           |   203 |
| `malware-objective` |   182 |

Data:
[total-edges-by-target-object-type.csv](total-edges-by-target-object-type.csv)

## Graph

Only objects in the dataset are counted. Types without a number are
referred to, but aren’t in the dataset. Relationships, identities,
marking definitions, and `revoked-by` edges are left out.

![How each type of object is
related](relationships-between-objects-by-type.svg)
