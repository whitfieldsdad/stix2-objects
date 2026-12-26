from unittest import TestCase

from pipeline.flows.generate_datasets_markdown_file.flow import get_version


class TestGetVersion(TestCase):
    def test_versions_are_ordered_by_number(self):
        versions = ["1", "20", "1.2", "10.0", "11.3", "9.0", "11.3-beta", "19.2", "15", "2.0"]
        datasets = [{"name": f"MITRE ATT&CK Mobile ({version})"} for version in versions]
        self.assertEqual(
            ["20", "19.2", "15", "11.3", "11.3-beta", "10.0", "9.0", "2.0", "1.2", "1"],
            [d["name"].split("(")[1].rstrip(")") for d in sorted(datasets, key=get_version, reverse=True)])

    def test_version_is_required(self):
        with self.assertRaises(ValueError):
            get_version({"name": "MITRE CAPEC"})
