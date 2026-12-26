from unittest import TestCase

from pipeline.versions import get_versions_chart_name, group_by_version, sort_datasets


def get_datasets(*names: str) -> list[dict]:
    return [{"name": name} for name in names]


class TestVersions(TestCase):
    def test_datasets_are_sorted_by_name_and_then_from_newest_to_oldest(self):
        expected = get_datasets("CAPEC", "ICS (20)", "ICS (19.2)", "ICS (15)", "ICS (11.3)", "ICS (11.3-beta)", "ICS (10.0)",
                                "ICS (9.0)", "ICS (1.2)", "ICS (1)", "Intel", "ISO", "Mobile (2.0)", "Mobile (1.0)")
        self.assertEqual(expected, sort_datasets(sorted(expected, key=lambda dataset: dataset["name"])))
        self.assertEqual(expected, sort_datasets(expected[::-1]))

    def test_group_by_version(self):
        self.assertEqual(
            {"Mobile": get_datasets("Mobile (10.0)", "Mobile (9.0)"), "ICS": get_datasets("ICS (8.0)")},
            group_by_version(get_datasets("Mobile (9.0)", "Mobile (10.0)", "ICS (8.0)")))

    def test_get_versions_chart_name(self):
        self.assertEqual("nodes-and-edges-by-version-of-mitre-attack-ics", get_versions_chart_name("MITRE ATT&CK ICS"))
