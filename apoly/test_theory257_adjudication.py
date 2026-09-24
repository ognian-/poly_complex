"""Tests of sample preparation, not mathematical authority."""
import hashlib
import json
from pathlib import Path
import tempfile
import unittest

from theory257_adjudication import SourceReader, apportion, EXPECTED


class SamplingTests(unittest.TestCase):
    def test_targets_and_small_strata(self):
        self.assertEqual(sum((n + 9)//10 for n in EXPECTED.values()), 27987)
        allocation = apportion({"old": 3, "middle": 5, "new": 11}, 7)
        self.assertEqual(sum(allocation.values()), 7)
        self.assertTrue(all(0 <= allocation[k] <= n for k, n in
                            {"old": 3, "middle": 5, "new": 11}.items()))
        self.assertEqual(allocation, apportion({"new": 11, "old": 3, "middle": 5}, 7))

    def test_exact_source_occurrence_and_hostiles(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "fixture.jsonl"
            value = {"ordinal": 7, "payload": {"id": "r7", "status": "candidate"}}
            data = (json.dumps(value) + "\n").encode()
            path.write_bytes(data)
            row = {"record_id": "r7", "collection": "proof_routes", "source_address": {
                "path": path.name, "sha256": hashlib.sha256(data).hexdigest(),
                "ordinal": 7, "occurrence": {"segment_line": 1}}}
            reader = SourceReader(root)
            self.assertEqual(reader.hydrate(row)[0], value["payload"])
            for wrong in ({**row, "record_id": "r8"},
                          {**row, "source_address": {**row["source_address"], "ordinal": 8}},
                          {**row, "source_address": {**row["source_address"], "sha256": "0"*64}}):
                with self.assertRaises(ValueError):
                    reader.hydrate(wrong)

    def test_base_record_locates_declared_collection(self):
        with tempfile.TemporaryDirectory() as directory:
            root = Path(directory)
            path = root / "base.json"
            data = json.dumps({"productions": [{"id": "P0", "input_sorts": []}]}).encode()
            path.write_bytes(data)
            row = {"record_id": "P0", "collection": "grammar", "source_address": {
                "path": path.name, "sha256": hashlib.sha256(data).hexdigest(),
                "ordinal": 0, "occurrence": {}}}
            payload, locator = SourceReader(root).hydrate(row)
            self.assertEqual(payload["id"], "P0")
            self.assertEqual(locator["json_pointer"], "/productions/0")


if __name__ == "__main__":
    unittest.main()
