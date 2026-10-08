import importlib.util
import json
from pathlib import Path
import sqlite3
import sys
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import theory357_literature as module


class FederatedLiteratureControls(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.root = Path(self.temp.name)
        db = sqlite3.connect(self.root / "search.sqlite")
        db.executescript("CREATE TABLE cards(mechanism_id,paper_id,payload);"
                         "CREATE VIRTUAL TABLE cards_fts USING fts5(mechanism_id UNINDEXED,paper_id UNINDEXED,text);"
                         "CREATE TABLE index_meta(key,value);")
        for identifier, text in [("m1", "signed circuit relift"), ("m2", "signed circuit inverse")]:
            card = {"mechanism_id": identifier, "paper_id": "2609.16345v1", "guards": [identifier]}
            db.execute("INSERT INTO cards VALUES(?,?,?)", (identifier, card["paper_id"], json.dumps(card)))
            db.execute("INSERT INTO cards_fts VALUES(?,?,?)", (identifier, card["paper_id"], text))
        db.commit()
        db.close()
        self.mocks = [patch.object(module.intake, "load_shard_manifests", return_value=[]),
                      patch.object(module.intake, "load_assignments", return_value=({}, {})),
                      patch.object(module.intake, "_check_index_metadata"),
                      patch.object(module.intake, "verify_issued_source_pins", return_value=2)]
        for mock in self.mocks:
            mock.start()

    def tearDown(self):
        for mock in reversed(self.mocks):
            mock.stop()
        self.temp.cleanup()

    def test_distinct_mechanisms_from_one_paper_survive(self):
        result = module.card_query("signed circuit", root=self.root, limit=4)
        self.assertEqual({c["mechanism_id"] for c in result["matches"]}, {"m1", "m2"})
        self.assertEqual([c["guards"] for c in result["matches"]], [["m1"], ["m2"]])
        for card in result["matches"]:
            self.assertFalse(card["composable"])
            self.assertFalse(card["record_to_port_binding"])
            self.assertEqual(card["automatic_promotions"], 0)

    def test_bare_paper_id_reaches_versioned_mechanisms(self):
        result = module.card_query("2609.16345", root=self.root, limit=4)
        self.assertEqual(len(result["matches"]), 2)
        self.assertIn("exact paper ID", result["ranking"])
        self.assertEqual(result["native_checker_calls"], 0)

    def test_stale_index_is_rejected(self):
        with patch.object(module.intake, "_check_index_metadata", side_effect=ValueError("stale")):
            with self.assertRaisesRegex(ValueError, "stale"):
                module.card_query("circuit", root=self.root)

    def test_hostile_query_cannot_break_sql_or_promote(self):
        result = module.card_query("' OR 1=1 --", root=self.root)
        self.assertEqual(result["native_checker_calls"], 0)
        self.assertEqual(result["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
