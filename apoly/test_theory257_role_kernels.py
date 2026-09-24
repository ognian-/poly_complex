"""Hostiles for role-only schema applicability; no mathematical replay."""
from copy import deepcopy
import ast
import unittest

from theory257_adjudication import selected, digest
from theory257_role_kernels import RoleKernels, expand_receipt_template, literal_groupings, declaration_projections


class RoleKernelTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.rows = selected()
        cls.kernels = RoleKernels(cls.rows)

    def find(self, collection, theory, predicate=lambda payload: True):
        return next(row for row in self.rows if row["collection"] == collection
                    and f"atlas-deltas/theory{theory}/" in row["source_address"]["path"]
                    and predicate(row["payload"]))

    def test_receipt_generators_across_four_eras_have_role_only_authority(self):
        for theory in (174, 180, 199, 203, 218, 238, 241):
            row = self.find("grammar", theory, lambda p: p.get("output_sort") == "ClaimReceipt")
            verdict = self.kernels.adjudicate(row)
            with self.subTest(theory=theory):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertFalse(verdict["mathematical_claim_verified"])
                self.assertEqual(verdict["role"], "scoped-evidence-to-claim-receipt-declaration")
                self.assertTrue(verdict["retained_claim"]["document"])
                self.assertTrue(verdict["retained_debt"])
                self.assertEqual(verdict["automatic_promotions"], 0)

    def test_exact_native_template_rejects_executable_or_wrong_sort(self):
        row = self.find("grammar", 203, lambda p: p.get("output_sort") == "ClaimReceipt")
        original = row["payload"]
        for key, value in (("semantic_executable", True), ("output_sort", "NativeTheorem"),
                           ("input_sorts", ["TypedPacket"]), ("executor", "unchecked.py"),
                           ("arity", True), ("residual", "proved globally"), ("guards", [])):
            altered = deepcopy(original)
            altered[key] = value
            with self.subTest(key=key), self.assertRaisesRegex(ValueError, "not the native"):
                self.kernels._receipt_grammar(altered, 203)

    def test_status_and_filename_alone_do_not_admit_operation(self):
        row = self.find("grammar", 203, lambda p: p.get("output_sort") != "ClaimReceipt")
        verdict = self.kernels.adjudicate(row)
        self.assertFalse(verdict["mathematical_claim_verified"])
        altered = deepcopy(row); altered["payload"]["evidence"] = "evidence/fabricated-certified.json"
        altered["payload_sha256"] = digest(altered["payload"])
        self.assertFalse(self.kernels.adjudicate(altered)["record_role_verified"])

    def test_selected_source_payload_and_ordinal_must_match(self):
        row = self.find("grammar", 203, lambda p: p.get("output_sort") == "ClaimReceipt")
        for change in ("payload", "payload-with-resealed-hash", "ordinal", "file-hash"):
            altered = deepcopy(row)
            if change.startswith("payload"):
                altered["payload"]["residual"] = "lost native non-proof guard"
                if change == "payload-with-resealed-hash":
                    altered["payload_sha256"] = digest(altered["payload"])
            elif change == "ordinal":
                altered["source_address"]["ordinal"] += 1
            else:
                altered["source_address"]["sha256"] = "0" * 64
            verdict = self.kernels.adjudicate(altered)
            with self.subTest(change=change):
                self.assertFalse(verdict["record_role_verified"])
                self.assertFalse(verdict["mathematical_claim_verified"])

    def test_matching_work_claim_document_is_required(self):
        row = self.find("grammar", 203, lambda p: p.get("output_sort") == "ClaimReceipt")
        p = row["payload"]
        with self.assertRaisesRegex(ValueError, "evidence work identity mismatch"):
            self.kernels._work_evidence(203, p["work"] + 1, p["evidence"])
        with self.assertRaisesRegex(ValueError, "theory identity mismatch"):
            self.kernels._work_evidence(204, p["work"], p["evidence"])

    def test_work_address_is_not_a_mathematical_object_constructor(self):
        for theory in (174, 180, 199, 203, 210):
            row = self.find("nodes", theory, lambda p: p.get("lineage") == f"theory{theory}-work")
            verdict = self.kernels.adjudicate(row)
            with self.subTest(theory=theory):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertEqual(verdict["role"], "work-receipt-address")
                self.assertFalse(verdict["mathematical_claim_verified"])

    def test_ingestion_and_phase_edges_require_real_typed_endpoints(self):
        for theory, kind in ((174, "evidence-ingestion"), (182, "belongs-to-phase"),
                             (200, "claim-in-phase"), (203, "claim-in-phase")):
            row = self.find("edges", theory, lambda p: p.get("kind") == kind)
            verdict = self.kernels.adjudicate(row)
            with self.subTest(theory=theory):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertFalse(verdict["mathematical_claim_verified"])
                altered = deepcopy(row["payload"])
                altered["target"] = "same-name-but-absent-endpoint"
                with self.assertRaises(ValueError):
                    self.kernels._work_role(altered, theory, "edges", row["source_address"])
                altered = deepcopy(row["payload"])
                altered["reflects"] = not altered["reflects"]
                with self.assertRaises(ValueError):
                    self.kernels._work_role(altered, theory, "edges", row["source_address"])

    def test_candidate_archive_projection_has_exact_ancestry_but_no_binding(self):
        for theory in (110, 111, 112, 113):
            row = self.find("proof_routes", theory,
                            lambda p: p.get("status") == "candidate-retained")
            verdict = self.kernels.adjudicate(row)
            with self.subTest(theory=theory):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertFalse(verdict["mathematical_claim_verified"])
                self.assertTrue(verdict["retained_claim"]["parent_source"])
                self.assertTrue(verdict["retained_claim"]["suffix"])
                self.assertIn("not a proved binding", " ".join(verdict["retained_debt"]))
                for change in ("guard", "suffix", "authority"):
                    altered = deepcopy(row["payload"])
                    if change == "guard":
                        altered["guards"] = []
                    elif change == "suffix":
                        altered["route"] = list(reversed(altered["route"]))
                    else:
                        altered["authority"] = "proved"
                    with self.subTest(change=change), self.assertRaisesRegex(ValueError, "projection differs"):
                        self.kernels._search_history(altered, theory)

    def test_canonical_base_and_unknown_schemas_remain_unresolved(self):
        row = next(row for row in self.rows if row["stratum"] == "canonical-base")
        verdict = self.kernels.adjudicate(row)
        self.assertFalse(verdict["record_role_verified"])
        self.assertEqual(verdict["mathematical_claim_verified"], False)
        self.assertTrue(verdict["reopening"])

    def test_exact_sidecar_projection_retains_claim_and_debt_without_certification(self):
        for theory in (124, 129, 133, 137):
            row = self.find("proof_routes", theory,
                            lambda p: p["id"].startswith(f"ATLAS:T{theory}:") and len(p["id"].split(":")) == 4
                            and "candidate" in p.get("role", ""))
            verdict = self.kernels.adjudicate(row)
            with self.subTest(theory=theory):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertFalse(verdict["mathematical_claim_verified"])
                self.assertEqual(verdict["retained_claim"]["native_payload"], row["payload"]["payload"])
                altered = deepcopy(row["payload"])
                altered["authority"] = "mathematically proved by archival import"
                with self.assertRaisesRegex(ValueError, "projection mismatch"):
                    self.kernels._sidecar_history(altered, theory)

    def test_feature_covers_preserve_named_holes_without_entailment(self):
        for theory in (146, 147):
            row = self.find("proof_routes", theory, lambda p: p.get("authority") == "heuristic-nonproof")
            verdict = self.kernels.adjudicate(row)
            with self.subTest(theory=theory):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertIn("not semantic entailment", verdict["retained_claim"]["scope"])
                altered = deepcopy(row["payload"])
                altered["missing"] = ["invented hole"]
                with self.assertRaisesRegex(ValueError, "projection mismatch"):
                    self.kernels._feature_candidate(altered, theory)

    def test_historical_formal_and_negative_outcomes_are_not_recertified(self):
        for role in ("hostile", "lean", "independent"):
            row = self.find("proof_routes", 133, lambda p: p["id"].startswith(f"ATLAS:T133:{role}:"))
            verdict = self.kernels.adjudicate(row)
            with self.subTest(role=role):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertFalse(verdict["mathematical_claim_verified"])
                self.assertIn("historical outcome", verdict["retained_claim"]["scope"])
                altered = deepcopy(row["payload"])
                altered["status"] = "newly-verified-unrestricted"
                with self.assertRaisesRegex(ValueError, "projection mismatch"):
                    self.kernels._sidecar_history(altered, 133)

    def test_publication_grouping_is_not_coherence_even_when_label_says_proved(self):
        for theory in (133, 218, 238):
            row = self.find("higher_cells", theory)
            verdict = self.kernels.adjudicate(row)
            with self.subTest(theory=theory):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertFalse(verdict["mathematical_claim_verified"])
                self.assertIn("not chain-map", verdict["retained_claim"]["scope"])
                altered = deepcopy(row["payload"])
                altered["incidence"] = list(altered["incidence"]) + ["invented-boundary"]
                with self.assertRaisesRegex(ValueError, "payload mismatch"):
                    self.kernels._grouping(altered, theory, row["source_address"])

    def test_declarative_grouping_extractor_never_executes_witness_calls(self):
        tree = ast.parse("""
def groups():
    cells = []
    for i, name in enumerate(('a', 'b')):
        cells.append({'id': name, 'name': name, 'rank': i + 2,
                      'status': 'proved', 'incidence': ['receipt']})
    cells.append({'id': 'not-literal', 'name': 'x', 'rank': 2,
                  'status': 'proved', 'incidence': compute_untrusted_witness()})
""")
        rows = literal_groupings(tree)
        self.assertEqual(set(rows), {"a", "b"})
        self.assertEqual(rows["b"][0]["rank"], 3)

    def test_phase_summary_requires_terminal_receipt_and_nonexecution(self):
        row = self.find("grammar", 194, lambda p: p.get("input_sorts") == ["ClaimReceiptFamily"])
        verdict = self.kernels.adjudicate(row)
        self.assertTrue(verdict["record_role_verified"], verdict)
        self.assertFalse(verdict["mathematical_claim_verified"])
        altered = deepcopy(row["payload"])
        altered["semantic_executable"] = True
        with self.assertRaisesRegex(ValueError, "complete nonexecuting"):
            self.kernels._phase_grammar(altered, 194)

    def test_early_work_importer_role_checks_links_without_proving_checks(self):
        row = self.find("proof_routes", 133, lambda p: p["id"].startswith("T133-WORK-"))
        verdict = self.kernels.adjudicate(row)
        self.assertTrue(verdict["record_role_verified"], verdict)
        self.assertFalse(verdict["mathematical_claim_verified"])
        self.assertEqual(verdict["retained_claim"]["declared_receipt_failures"], 0)

    def test_actual_address_collision_is_a_specific_reviewed_rejection(self):
        row = next(row for row in self.rows if row["record_id"] == "t196-work-16774")
        verdict = self.kernels.adjudicate(row)
        self.assertEqual(verdict["disposition"], "reviewed-role-rejection")
        self.assertEqual(verdict["retained_claim"]["referenced_work"], 16793)
        self.assertEqual(verdict["retained_claim"]["referenced_claim"], "196.25")
        self.assertTrue(verdict["support_sources"])
        self.assertFalse(verdict["mathematical_claim_verified"])

    def test_middle_receipt_states_are_not_mathematical_transitions(self):
        for theory in (139, 143, 158, 160, 165, 169, 173):
            row = self.find("grammar", theory, lambda p: p.get("name", "").startswith(f"T{theory}RecordWork"))
            verdict = self.kernels.adjudicate(row)
            with self.subTest(theory=theory):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertFalse(verdict["mathematical_claim_verified"])
                self.assertIn("publication addresses", verdict["retained_claim"]["scope"])
                for field, value in (("semantic_executable", True), ("output_sort", "Theorem"), ("guards", [])):
                    altered = deepcopy(row["payload"]); altered[field] = value
                    with self.assertRaises(ValueError):
                        self.kernels._middle_work(altered, theory, "grammar", row["source_address"])

    def test_ledger_native_executable_flag_is_preserved_not_honored(self):
        row = self.find("grammar", 160, lambda p: p.get("name", "").startswith("T160Route") and p.get("semantic_executable") is True)
        verdict = self.kernels.adjudicate(row)
        self.assertTrue(verdict["record_role_verified"], verdict)
        self.assertFalse(verdict["mathematical_claim_verified"])
        altered = deepcopy(row["payload"]); altered["semantic_executable"] = False
        with self.assertRaises(ValueError):
            self.kernels._ledger_grammar(altered, 160)

    def test_native_client_artifact_is_not_inhabited_port(self):
        for theory in (228, 238):
            row = self.find("nodes", theory, lambda p: p["id"].startswith(f"t{theory}-client-"))
            verdict = self.kernels.adjudicate(row)
            with self.subTest(theory=theory):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertFalse(verdict["mathematical_claim_verified"])
                altered = deepcopy(row["payload"]); altered["carrier"] = "evidence/fabricated.json"
                with self.assertRaises(ValueError):
                    self.kernels._client_declaration(altered, theory, "nodes", row["source_address"])

    def test_declaration_projection_does_not_evaluate_witness_code(self):
        tree = ast.parse('''
def additions():
    nodes = []
    for name in ("kernel", "cone"):
        nodes.append({"id": name, "rank": 2, "lineage": "test", "carrier": name})
    nodes.append({"id": "untrusted", "rank": 2, "lineage": "test", "carrier": run_theorem()})
''')
        rows = declaration_projections(tree, {})
        self.assertEqual({r[1]["id"] for r in rows}, {"kernel", "cone"})

    def test_late_native_declarations_keep_roles_without_claim_promotion(self):
        names = ("t142-Chow_Galois", "t156-stable-tree-point", "t169-disposition-hodge",
                 "t170-disposition-tree", "t220-formal-obstructionbarcode220",
                 "t228-coordinate-coord-t228-cyclic-cut", "t250-tech-graph-oriented-pairing-v1")
        for name in names:
            row = next(r for r in self.rows if r["record_id"] == name)
            verdict = self.kernels.adjudicate(row)
            with self.subTest(name=name):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertFalse(verdict["mathematical_claim_verified"])
                self.assertEqual(verdict["retained_claim"]["native_declaration"], row["payload"])
                self.assertNotIn("executable", verdict)
        seed = next(r for r in self.rows if r["record_id"] == "t156-stable-tree-point")
        self.assertNotIn("rank", self.kernels.adjudicate(seed)["retained_claim"]["native_declaration"])

    def test_route_display_arity_conflict_is_explicit_not_coerced(self):
        for name in ("P6475", "P6479", "P6693"):
            row = next(r for r in self.rows if r["record_id"] == name)
            verdict = self.kernels.adjudicate(row)
            with self.subTest(name=name):
                self.assertTrue(verdict["record_role_verified"], verdict)
                shape = verdict["retained_claim"]["typed_grammar_shape"]
                self.assertFalse(shape["well_formed_input_arity"])
                self.assertFalse(shape["executable_binding_admissible"])
                self.assertEqual(shape["declared_arity"], shape["named_input_count"] + 1)
                self.assertFalse(verdict["mathematical_claim_verified"])

    def test_historical_refs_are_not_rebound_to_current_values(self):
        for name in ("P10808", "t227-e-benchmark-3", "t247-e-bridge-t230-theory"):
            row = next(r for r in self.rows if r["record_id"] == name)
            verdict = self.kernels.adjudicate(row)
            with self.subTest(name=name):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertTrue(verdict["support_sources"])
                self.assertFalse(verdict["mathematical_claim_verified"])
        receipt = self.kernels.adjudicate(next(r for r in self.rows if r["record_id"] == "P10808"))
        self.assertIsNone(receipt["retained_claim"]["source_document"])
        self.assertIn("theory162-receiver-packet.md", receipt["retained_claim"]["actual_work_document_links"])

    def test_native_post_append_mutation_is_not_ignored(self):
        tree = ast.parse('''
def additions():
    out = {"nodes": []}
    nodes = out["nodes"]
    nodes.append({"id": "n", "rank": 1, "lineage": "test", "carrier": "named", "fiber": {}})
    nodes[-1]["fiber"].update({"orientation": "cochain"})
    return out
''')
        rows = declaration_projections(tree, {})
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0][1]["fiber"], {"orientation": "cochain"})

    def test_route_history_keeps_native_debt_and_source_occurrence(self):
        row = next(r for r in self.rows if r["record_id"] == "T116:H13:U005")
        verdict = self.kernels.adjudicate_history(row)
        self.assertTrue(verdict["record_role_verified"], verdict)
        interpretation = verdict["retained_claim"]["operative_role_interpretation"]
        self.assertTrue(interpretation["retrieval_guidance_only"])
        self.assertFalse(interpretation["composition_witness_supplied"])
        altered = deepcopy(row); altered["payload"]["guards"] = []
        altered["payload_sha256"] = digest(altered["payload"])
        self.assertFalse(self.kernels.adjudicate_history(altered)["record_role_verified"])

    def test_panel_byte_hash_does_not_certify_panel_claims(self):
        row = next(r for r in self.rows if r["record_id"] == "ATLAS:T136:panel:theory136-Hilbert-incidence-panel")
        verdict = self.kernels.adjudicate_history(row)
        self.assertTrue(verdict["record_role_verified"], verdict)
        self.assertIn("does not inspect or prove", verdict["retained_claim"]["scope"])
        altered = deepcopy(row["payload"]); altered["payload"]["sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "source hash mismatch"):
            self.kernels._panel_registration(altered, 136)

    def test_interaction_declarations_expose_unverified_witness_and_coinput_limits(self):
        for name in ("T149-INTERACTION-Totalize", "T149-INTERACTION-Boundary",
                     "T149-INTERACTION-Descent", "T149-RELATION-05"):
            row = next(r for r in self.rows if r["record_id"] == name)
            verdict = self.kernels.adjudicate_history(row)
            with self.subTest(name=name):
                self.assertTrue(verdict["record_role_verified"], verdict)
                self.assertFalse(verdict["mathematical_claim_verified"])
                self.assertEqual(len(verdict["retained_claim"]["native_apply_known_limits"]), 3)
                self.assertIn("first input only", " ".join(verdict["retained_claim"]["native_apply_known_limits"]))
                altered = deepcopy(row["payload"]); altered["authority"] = "proved-composed-construction"
                with self.assertRaisesRegex(ValueError, "publication projection mismatch"):
                    self.kernels._interaction_declaration(altered)


if __name__ == "__main__":
    unittest.main()
