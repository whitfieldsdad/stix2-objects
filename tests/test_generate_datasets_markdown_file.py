from unittest import TestCase

from pipeline.flows.generate_datasets_markdown_file.flow import get_table_of_contents


class TestGetTableOfContents(TestCase):
    def test_headings_are_linked(self):
        lines = ["## Latest version", "", "text", "### Mappings to MITRE ATT&CK Enterprise"]
        self.assertEqual([
            "- [Latest version](#latest-version)",
            "  - [Mappings to MITRE ATT&CK Enterprise](#mappings-to-mitre-attck-enterprise)",
        ], get_table_of_contents(lines))
