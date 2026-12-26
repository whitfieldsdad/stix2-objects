# Issues

## MITRE MBC: links from malware to malware methods point to the wrong method

198 of the 263 `uses` relationships from `malware` to `malware-method` objects point to the wrong method. They affect 37 malware families. The bundle that MITRE publishes has the same relationships, so the mistake isn't introduced by this repository.

- The method in each relationship's `description` is the right one, but its `target_ref` is a different method of the same behavior.
- Some malware has several relationships to the same wrong method, so our graphs have 205 distinct links instead of 263.
- Relationships from `malware` to `malware-behavior` objects aren't affected.

**Example:** WebCobra uses Cryptojacking (`B0018.002`), but the relationship points to Password Cracking (`B0018.001`).

The relationship, in [latest/mitre-mbc/stix2-bundle.json](latest/mitre-mbc/stix2-bundle.json) (some properties are left out of these examples):

```json
{
    "type": "relationship",
    "id": "relationship--411e3207-71c3-4826-9ed0-53bf589e871a",
    "relationship_type": "uses",
    "description": "Impact::Resource Hijacking::Cryptojacking (B0018.002) -- The malware drops software that mines for cryptocurrency, [...]",
    "source_ref": "malware--f2e49fb4-f22a-4ca3-b9a8-fc000b2b3d5e",
    "target_ref": "malware-method--1f4b76c6-d15d-4b3d-8054-9ee8883a61a8"
}
```

The method that it points to:

```json
{
    "type": "malware-method",
    "id": "malware-method--1f4b76c6-d15d-4b3d-8054-9ee8883a61a8",
    "name": "Password Cracking",
    "obj_defn": {
        "external_id": "B0018.001",
        "source_name": "mitre-mbc"
    }
}
```

The method that it should point to:

```json
{
    "type": "malware-method",
    "id": "malware-method--5aff4e21-7348-413c-89df-1cf1a4d3c611",
    "name": "Cryptojacking",
    "obj_defn": {
        "external_id": "B0018.002",
        "source_name": "mitre-mbc"
    }
}
```

More examples:

| Malware     | Method in the description          | Method that it points to             | Relationship                                         |
|-------------|------------------------------------|--------------------------------------|------------------------------------------------------|
| Hupigon     | Delete Registry Key (`C0036.002`)  | Set Registry Value (`C0036.001`)     | `relationship--e2ddbad2-bcc5-443b-b512-7bbf1a40c099` |
| Matanbuchus | RC4 (`C0027.009`)                  | Twofish (`C0027.005`)                | `relationship--332fa1dd-db83-4235-a78f-79a613c6b41e` |
| Stuxnet     | Host Fingerprint Check (`B0025.004`) | Token Check (`B0025.006`)          | `relationship--6d2a00dd-0fb3-4bd5-a22f-4df4bc8ed21f` |

**Affected files**

- [latest/mitre-mbc/edge-triples.csv](latest/mitre-mbc/edge-triples.csv)
- [latest/mitre-mbc/total-edges-by-edge-type.csv](latest/mitre-mbc/total-edges-by-edge-type.csv)
- [latest/mitre-mbc/relationships-between-objects-by-type.svg](latest/mitre-mbc/relationships-between-objects-by-type.svg)
- The same files in [latest/mitre-mbc/relationship](latest/mitre-mbc/relationship)

**Possible fix:** use the code in each description to find the right method. Every one of the 263 descriptions has a code that matches exactly one method. The mistake could also be reported to the [MBC project](https://github.com/MBCProject/mbc-stix2.1).

## MITRE CAPEC and MBC: MITRE ATT&CK objects don't have names or external IDs

`nodes-basic.json` lists every object in a dataset's graph, including the MITRE ATT&CK objects that it refers to. For MITRE CAPEC and MBC, only the ID and type of the ATT&CK objects are filled in: everything else is `null`. The links to them are correct.

| Dataset                                 | ATT&CK objects without names | Types                                 |
|-----------------------------------------|-----------------------------:|---------------------------------------|
| MITRE CAPEC                             |                          187 | 187 `attack-pattern`                  |
| MITRE MBC                               |                          135 | 115 `attack-pattern`, 20 `malware`    |
| MITRE ATT&CK Enterprise to NIST 800-53  |                            1 | 1 `attack-pattern`, from ATT&CK Mobile |

**Example:** Collect Data from Screen Capture (`CAPEC-648`) is related to Screen Capture (`T1113`).

The technique in [latest/mitre-capec/nodes-basic.json](latest/mitre-capec/nodes-basic.json):

```json
{
    "id": "attack-pattern--0259baeb-9f63-4c69-bf10-eb038c390688",
    "type": "attack-pattern",
    "external_id": null,
    "name": null,
    "description": null,
    "created": null,
    "modified": null
}
```

The same technique in [latest/mitre-attack-enterprise/nodes-basic.json](latest/mitre-attack-enterprise/nodes-basic.json):

```json
{
    "id": "attack-pattern--0259baeb-9f63-4c69-bf10-eb038c390688",
    "type": "attack-pattern",
    "external_id": "T1113",
    "name": "Screen Capture",
    "description": "Adversaries may attempt to take screen captures of the desktop to gather information over the course of an operation. [...]",
    "created": "2017-05-31T21:31:25.060Z",
    "modified": "2026-05-12T15:12:00.619Z"
}
```

**Affected files**

- [latest/mitre-capec/nodes-basic.json](latest/mitre-capec/nodes-basic.json)
- [latest/mitre-mbc/nodes-basic.json](latest/mitre-mbc/nodes-basic.json)
- [latest/mitre-attack-enterprise-to-nist-800-53/nodes-basic.json](latest/mitre-attack-enterprise-to-nist-800-53/nodes-basic.json)
- `nodes-basic.json` in the folders for each type of object in these datasets (e.g. [latest/mitre-mbc/relationship](latest/mitre-mbc/relationship))

**Possible fix:** `get_nodes` in [pipeline/flows/generate_directed_graphs/flow.py](pipeline/flows/generate_directed_graphs/flow.py) only looks up MITRE ATT&CK Enterprise objects, and only for mappings. It should look up objects from MITRE ATT&CK Enterprise, Mobile, and ICS, and do the same for MITRE CAPEC and MBC. All 323 objects are in the latest version of one of them.
