import json
import os
import tempfile
from unittest import TestCase
from unittest.mock import patch

import main
from pipeline import revocations


class TestRevocations(TestCase):
    def test_refers_to_mitre_attack(self):
        self.assertTrue(revocations.refers_to_mitre_attack("/latest/mitre-capec"))
        self.assertTrue(revocations.refers_to_mitre_attack("/latest/mitre-mbc/malware"))
        self.assertFalse(revocations.refers_to_mitre_attack("/latest/mitre-attack-enterprise/malware"))

    def test_revoked_techniques_come_from_the_newest_version_that_has_them(self):
        def technique(name):
            return {"type": "attack-pattern", "id": "attack-pattern--1", "name": name}

        revoked_by = {
            "type": "relationship", "id": "relationship--1", "relationship_type": "revoked-by",
            "source_ref": "attack-pattern--1", "target_ref": "attack-pattern--2",
        }
        with tempfile.TemporaryDirectory() as directory:
            for path, objects in {
                "latest/example": [revoked_by],
                "historical/example-10.0": [],
                "historical/example-9.1": [technique("new")],
                "historical/example-9.0": [technique("old")],
                "historical/example-11.0-beta": [technique("beta")],
            }.items():
                os.makedirs(os.path.join(directory, path))
                with open(os.path.join(directory, path, "stix2-bundle.json"), "w") as f:
                    json.dump({"objects": objects}, f)

            with patch.object(revocations, "PROJECT_ROOT_DIR", directory), \
                    patch.object(revocations, "MITRE_ATTACK_SHORT_NAMES", ["example"]):
                techniques = revocations.read_revoked_techniques.__wrapped__()
        self.assertEqual([{**technique("new"), "revoked": True}], techniques)


class TestReadStixObjects(TestCase):
    def test_objects_with_a_deprecated_status_are_left_out(self):
        objects = [{"id": status, "x_capec_status": status} for status in ("Draft", "Deprecated", "Obsolete")]
        with tempfile.NamedTemporaryFile("w", suffix=".json") as f:
            json.dump({"objects": objects}, f)
            f.flush()
            self.assertEqual(["Draft"], [o["id"] for o in main.read_stix_objects(f.name)])
            self.assertEqual(3, len(list(main.read_stix_objects(f.name, include_deprecated=True))))
