"""Hostile source-role checks; these tests do not prove geometric coherence."""
import ast
from copy import deepcopy
import unittest

from theory257_adjudication import selected
from theory257_canonical_higher import ATLAS, CanonicalHigher, build
from theory257_merge import review_complete


class CanonicalHigherTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.packet = build()
        cls.records = {r["record_id"]: r for r in cls.packet["records"]}
        cls.rows = {r["record_id"]: r for r in selected() if r["record_id"] in cls.records}

    def test_complete_allocated_frame_only(self):
        self.assertEqual(self.packet["reviewed"], 187)
        self.assertEqual(self.packet["unresolved"], [])
        self.assertTrue(all(self.packet["source_unchanged"].values()))
        for row in self.records.values():
            self.assertTrue(review_complete(row, "canonical-higher-review-v1.json"))
            self.assertFalse(row["mathematical_claim_verified"])
            self.assertEqual(row["automatic_promotions"], 0)

    def test_changed_boundary_is_not_a_valid_selected_occurrence(self):
        row = deepcopy(self.rows["h03"])
        row["payload"]["incidence"].append("manufactured-filler")
        with self.assertRaisesRegex(ValueError, "payload/source mismatch"):
            CanonicalHigher().adjudicate(row)

    def test_duplicate_native_edge_id_rejected(self):
        k = CanonicalHigher()
        data = k.s.data(ATLAS)
        data["edges"].append(deepcopy(data["edges"][0]))
        with self.assertRaisesRegex(ValueError, "duplicate native incidence ID"):
            k.index(ATLAS, "edges")

    def test_nested_atlas_ancestry_not_silently_dropped(self):
        refs = self.records["h03"]["support_sources"]
        self.assertTrue(any(ref.get("json_pointer", "").startswith("/atlas/higher_cells/") for ref in refs))

    def test_production_contacts_are_not_instance_bindings(self):
        rows = [r for r in self.records.values() if r["kernel_id"] == "production-input-incidence-not-filled-operation"]
        self.assertEqual(len(rows), 71)
        for row in rows:
            for contact in row["retained_claim"]["production_name_contacts_not_bindings"]:
                self.assertTrue(contact["same_output_carrier"])
                self.assertTrue(contact["is_all_incoming_at_declared_targets"])
                self.assertTrue(contact["all_input_instances_still_required"])
                self.assertFalse(contact["native_binding_verified"])

    def test_indexed_BGP_row_keeps_actual_matrix_and_derived_debt(self):
        claim = self.records["rw3-bgp-h01258"]["retained_claim"]
        row = next(a["value"] for a in claim["source_native_operands"] if a["kind"] == "indexed-native-row-operand")
        self.assertEqual(row["matrix"], [[0, 0, 0]] * 4)
        self.assertEqual(row["derived_H_minus_1"], 3)
        self.assertFalse(row["heart_involution"])

    def test_out_of_range_native_index_rejected(self):
        k = CanonicalHigher()
        payload = deepcopy(self.rows["rw3-bgp-h01258"]["payload"])
        payload["witness"]["index"] = 99999
        path = "apoly/retrospective_wave_three_promoted_atlas.py"
        with self.assertRaisesRegex(ValueError, "out of range"):
            k.index_operands(path, ast.parse(k.s.text(path)), payload)

    def test_empty_boundary_remains_unavailable_as_filler(self):
        rows = [r for r in self.records.values() if r["kernel_id"] == "empty-boundary-search-declaration-not-native-filler"]
        self.assertEqual(len(rows), 2)
        self.assertTrue(all(not r["retained_claim"]["declared_cell"]["incidence"] for r in rows))


if __name__ == "__main__":
    unittest.main()
