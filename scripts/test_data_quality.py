"""Offline unit tests for TenderHub tender-record deduplication."""
import unittest

from fetch_ted import deduplicate_items


class DeduplicateItemsTests(unittest.TestCase):
    def test_identical_repeats_are_removed(self):
        first = {"id": "123-2026", "t": "Tender A", "p": "2026-12-17"}
        second = dict(first)
        result = deduplicate_items([first, second])
        self.assertEqual(result, [first])

    def test_same_id_from_different_sources_is_preserved(self):
        ted = {"id": "123", "s": "ted", "t": "Tender A"}
        world_bank = {"id": "123", "s": "wb", "t": "Tender B"}
        self.assertEqual(deduplicate_items([ted, world_bank]), [ted, world_bank])

    def test_legacy_records_default_to_ted_source(self):
        record = {"id": "123-2026", "t": "Tender A"}
        self.assertEqual(deduplicate_items([record, dict(record)]), [record])

    def test_conflicting_repeats_are_rejected(self):
        first = {"id": "123-2026", "s": "ted", "t": "Tender A"}
        second = {"id": "123-2026", "s": "ted", "t": "Different title"}
        with self.assertRaisesRegex(RuntimeError, "Conflicting duplicate"):
            deduplicate_items([first, second])

    def test_missing_id_is_rejected(self):
        with self.assertRaisesRegex(RuntimeError, "missing an ID"):
            deduplicate_items([{"s": "ted", "t": "Tender A"}])


if __name__ == "__main__":
    unittest.main()
