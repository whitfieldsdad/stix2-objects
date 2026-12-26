from unittest import TestCase

import networkx as nx

from pipeline.flows.generate_directed_graphs.flow import (
    count_missing_references,
    get_mitre_attack_types,
    get_relationship_graph_direction,
)


class TestMissingReferences(TestCase):
    def test_count_missing_references(self):
        g = nx.MultiDiGraph()
        g.add_edge("tool--1", "attack-pattern--1", key="uses")
        g.add_edge("tool--1", "attack-pattern--2", key="uses")
        g.add_edge("tool--2", "tool--1", key="revoked-by")
        self.assertEqual(1, count_missing_references(g, {"tool--1", "attack-pattern--1"}))


class TestGetMitreAttackTypes(TestCase):
    def test_only_objects_from_mitre_attack_are_renamed(self):
        g = nx.MultiDiGraph()
        g.add_node("malware--1", type="malware")
        g.add_edge("malware--1", "malware--2", key="related-to")
        g.add_edge("malware--1", "malware--3", key="related-to")
        types = get_mitre_attack_types(g, [{"id": "malware--1"}, {"id": "malware--2"}])
        self.assertEqual({"malware--2": "MITRE ATT&CK: malware"}, types)


class TestGetRelationshipGraphDirection(TestCase):
    def test_direction_depends_on_the_number_of_types(self):
        g = nx.MultiDiGraph()
        g.add_edge("vulnerability", "attack-pattern", key="primary-impact")
        g.add_edge("vulnerability", "attack-pattern", key="secondary-impact")
        self.assertEqual("LR", get_relationship_graph_direction(g))

        g.add_edge("malware", "attack-pattern", key="uses")
        self.assertEqual("TB", get_relationship_graph_direction(g))
