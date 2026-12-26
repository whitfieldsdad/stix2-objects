import os
import tempfile
from unittest import TestCase

import polars as pl

from pipeline.flows.generate_charts.flow import count_nodes_and_edges, get_chart, group_datasets


class TestCountNodesAndEdges(TestCase):
    def test_only_nodes_are_counted(self):
        with tempfile.TemporaryDirectory() as directory:
            for name, files in {
                "b": {
                    "total-objects-by-type.csv": "object_type,total_objects\nrelationship,5\nmalware,2\ntool,1\nidentity,1\n",
                    "total-edges-by-edge-type.csv": "source_object_type,relationship_type,target_object_type,total_edges\n"
                                                    "malware,uses,tool,3\ntool,uses,tool,1\n",
                },
                "a": {"total-objects-by-type.csv": "object_type,total_objects\ntool,4\n"},
            }.items():
                os.mkdir(os.path.join(directory, name))
                for filename, content in files.items():
                    with open(os.path.join(directory, name, filename), "w") as f:
                        f.write(content)
            totals = count_nodes_and_edges({name: os.path.join(directory, name) for name in ("b", "a")})
        self.assertEqual([("b", 3, 4), ("a", 4, 0)], totals.rows())


class TestGroupDatasets(TestCase):
    def test_mappings_are_separate_from_the_datasets_extracted_from_them(self):
        groups = group_datasets({
            "MITRE ATT&CK Enterprise": "latest/mitre-attack-enterprise",
            "MITRE CAPEC": "latest/mitre-capec",
            "MITRE ATT&CK Enterprise to AWS": "latest/mitre-attack-enterprise-to-aws",
        })
        self.assertEqual([
            {"MITRE ATT&CK Enterprise": "latest/mitre-attack-enterprise", "MITRE CAPEC": "latest/mitre-capec"},
            {"MITRE ATT&CK Enterprise to AWS": "latest/mitre-attack-enterprise-to-aws"},
            {"AWS": "latest/aws"},
        ], list(groups.values()))


class TestGetChart(TestCase):
    def get_kinds(self, edges: int) -> list[str]:
        totals = pl.DataFrame({"dataset": ["a"], "Nodes": [2], "Edges": [edges]})
        return get_chart(totals).to_dict()["layer"][0]["encoding"]["color"]["scale"]["domain"]

    def test_datasets_stay_in_order(self):
        totals = pl.DataFrame({"dataset": ["10.0", "9.0"], "Nodes": [2, 1], "Edges": [1, 1]})
        chart = get_chart(totals).to_dict()
        self.assertEqual("Total nodes and edges by bundle", chart["title"]["text"])
        self.assertEqual([["10.0", "9.0"]] * 2, [layer["encoding"]["y"]["sort"] for layer in chart["layer"]])

    def test_edges_are_left_out_if_there_are_none(self):
        self.assertEqual(["Nodes", "Edges"], self.get_kinds(3))
        self.assertEqual(["Nodes"], self.get_kinds(0))
