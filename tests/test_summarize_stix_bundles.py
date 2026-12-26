from unittest import TestCase

from pipeline.flows.summarize_stix_bundles.flow import count_objects_by_type


class TestCountObjectsByType(TestCase):
    def test_objects_that_are_listed_twice_are_counted_once(self):
        objects = [{"id": f"tool--{i}", "type": "tool"} for i in (1, 2, 1)] + [{"id": "malware--1", "type": "malware"}]
        self.assertEqual({("tool",): 2, ("malware",): 1}, count_objects_by_type(objects))
