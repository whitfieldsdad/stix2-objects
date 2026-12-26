from collections import Counter
from unittest import TestCase

from pipeline.flows.generate_combined_graphs.flow import (
    Node,
    color_edges,
    count_edges_between_datasets,
    count_shared_nodes_and_edges,
    get_dataset_graph,
    get_dataset_object_type_graph,
)

TYPES_BY_DATASET = {
    "Enterprise": {"attack-pattern--1": "attack-pattern", "intrusion-set--1": "intrusion-set", "tool--1": "tool"},
    "Mobile": {"attack-pattern--2": "attack-pattern", "intrusion-set--1": "intrusion-set", "tool--1": "tool"},
    "KEV": {"vulnerability--1": "vulnerability", "vulnerability--2": "vulnerability"},
}
KEV_TO_ENTERPRISE = Node("KEV", "vulnerability"), Node("Enterprise", "attack-pattern")
SHARED_GROUPS = Node("Mobile", "intrusion-set"), Node("Enterprise", "intrusion-set")


class TestGenerateCombinedGraphs(TestCase):
    def test_only_count_edges_between_different_datasets(self):
        edges = count_edges_between_datasets([
            ("vulnerability--1", "primary-impact", "attack-pattern--1"),
            ("vulnerability--1", "secondary-impact", "attack-pattern--1"),
            ("vulnerability--1", "related-to", "vulnerability--2"),
            ("vulnerability--1", "primary-impact", "attack-pattern--unknown"),
        ], TYPES_BY_DATASET, "KEV")
        self.assertEqual({KEV_TO_ENTERPRISE: 2}, edges)

    def test_shared_objects_are_part_of_the_dataset_that_the_edge_is_from(self):
        triples = [("intrusion-set--1", "uses", "attack-pattern--2")]
        self.assertFalse(count_edges_between_datasets(triples, TYPES_BY_DATASET, "Mobile"))

    def test_count_shared_nodes_and_edges(self):
        shared = ("intrusion-set--1", "uses", "tool--1")
        nodes, edges = count_shared_nodes_and_edges(TYPES_BY_DATASET, {
            "Enterprise": {shared, ("intrusion-set--1", "uses", "attack-pattern--1")},
            "Mobile": {shared},
        })
        self.assertEqual({SHARED_GROUPS: 1, (Node("Mobile", "tool"), Node("Enterprise", "tool")): 1}, nodes)
        self.assertEqual({(Node("Mobile", "intrusion-set"), Node("Enterprise", "tool")): 1}, edges)

    def test_graphs(self):
        nodes = Counter({SHARED_GROUPS: 1})
        edges = Counter({KEV_TO_ENTERPRISE: 2000, SHARED_GROUPS: 3})

        graph = get_dataset_graph(nodes, edges, TYPES_BY_DATASET)
        self.assertEqual({"Enterprise (3)", "Mobile (3)", "KEV (2)"}, set(dict(graph.nodes(data="label")).values()))
        self.assertEqual(
            [("KEV", "Enterprise", "(2,000 edges)"), ("Mobile", "Enterprise", "(1 node, 3 edges)")],
            sorted(graph.edges(data="label")))

        graph = get_dataset_object_type_graph(nodes, edges, TYPES_BY_DATASET)
        self.assertEqual({
            "Enterprise: attack-pattern (1)",
            "Enterprise: intrusion-set (1)",
            "KEV: vulnerability (2)",
            "Mobile: intrusion-set (1)",
        }, set(dict(graph.nodes(data="label")).values()))
        self.assertEqual({"(2,000 edges)", "(1 node, 3 edges)"}, {label for *_, label in graph.edges(data="label")})

    def test_every_edge_has_its_own_color(self):
        graph = get_dataset_graph(Counter({SHARED_GROUPS: 1}), Counter({KEV_TO_ENTERPRISE: 1}), TYPES_BY_DATASET)
        color_edges(graph)
        self.assertEqual(2, len({color for *_, color in graph.edges(data="color")}))
