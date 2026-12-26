import os
import tempfile
from unittest import TestCase

import networkx as nx

from pipeline.flows.generate_object_graphs.flow import (
    get_ids_by_external_id,
    get_label,
    get_related_objects_graph,
    write_related_objects_graph,
)


def new_object(object_type: str, external_id: str, name: str, n: int = 1) -> dict:
    return {
        "id": f"{object_type}--{n}",
        "type": object_type,
        "name": name,
        "x_mitre_domains": ["enterprise-attack"],
        "created_by_ref": "identity--c78cb6e5-0c4b-4611-8297-d1b8b55e40b5",
        "external_references": [{"source_name": "mitre-attack", "external_id": external_id}],
    }


GROUP = new_object("intrusion-set", "G0102", "Wizard Spider")
MALWARE = new_object("malware", "S0446", "Ryuk")
TECHNIQUE = new_object("attack-pattern", "T1486", "Data Encrypted for Impact")


class TestObjectGraphs(TestCase):
    def setUp(self):
        self.objects = {o["id"]: o for o in (GROUP, MALWARE, TECHNIQUE)}
        self.graph = nx.MultiDiGraph()
        self.graph.add_edge("intrusion-set--1", "malware--1", key="uses")
        self.graph.add_edge("malware--1", "attack-pattern--1", key="uses")

    def test_only_one_hop_in_both_directions(self):
        group = get_related_objects_graph(self.graph, ["intrusion-set--1"], self.objects)
        self.assertEqual({"intrusion-set--1", "malware--1"}, set(group))

        malware = get_related_objects_graph(self.graph, ["malware--1"], self.objects)
        self.assertEqual({"intrusion-set--1", "malware--1", "attack-pattern--1"}, set(malware))
        self.assertEqual("S0446: Ryuk", malware.nodes["malware--1"]["label"])

    def test_edges_between_related_objects_are_left_out(self):
        self.graph.add_edge("intrusion-set--1", "attack-pattern--1", key="uses")
        group = get_related_objects_graph(self.graph, ["intrusion-set--1"], self.objects)
        self.assertEqual(3, len(group))
        self.assertFalse(group.has_edge("malware--1", "attack-pattern--1"))

    def test_second_hop_only_follows_edges_forwards(self):
        self.graph.add_edge("intrusion-set--2", "malware--1", key="uses")
        group = get_related_objects_graph(self.graph, ["intrusion-set--1"], self.objects, hops=2)
        self.assertEqual({"intrusion-set--1", "malware--1", "attack-pattern--1"}, set(group))

    def test_objects_without_relationships(self):
        self.graph.add_node("tool--1")
        for stix_id in ("tool--1", "tool--2"):
            self.assertEqual(0, len(get_related_objects_graph(self.graph, [stix_id], {})))

    def test_external_ids(self):
        duplicate = new_object("malware", "S0446", "Ryuk", n=2)
        no_id = {"id": "malware--3", "type": "malware", "name": "?"}
        self.assertEqual({"S0446": ["malware--1", "malware--2"]}, get_ids_by_external_id([duplicate, MALWARE, no_id]))
        with self.assertRaises(ValueError):
            get_ids_by_external_id([new_object("malware", "../S0446", "Ryuk")])

    def test_label_of_unknown_object(self):
        self.assertEqual("malware--9", get_label("malware--9", None))

    def test_write_graph(self):
        graph = get_related_objects_graph(self.graph, ["malware--1"], self.objects)
        with tempfile.TemporaryDirectory() as directory:
            write_related_objects_graph(graph, ["malware--1"], directory)
            self.assertEqual(["related-objects-1-hop.dot", "related-objects-1-hop.svg"], sorted(os.listdir(directory)))
