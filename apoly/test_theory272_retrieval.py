"""Small-library exact guards; never materializes a global index."""
from copy import deepcopy
import json
import unittest
from unittest.mock import patch

from theory257_adjudication import ROOT, file_sha
from theory272_retrieval import (
    LIBRARY, ReceiverPortfolio, build_library, shared_global_pool,
    validate_request, validate_selected_sources,
)


class ReadingLibraryTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.r = ReceiverPortfolio()

    def unknown(self):
        path = "theory271-main-integration.md"
        return {"id": "UNREVIEWED-TEST", "text": "native observation kernel detector",
                "source": {"path": path, "sha256": file_sha(ROOT / path)}}

    def test_frozen_library_reconstructs(self):
        self.assertEqual(build_library(), json.loads((ROOT / LIBRARY).read_text()))
        self.assertEqual(len(self.r.cards), 75)
        self.assertEqual(len(self.r.aliases), 30)

    def test_parent_cards_not_rewritten(self):
        old = json.loads((ROOT / "theory271-reading-contracts.json").read_text())["cards"]
        for c in old:
            self.assertEqual(c, self.r.cards[c["id"]])

    def test_guarded_family_dedup(self):
        r = self.r.select("solid completion product ordinary compact native defect", "solid-module-comparison", [], 8)
        reviewed = [c for c in r["portfolio"] if c["family"] is not None]
        self.assertEqual(len(reviewed), len({c["family"] for c in reviewed}))
        self.assertTrue(all(c["instance_supplied"] is False and c["executable"] is False for c in reviewed))

    def test_proof_route_alias_not_unknown(self):
        alias = self.r.aliases["T271-ROUTE-solid"]
        row = {"id": alias["id"], "source": alias["source"], "text": "solid product"}
        r = self.r.select("solid product", "solid-module-comparison", [row, self.unknown()], 8)
        self.assertEqual([c["id"] for c in r["portfolio"] if c["channel"] == "unknown-source-review"], ["UNREVIEWED-TEST"])
        c = next(c for c in r["portfolio"] if c["id"] == "t271-solid")
        self.assertEqual(c["matched_aliases"][0]["id"], "T271-ROUTE-solid")

    def test_file_level_metadata_alias(self):
        alias = self.r.aliases["T271-ROUTE-solid"]
        row = {"id": alias["id"], "source": {k: alias["source"][k] for k in ["path", "sha256"]}}
        self.r.select("solid product", "solid-module-comparison", [row], 8)

    def test_alias_wrong_source_rejected(self):
        row = {"id": "T271-ROUTE-solid", "source": self.unknown()["source"]}
        with self.assertRaises(ValueError):
            self.r.select("solid product", "solid-module-comparison", [row], 8)

    def test_coordinate_alias_is_narrower_not_transport(self):
        c = self.r.aliases["coord-t271-solid"]
        self.assertIn("not minimality", c["claim_subset"])
        self.assertEqual(c["kind"], "typed-coordinate-subclaim")
        self.assertFalse(self.r.packet["aliases_are_transports"])

    def test_closed_outer_open_completion(self):
        r = self.r.select("solid completion defect", "solid-module-comparison", [], 8)
        o = r["current_scoped_obligations"][0]
        self.assertIn("O=0", o["closed"])
        self.assertIn("completion", o["open"])
        self.assertIn("perfectoid", o["open"])
        self.assertTrue(o["historical_alternate_proofs_preserved"])

    def test_empty_native_scope_does_not_claim_input(self):
        r = self.r.select("native response diagonal observer", "native-kahler-response", [self.unknown()], 8)
        self.assertEqual(r["same_scope_library_cards"], 0)
        self.assertFalse(any(c["channel"] == "same-scope-source" for c in r["portfolio"]))
        self.assertFalse(r["no_path_claim"])

    def test_unknown_kept_and_checked(self):
        r = self.r.select("native observation kernel detector", "native-kahler-response", [self.unknown()], 8)
        self.assertTrue(any(c["channel"] == "unknown-source-review" for c in r["portfolio"]))
        self.assertIn("theory271-main-integration.md", r["selected_source_pins"])

    def test_unknown_stale_rejected(self):
        row = self.unknown(); row["source"]["sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            self.r.select("native observation", "native-kahler-response", [row], 8)

    def test_caps_and_boolean(self):
        for cap in [True, 0, 17, 8.0]:
            with self.assertRaises(ValueError):
                self.r.select("solid product", "solid-module-comparison", [], cap)
        for cap in [1, 2, 3, 8, 16]:
            result = self.r.select("solid product observer", "solid-module-comparison", [self.unknown()], cap)
            self.assertLessEqual(len(result["portfolio"]), cap)
            self.assertEqual(result["cross_receiver_and_unknown_slots_reserved"], cap >= 3)

    def test_bad_input_rejected_before_index(self):
        with patch.object(self.r.index, "search", side_effect=AssertionError("index called")):
            for q, scope, p in [("", "solid-module-comparison", None), ("x", "invented", None), ("x", "solid-module-comparison", "proved")]:
                with self.assertRaises(ValueError):
                    self.r.select(q, scope, [], 8, p)

    def test_no_native_binding_surface(self):
        self.assertFalse(hasattr(self.r, "native"))
        r = self.r.select("odd cycle support", "higher-chow-localization", [], 8)
        self.assertEqual(r["bindings_verified"], 0)
        self.assertEqual(r["automatic_promotions"], 0)
        self.assertFalse(r["scope_labels_are_types"])

    def test_passage_payload_validation(self):
        p = deepcopy(self.r.cards["t271-solid"]["extra_passages"][0])
        p["passage_sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            self.r._check_passage(p)
        c = deepcopy(self.r.cards["t271-solid"]); c["source_payload_sha256"] = "0" * 64
        with self.assertRaises(ValueError):
            self.r._check_record(c, {})

    def test_absolute_path_source_rejected(self):
        row = self.unknown(); row["source"]["path"] = str(ROOT / row["source"]["path"])
        with self.assertRaises(ValueError):
            validate_selected_sources({"portfolio": [row]})

    def test_shared_pool_queried_once_per_arm(self):
        class Index:
            def __init__(self, rows): self.rows, self.calls = rows, []
            def search(self, q, cap): self.calls.append((q, cap)); return {"portfolio": self.rows}
        class Source: pass
        s = Source(); s.metadata = Index([{"id": "a"}, {"id": "b"}]); s.reviewed = Index([{"id": "b"}, {"id": "c"}])
        pool, counts = shared_global_pool(s, "question")
        self.assertEqual([r["id"] for r in pool], ["a", "b", "c"])
        self.assertEqual(s.metadata.calls, [("question", 64)])
        self.assertEqual(s.reviewed.calls, [("question", 64)])
        self.assertEqual(counts["distinct_pool"], 3)


if __name__ == "__main__":
    unittest.main()
