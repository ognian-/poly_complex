#!/usr/bin/env python3
"""Independent integrity, authority, and hostile tests for Theory203."""
from __future__ import annotations

import copy
import json
import re
import unittest

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory203_campaign import MODULES, PHASES
from theory203_common import ROOT, file_digest, valid_digest
from theory203_publication import (
    COLLECTIONS,
    PINNED,
    PublicationError,
    comparison_result,
    pins_match,
    replacement_allowed,
    source_audit,
    validate_atlas,
    validate_grammar,
)


def load(path):
    return json.loads((ROOT / path).read_text())


class Theory203Tests(unittest.TestCase):
    def test_all_phase_panels_green(self):
        for phase in PHASES:
            panel = load(f"theory203-{phase}-panel.json")
            self.assertEqual(panel["failures"], 0, phase)
            self.assertTrue(valid_digest(panel), phase)

    def test_receipts_are_complete_and_externally_hash_indexed(self):
        index = load("theory203-campaign-completeness.json")
        self.assertTrue(valid_digest(index))
        self.assertEqual((index["phase_count"], index["receipt_count"]), (8, 256))
        self.assertEqual(index["work_range"], [19361, 19616])
        rows = {row["work"]: row for row in index["receipts"]}
        self.assertEqual(set(rows), set(range(19361, 19617)))
        for work, row in rows.items():
            path = ROOT / row["path"]
            self.assertTrue(path.exists(), work)
            self.assertEqual(file_digest(path), row["file_sha256"], work)
            receipt = load(row["path"])
            self.assertEqual(receipt["work"], work)
            self.assertEqual(receipt["phase_failures"], 0)
            self.assertEqual(receipt["automatic_promotions"], 0)
            self.assertEqual(receipt["panel_digest"], row["panel_digest"])
            self.assertEqual(receipt["document"], row["document"])
            self.assertEqual(file_digest(ROOT / row["document"]), row["document_sha256"])
            self.assertEqual(file_digest(ROOT / row["work_record"]),
                             row["work_record_sha256"])

    def test_new_sources_have_no_placeholders(self):
        paths = tuple(dict.fromkeys(path for values in MODULES.values() for path in values))
        paths += ("env-lean/Theory203Export.lean",)
        for path in paths:
            audit = source_audit((ROOT / path).read_text())
            self.assertFalse(any(audit.values()), (path, audit))

    def test_lean_environment_receipt_is_exact_and_axiom_scoped(self):
        receipt = load("theory203-lean-build-receipt.json")
        manifest = load("theory203-formal-kernel-manifest.json")
        self.assertTrue(valid_digest(receipt))
        self.assertTrue(valid_digest(manifest))
        self.assertEqual(receipt["digest"], manifest["build_receipt_digest"])
        self.assertEqual(receipt["declaration_count"], manifest["declaration_count"])
        self.assertGreater(receipt["declaration_count"], 100)
        names = [row["name"] for row in receipt["declarations"]]
        self.assertEqual(len(names), len(set(names)))
        self.assertTrue(all(row["type"] for row in receipt["declarations"]))
        self.assertTrue(all("⋯" not in row["type"] and "⋯" not in row["signature"]
                            for row in receipt["declarations"]))
        accepted = set(receipt["accepted_foundational_axioms"])
        self.assertEqual(receipt["unexpected_axioms"], [])
        self.assertTrue(all(set(row["axioms"]) <= accepted
                            for row in receipt["declarations"]))
        self.assertTrue(all(command["exit_code"] == 0 for command in receipt["commands"]))
        for path, claimed in receipt["source_digests"].items():
            self.assertEqual(file_digest(ROOT / path), claimed)
        for path, claimed in receipt["toolchain_files"].items():
            self.assertEqual(file_digest(ROOT / path), claimed)
        self.assertEqual(receipt["mathlib_revision"],
                         "db584cd6d46c92f209a44c0f1c829460d327499d")

    def test_barrel_is_default_build_entry(self):
        receipt = load("theory203-lean-build-receipt.json")
        self.assertIn("EnvLean.Theory203Kernel", receipt["root"]["imports"])
        core = {"EnvLean." + path.rsplit("/", 1)[-1].removesuffix(".lean")
                for values in MODULES.values() for path in values
                if not path.endswith("Theory203Kernel.lean")}
        self.assertEqual(set(receipt["barrel"]["imports"]), core)
        self.assertFalse(core.intersection(receipt["root"]["imports"]))

    def test_manifest_uses_environment_names_not_source_regexes(self):
        manifest = load("theory203-formal-kernel-manifest.json")
        declarations = [row for module in manifest["modules"]
                        for row in module["declarations"]]
        self.assertTrue(all("." in row["name"] for row in declarations))
        # Lean, unlike a namespace-prefix regex, correctly attributes extension
        # declarations to the file that introduced them.
        self.assertIn("Polynomial.eval₂RingHom'.congr_simp",
                      {row["name"] for row in declarations})
        self.assertTrue(all(row["authority"] == "kernel-checked" for row in declarations))
        self.assertTrue(any("₁" in row["name"] or "₂" in row["name"]
                            for row in declarations))

    def test_trace_clients(self):
        row = load("theory202-trace-completion-separation.json")
        self.assertEqual(
            [(item["positive_total_trace"], item["supertrace"])
             for item in row["counterexamples"]],
            [(2, 0), (8, 0)],
        )

    def test_k7_tl6_client(self):
        row = load("theory202-k7-tl-mapping-cone.json")
        self.assertEqual(row["cycle_ranks"], {"K7": 199, "TL6": 345, "common": 79})
        self.assertEqual(row["mapping_cone_homology"], {"H0": 0, "H1": 266, "H2": 120})

    def test_cross_language_reconstruction_values_and_digests(self):
        row = load("theory203-cross-language-reconstruction.json")
        self.assertTrue(valid_digest(row))
        self.assertEqual([w["status"] for w in row["witnesses"]],
                         ["exact", "conditional-schema-match", "mapped",
                          "external-only-scoped"])
        cyclic = next(w for w in row["witnesses"] if w["id"] == "cyclic-three-orientation")
        self.assertEqual((cyclic["formal_value"], cyclic["external_value"]), (-7, 7))
        self.assertEqual(cyclic["comparison"], "absolute-value")
        annular = next(w for w in row["witnesses"] if w["id"].startswith("annular"))
        self.assertEqual(annular["external_value"], {"TL4": 2, "TL6": 5})
        self.assertEqual(len(annular["external_artifacts"]), 2)
        for artifact in row["artifacts"]:
            self.assertTrue(artifact["internal_digest_valid"])
            self.assertEqual(file_digest(ROOT / artifact["path"]), artifact["file_sha256"])

    def test_proof_dependency_complex_is_referential(self):
        complex_ = load("theory203-formal-dependency-complex.json")
        self.assertTrue(valid_digest(complex_))
        ids = {row["id"] for row in complex_["nodes"]}
        self.assertEqual(len(ids), complex_["node_count"])
        self.assertEqual(len(complex_["edges"]), complex_["edge_count"])
        self.assertTrue(all(row["source"] in ids and row["target"] in ids
                            for row in complex_["edges"]))
        self.assertTrue(any(row["kind"] == "import-dependency" for row in complex_["edges"]))

    def test_parent_pins_are_not_tautological(self):
        pins = load("theory203-parent-pins.json")
        self.assertTrue(valid_digest(pins))
        self.assertEqual(pins["pins"], PINNED)
        self.assertEqual(file_digest(ROOT / "atlas-deltas/theory202/grammar-manifest.json"),
                         PINNED["grammar_manifest_sha256"])
        self.assertEqual(file_digest(ROOT / "atlas-deltas/theory202/atlas/manifest.json"),
                         PINNED["atlas_manifest_sha256"])

    def test_append_only_grammar_and_fail_closed_executability(self):
        manifest = load("atlas-deltas/theory203/grammar-manifest.json")
        grammar = reconstruct_grammar("atlas-deltas/theory203/grammar-manifest.json")
        self.assertEqual(len(grammar), manifest["target_length"])
        self.assertEqual(digest_value(grammar), manifest["target_digest"])
        self.assertEqual(manifest["delta_length"], 256 + 8 + 20)
        rows = grammar[-manifest["delta_length"]:]
        self.assertTrue(all(not row["semantic_executable"] and row["executor"] is None
                            for row in rows))
        self.assertEqual(len({row["id"] for row in grammar}), len(grammar))
        self.assertTrue(all((ROOT / row["evidence"]).exists() for row in rows))

    def test_append_only_atlas_and_references(self):
        manifest = load("atlas-deltas/theory203/atlas/manifest.json")
        atlas = fast_materialize("atlas-deltas/theory203/atlas/manifest.json")
        self.assertEqual(digest_value(atlas), manifest["target_semantic_digest"])
        self.assertTrue(any(row["id"] == "t203-theory" for row in atlas["nodes"]))
        self.assertEqual(sum(row.get("lineage") == "theory203-work"
                             for row in atlas["nodes"]), 256)
        node_ids = {row["id"] for row in atlas["nodes"]}
        self.assertTrue(all(row["source"] in node_ids and row["target"] in node_ids
                            for row in atlas["edges"] if row["id"].startswith("t203-")))
        cone = next(row for row in atlas["higher_cells"]
                    if row["id"] == "t203-cell-common-spine-cone")
        self.assertIn("t203-formal-twotermmappingcone", cone["incidence"])

    def test_search_has_no_automatic_promotion(self):
        search = load("theory203-formal-search-candidates.json")
        self.assertTrue(valid_digest(search))
        self.assertEqual(search["automatic_promotions"], 0)
        self.assertTrue(all(not row["automatic_promotion"] for row in search["candidates"]))

    def test_successor_catalog_is_comprehensive_and_scope_honest(self):
        catalog = load("theory203-successor-catalog.json")
        panel = load("theory203-successor-cartography-panel.json")
        self.assertTrue(valid_digest(catalog))
        self.assertTrue(valid_digest(panel))
        self.assertEqual((catalog["theme_count"], panel["failures"]), (23, 0))
        self.assertEqual(catalog["priority_counts"], {"P0": 6, "P1": 10, "P2": 7})
        self.assertIn("not mechanically proved", catalog["completeness_claim"])
        required = {"id", "title", "priority", "missing_adapter_theorem",
                    "hostile_guard", "benchmark_impact", "lean_tractability",
                    "campaign_grouping"}
        self.assertTrue(all(required <= set(row) for row in catalog["themes"]))

    def test_dependency_and_search_scope_are_honest(self):
        dependency = load("theory203-formal-dependency-complex.json")
        search = load("theory203-formal-search-candidates.json")
        self.assertEqual(dependency["theorem_level_dependencies"], "not exported")
        self.assertFalse(search["generated_by_relaxed_engine"])
        self.assertIsNone(search["search_executor"])
        self.assertTrue(all(row["origin"].startswith("manually authored")
                            for row in search["candidates"]))

    def test_publication_panel_is_green_and_digest_valid(self):
        panel = load("theory203-publication-panel.json")
        self.assertTrue(valid_digest(panel))
        self.assertEqual(panel["failures"], 0)
        self.assertTrue(all(panel["checks"].values()))
        self.assertEqual(panel["automatic_promotions"], 0)

    def test_hostile_source_and_custom_axiom_are_rejected(self):
        self.assertTrue(source_audit("theorem bad : True := by sorry\n")["sorry"])
        self.assertTrue(source_audit("axiom oracle : False\n")["project_axiom"])
        self.assertTrue(source_audit("def hole : Prop := True\n")["trivial_open_prop"])

    def test_hostile_external_mismatch_is_rejected(self):
        self.assertTrue(comparison_result(-7, 7, "absolute-value"))
        self.assertFalse(comparison_result(-7, 8, "absolute-value"))
        self.assertFalse(comparison_result({"H0": 0}, {"H0": 1}, "exact"))

    def test_hostile_changed_parent_pin_is_rejected(self):
        changed = dict(PINNED)
        changed["atlas_target_digest"] = "0" * 64
        self.assertFalse(pins_match(changed))
        self.assertTrue(pins_match(PINNED))

    def test_hostile_dangling_atlas_incidence_is_rejected(self):
        parent = {name: [] for name in COLLECTIONS}
        new = {name: [] for name in COLLECTIONS}
        new["nodes"] = [{"id": "n"}]
        new["higher_cells"] = [{"id": "c", "incidence": ["missing"]}]
        target = {name: list(new[name]) for name in COLLECTIONS}
        target["global_counts"] = {name: len(target[name]) for name in COLLECTIONS}
        target["global_frontiers"] = []
        with self.assertRaises(PublicationError):
            validate_atlas(parent, new, target, set())

    def test_hostile_executable_grammar_without_executor_is_rejected(self):
        rows = [{"id": "P1", "semantic_executable": True, "executor": None,
                 "evidence": "theory203-campaign-contract.json"}]
        manifest = {"target_length": 1, "target_digest": digest_value(rows)}
        with self.assertRaises(PublicationError):
            validate_grammar([], rows, manifest)

    def test_immutable_install_decision(self):
        self.assertTrue(replacement_allowed(exists=False, identical=False, tracked=False,
                                            replace_draft=False))
        self.assertTrue(replacement_allowed(exists=True, identical=True, tracked=True,
                                            replace_draft=False))
        self.assertFalse(replacement_allowed(exists=True, identical=False, tracked=True,
                                             replace_draft=True))
        self.assertFalse(replacement_allowed(exists=True, identical=False, tracked=False,
                                             replace_draft=False))
        self.assertTrue(replacement_allowed(exists=True, identical=False, tracked=False,
                                            replace_draft=True))


if __name__ == "__main__":
    unittest.main()
