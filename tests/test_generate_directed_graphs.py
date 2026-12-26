from unittest import TestCase

import networkx as nx

from pipeline.flows.generate_directed_graphs.flow import get_relationship_graph_direction, remove_revoked_by_edges


class TestRemoveRevokedByEdges(TestCase):
    def test_remove_revoked_by_edges(self):
        g = nx.MultiDiGraph()
        g.add_node("tool--1", type="tool")
        g.add_node("tool--2", type="tool")
        g.add_edge("malware--1", "tool--1", key="revoked-by")
        g.add_edge("tool--1", "attack-pattern--1", key="uses")

        result = remove_revoked_by_edges(g)
        self.assertEqual({"tool--1", "tool--2", "attack-pattern--1"}, set(result))
        self.assertEqual([("tool--1", "attack-pattern--1", "uses")], list(result.edges(keys=True)))

        # The original is still used to list nodes and edges
        self.assertIn("malware--1", g)


class TestGetRelationshipGraphDirection(TestCase):
    def test_direction_depends_on_the_number_of_types(self):
        g = nx.MultiDiGraph()
        g.add_edge("vulnerability", "attack-pattern", key="primary-impact")
        g.add_edge("vulnerability", "attack-pattern", key="secondary-impact")
        self.assertEqual("LR", get_relationship_graph_direction(g))

        g.add_edge("malware", "attack-pattern", key="uses")
        self.assertEqual("TB", get_relationship_graph_direction(g))
