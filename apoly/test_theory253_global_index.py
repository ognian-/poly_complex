"""Whole-atlas visibility without automatic mathematical authority."""
from pathlib import Path
import unittest

from theory253_global_index import GlobalMechanismIndex, coordinate_chain, grammar_chain


ROOT = Path(__file__).resolve().parents[1]


class GlobalIndexTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.index = GlobalMechanismIndex(
            ROOT,
            atlas_manifest="atlas-deltas/theory252/atlas/manifest.json",
            grammar_manifest="atlas-deltas/theory252/grammar-manifest.json",
            coordinate_meta="theory252-coordinate-delta.json",
            reviewed_library="theory251-techniques-v2.json",
        )

    def test_all_seven_collections_and_address_hydration(self):
        result = self.index.coverage()
        self.assertEqual(len(result["atlas_collections"]), 5)
        self.assertEqual(result["grammar_productions"], 44315)
        self.assertEqual(result["typed_coordinates"], 462)
        self.assertEqual(result["all_records_discoverable"],
                         sum(result["atlas_collections"].values()) + 44315 + 462)
        self.assertEqual(result["automatically_executable_records"], 0)
        for address in ("P44313", "coord-t252-filtered-hensel",
                        "t252-theory"):
            # Atlas addresses are not assumed to have the same prefix as the
            # grammar or coordinates; this probes all three handle classes.
            handle = self.index.handle(address)
            self.assertEqual(self.index.load(handle)["id"], address)

    def test_reviewed_action_binding_and_guarded_questions(self):
        operations = self.index.reviewed_operations()
        self.assertGreaterEqual(len(operations), 30)
        self.assertTrue(all(row["operation_id"].endswith("@" + row["production_id"])
                            for row in operations))
        self.assertTrue(all(row["source_anchor"]["anchor"] for row in operations))
        direct = self.index.bidirectional_questions(
            source_sort="FiniteRationalJetQuotient",
            target_sort="FiniteResidualCertifiedLift", alias_budget=0)
        self.assertEqual(direct["cards"][0]["production_path"], ["P44313"])
        self.assertIn("SimpleRootData", direct["cards"][0]["missing_input_sorts"])
        self.assertEqual(direct["automatic_promotions"], 0)

    def test_untyped_and_aliases_are_not_wildcards(self):
        result = self.index.retrieve(source_sort="FiniteTraceSpectrum",
                                     target_sort="ContourResiduePacket", limit=3)
        self.assertEqual(result["grammar_hits"], [])
        self.assertGreater(self.index.coverage()["atlas_carrier_and_receiver_missing"], 0)
        self.assertTrue(all(row["type_debt"] for row in
                            result["type_alias_questions"]["target"]))
        with self.assertRaises(ValueError):
            self.index.retrieve(source_sort="", target_sort="X")

    def test_first_step_cannot_borrow_its_own_output(self):
        result = self.index.bidirectional_questions(
            source_sort="BoundaryInclusion", target_sort="ResponseMinor",
            alias_budget=0, limit=100)
        circular = [row for row in result["cards"]
                    if row["production_path"] == ["P52", "P55"]]
        self.assertEqual(len(circular), 1)
        self.assertIn("Response", circular[0]["missing_input_sorts"])

    def test_segment_reconstruction_is_stable(self):
        grammar, ghandles = grammar_chain(ROOT, "atlas-deltas/theory252/grammar-manifest.json")
        coords, chandles = coordinate_chain(ROOT, "theory252-coordinate-delta.json")
        self.assertEqual(len(grammar), len(ghandles))
        self.assertEqual(len(coords), len(chandles))
        self.assertEqual(grammar[-1]["id"], "P44315")
        self.assertEqual(coords[-1]["id"], "coord-t252-etp-history")


if __name__ == "__main__":
    unittest.main()
