#!/usr/bin/env python3
"""Hermetic guards for read-only mechanism-level source intake."""
from __future__ import annotations

from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import tempfile
import unittest

from mechanism_source_handoff import (
    event_triggered_contacts, export_research_need, feedback_record,
    mechanism_key, validate_mechanism, validate_mechanism_library,
)


FIRST = ("Under nilpotent extensions of Q-algebras, HP^Q is formally etale. "
         "This identifies the shifted tangent of J^p.")
SECOND = "Under properness, CycleMap preserves grading."
SOURCE = FIRST + "\n" + SECOND + "\n"


class SourceHandoffTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.path = self.root / "sources" / "1208.3111v4" / "source.tex"
        self.path.parent.mkdir(parents=True)
        self.path.write_text(SOURCE, encoding="utf-8")
        self.pin = {
            "source_id": "pridham-v4-local", "paper_id": "1208.3111", "version": "v4",
            "relative_path": "sources/1208.3111v4/source.tex",
            "sha256": sha256(SOURCE.encode("utf-8")).hexdigest(),
        }
        self.pins = {self.pin["source_id"]: self.pin}
        self.first = {
            "paper_id": "1208.3111", "version": "v4", "anchor_id": "goodwillie-passage",
            "mechanism_id": "periodic-cyclic-etaleness", "source_id": self.pin["source_id"],
            "kind": "source-theorem", "anchor_quote": FIRST,
            "relation_clause": "HP^Q is formally etale", "subject": "HP^Q",
            "predicate": "is formally etale",
            "hypothesis_quotes": ["Under nilpotent extensions of Q-algebras"],
            "offers": [{"sort": "PeriodicCyclicComparison", "coefficient": "Q"}],
            "requires": [{"sort": "NilpotentExtension", "coefficient": "Q"}],
            "reopen_conditions": ["construct the full receiver mixed-complex map"],
        }
        self.second = {
            "paper_id": "1208.3111", "version": "v4", "anchor_id": "cycle-passage",
            "mechanism_id": "proper-cycle-grading", "source_id": self.pin["source_id"],
            "kind": "proof-mechanism", "anchor_quote": SECOND,
            "relation_clause": "CycleMap preserves grading", "subject": "CycleMap",
            "predicate": "preserves grading", "hypothesis_quotes": ["Under properness"],
            "offers": [{"sort": "GradedCycleComparison", "coefficient": "Q"}],
            "requires": [{"sort": "ProperMap"}],
            "reopen_conditions": ["supply a proper native target map"],
        }
        self.need = {
            "id": "need-1", "atlas_digest": "atlas-frozen", "grammar_digest": "grammar-frozen",
            "question": "Can this target admit a full cyclic comparison?",
            "current_diagram": "target -> unknown cyclic receiver",
            "desired_change": "construct guarded comparison",
            "failed_mechanisms": ["naive J^p formal-etale claim"],
            "obstruction_scope": "full mixed-complex map absent",
            "acceptable_variants": ["conditional cyclic comparison"],
            "cheapest_observation": "check a two-term mixed-complex square",
            "demands": [{"sort": "PeriodicCyclicComparison", "coefficient": "Q"}],
        }

    def test_two_mechanisms_from_one_paper_survive(self):
        receipt = validate_mechanism_library([self.first, self.second], self.pins,
                                             self.root)
        self.assertEqual(receipt["papers"], 1)
        self.assertEqual(receipt["mechanisms"], 2)
        self.assertNotEqual(mechanism_key(self.first), mechanism_key(self.second))
        with self.assertRaisesRegex(ValueError, "duplicate"):
            validate_mechanism_library([self.first, deepcopy(self.first)], self.pins,
                                       self.root)

    def test_subject_swap_jp_vs_hpq_is_rejected(self):
        swapped = {**self.first, "subject": "J^p"}
        with self.assertRaisesRegex(ValueError, "subject/predicate"):
            validate_mechanism(swapped, self.pins, self.root)
        fake_clause = {**self.first, "relation_clause": "J^p is formally etale",
                       "subject": "J^p"}
        with self.assertRaisesRegex(ValueError, "not in source anchor"):
            validate_mechanism(fake_clause, self.pins, self.root)

    def test_hypothesis_must_be_local_to_claim_anchor(self):
        bad = {**self.first, "hypothesis_quotes": ["Under properness"]}
        with self.assertRaisesRegex(ValueError, "hypothesis"):
            validate_mechanism(bad, self.pins, self.root)

    def test_version_hash_and_path_guards(self):
        with self.assertRaisesRegex(ValueError, "paper/version"):
            validate_mechanism({**self.first, "version": "v3"}, self.pins, self.root)
        bad_pin = {**self.pin, "sha256": "0" * 64}
        with self.assertRaisesRegex(ValueError, "hash mismatch"):
            validate_mechanism(self.first, {self.pin["source_id"]: bad_pin}, self.root)
        escaped_pin = {**self.pin, "relative_path": "../source.tex"}
        with self.assertRaisesRegex(ValueError, "contained"):
            validate_mechanism(self.first, {self.pin["source_id"]: escaped_pin}, self.root)

    def test_need_export_and_changed_interface_only(self):
        exported = export_research_need(self.need)
        self.assertEqual(exported["automatic_promotions"], 0)
        self.assertIn("obstruction_scope", exported)
        second_need = {**self.need, "id": "need-2",
                       "demands": [{"sort": "GradedCycleComparison", "coefficient": "Q"}]}
        changed_need = event_triggered_contacts(
            [self.need, second_need], [self.first, self.second],
            {"kind": "need-interface-changed", "need_id": "need-1"},
            pins=self.pins, mirror_root=self.root,
        )
        self.assertEqual((changed_need["scanned_needs"],
                          changed_need["scanned_mechanisms"]), (1, 2))
        self.assertEqual(len(changed_need["contacts"]), 1)
        self.assertEqual(changed_need["contacts"][0]["mechanism_key"],
                         list(mechanism_key(self.first)))
        added = event_triggered_contacts(
            [self.need, second_need], [self.first, self.second],
            {"kind": "mechanism-interface-added",
             "mechanism_key": list(mechanism_key(self.second))},
            pins=self.pins, mirror_root=self.root,
        )
        self.assertEqual((added["scanned_needs"], added["scanned_mechanisms"]), (2, 1))
        self.assertEqual(added["contacts"][0]["need_id"], "need-2")
        self.assertEqual(len(added["contacts"]), 1)

    def test_wrong_coefficient_rejected_unknown_is_debt(self):
        wrong = {**self.first,
                 "offers": [{"sort": "PeriodicCyclicComparison", "coefficient": "F2"}]}
        result = event_triggered_contacts(
            [self.need], [wrong], {"kind": "need-interface-changed", "need_id": "need-1"},
            pins=self.pins, mirror_root=self.root,
        )
        self.assertEqual(result["contacts"], [])
        unknown = {**self.first, "offers": [{"sort": "PeriodicCyclicComparison"}]}
        result = event_triggered_contacts(
            [self.need], [unknown], {"kind": "need-interface-changed", "need_id": "need-1"},
            pins=self.pins, mirror_root=self.root,
        )
        self.assertEqual(result["contacts"][0]["matching_interfaces"][0]["guard_debt"],
                         ["unknown-coefficient"])

    def test_negative_feedback_is_deferred_not_permanent(self):
        contact = event_triggered_contacts(
            [self.need], [self.first],
            {"kind": "need-interface-changed", "need_id": "need-1"},
            pins=self.pins, mirror_root=self.root,
        )["contacts"][0]
        with self.assertRaisesRegex(ValueError, "reopening"):
            feedback_record(contact, outcome="missing-input", evidence="local-check")
        result = feedback_record(contact, outcome="missing-input", evidence="local-check",
                                 missing_input="full mixed-complex map",
                                 reopen_when="map constructed on target")
        self.assertEqual(result["reopen_when"], "map constructed on target")
        self.assertEqual(result["automatic_promotions"], 0)

    def test_handoff_never_writes_to_mirror(self):
        before = (self.path.read_bytes(), self.path.stat().st_mtime_ns,
                  sorted(path.relative_to(self.root).as_posix()
                         for path in self.root.rglob("*") if path.is_file()))
        validate_mechanism_library([self.first, self.second], self.pins, self.root)
        event_triggered_contacts(
            [self.need], [self.first, self.second],
            {"kind": "need-interface-changed", "need_id": "need-1"},
            pins=self.pins, mirror_root=self.root,
        )
        after = (self.path.read_bytes(), self.path.stat().st_mtime_ns,
                 sorted(path.relative_to(self.root).as_posix()
                        for path in self.root.rglob("*") if path.is_file()))
        self.assertEqual(before, after)


if __name__ == "__main__":
    unittest.main()
