"""Intake logistics hostile controls; synthetic sources, no corpus reads."""
from copy import deepcopy
import gzip
import hashlib
import io
import json
from pathlib import Path
import sqlite3
import sys
import tarfile
import tempfile
import unittest
from unittest.mock import patch

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / "apoly"))
import september_intake as intake
import september_inventory as inventory


SOURCE = "\n".join([
    r"\documentclass{article}",
    r"\begin{document}",
    r"\begin{abstract}",
    "Keywords: spectral rank descent. No proof is contained in this abstract.",
    r"\end{abstract}",
    r"\section{Integral transfer}",
    r"\begin{theorem}\label{thm:transfer}",
    "For a finite free integral module, the stated transfer preserves its chosen image.",
    r"\end{theorem}",
    r"\begin{proof}",
    "Split the actual module using the given integral retraction and retain its kernel.",
    r"\end{proof}",
    r"\end{document}",
]) + "\n"


class SeptemberIntakeTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory()
        self.addCleanup(self.temporary.cleanup)
        self.base = Path(self.temporary.name)
        self.root = self.base / "campaign"
        self.root.mkdir()
        self.source_dir = self.base / "fixture-mirror" / "2609.00001v1"
        self.source_dir.mkdir(parents=True)
        self.path = self.source_dir / "main.tex"
        self.path.write_text(SOURCE)
        data = self.path.read_bytes()
        self.ref = {"path": str(self.path), "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data), **inventory.text_properties(data),
            "role": "primary_tex", "reader_encoding": "plain"}
        self.source = {"paper_id": "2609.00001v1", "base_id": "2609.00001", "version": 1,
            "source_dir": str(self.source_dir), "title": "Synthetic transfer fixture",
            "categories": ["math.TEST"], "source_files": [self.ref]}
        self.inventory_path = self.root / "inventory.jsonl"
        self.write_jsonl(self.inventory_path, [self.source])
        intake.create_assignments(self.inventory_path, self.root)
        self.assignment_path = self.root / "assignments/batch-0001.json"
        self.assignment = intake.read_json(self.assignment_path)
        self.reading = self.reading_row()
        self.card = self.card_row()

    @staticmethod
    def write_jsonl(path, rows):
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_text("".join(json.dumps(row) + "\n" for row in rows))

    def anchor(self, start, end, purpose, ref=None):
        ref = ref or self.ref
        result = {"path": ref["path"], "sha256": ref["sha256"],
            "start_line": start, "end_line": end, "purpose": purpose}
        if "archive_member" in ref:
            result["archive_member"] = ref["archive_member"]
        return result

    def reading_row(self):
        return {"schema": intake.READ_SCHEMA, "paper_id": self.source["paper_id"],
            "reader_id": "synthetic-source-reader", "assignment_id": "batch-0001",
            "reading_depth": "structural-read",
            "source_anchors": [self.anchor(1, 13, "structural-traversal")],
            "section_map": [{"section": "Integral transfer", "summary": "Chosen integral image and retained kernel"}],
            "main_results": [{"statement": "Transfer preserves the chosen image", "hypotheses": ["Finite free integral module", "Actual retraction"], "anchor": self.anchor(7, 9, "statement")}],
            "proof_map": [{"mechanism": "Use the actual retraction", "steps": ["Split the given image", "Retain the kernel"], "anchor": self.anchor(10, 12, "proof")}],
            "unread_parts": [], "limitations": ["Source-asserted, not theorem-verified"],
            "mechanism_ids": ["sep26:2609.00001:v1:m1"],
            "disposition": "source-structurally-read", "reopening_condition": "Inspect a specified target retraction"}

    def card_row(self):
        return {"schema": intake.CARD_SCHEMA, "mechanism_id": "sep26:2609.00001:v1:m1",
            "paper_id": self.source["paper_id"], "reader_id": "synthetic-source-reader",
            "authority": intake.AUTHORITY, "automatic_promotions": 0, "composable": False,
            "source_claim": "The chosen transfer preserves its image", "anchors": [self.anchor(7, 9, "statement"), self.anchor(10, 12, "proof")],
            "inputs": ["Actual finite free integral module and retraction"],
            "operation": "Split the integral image via the given retraction",
            "outputs": ["Chosen image with retained kernel"], "guards": ["Integral coefficients", "Actual retraction"],
            "preserved": ["Kernel choice"], "forgotten": [], "residual": "No infinite completed receiver supplied",
            "positive_instance": "The displayed finite free integral source module",
            "cheap_test": "Check the given retraction identity",
            "atlas_hypotheses": [{"lineage": "finite module", "possible_use": "Retain a choice fibre", "missing_input": "Actual target retraction", "test": "Check the target identity", "status": "proposal"}],
            "reading_limitations": ["Source-asserted not independently verified"],
            "reopening_condition": "Supply the target retraction"}

    def validate(self, reading=None, card=None, **kwargs):
        return intake.validate_batch(self.assignment, [reading or self.reading], [card or self.card], **kwargs)

    def publish(self, readings=None, cards=None, suffix=""):
        read_path = self.root / f"readings/batch-0001{suffix}.jsonl"
        card_path = self.root / f"mechanisms/batch-0001{suffix}.jsonl"
        self.write_jsonl(read_path, readings if readings is not None else [self.reading])
        self.write_jsonl(card_path, cards if cards is not None else [self.card])
        return intake.validate_shards(self.root, self.assignment_path, read_path, card_path)

    def test_valid_source_asserted_receipt_never_verifies_mathematics(self):
        result = self.validate()
        self.assertEqual(result["source_count"], 1)
        self.assertEqual(result["mechanism_count"], 1)
        self.assertEqual(result["native_checker_calls"], 0)
        self.assertFalse(result["mathematical_claims_verified"])
        self.assertFalse(result["composable"])

    def test_hash_paper_member_and_span_controls(self):
        bad_readings = []
        for field, value in [("sha256", "0" * 64), ("path", "/invented/source"),
                             ("start_line", 0), ("start_line", True), ("end_line", 14)]:
            row = deepcopy(self.reading)
            row["source_anchors"][0][field] = value
            bad_readings.append(row)
        row = deepcopy(self.reading)
        row["paper_id"] = "2609.99999v1"
        bad_readings.append(row)
        row = deepcopy(self.reading)
        row["source_anchors"][0]["archive_member"] = "invented.tex"
        bad_readings.append(row)
        for row in bad_readings:
            with self.subTest(row=row), self.assertRaises(ValueError):
                self.validate(row)

    def test_changed_actual_source_bytes_rejected(self):
        self.path.write_text(SOURCE + "Changed evidence\n")
        with self.assertRaisesRegex(ValueError, "digest changed"):
            self.validate()

    def test_metadata_cannot_anchor_proof_even_with_forged_purpose(self):
        for start, end in [(1, 1), (3, 4), (4, 4)]:
            card = deepcopy(self.card)
            card["anchors"] = [self.anchor(start, end, "proof")]
            with self.assertRaisesRegex(ValueError, "metadata or abstract"):
                self.validate(card=card)
        card = deepcopy(self.card)
        card["anchors"] = [self.anchor(3, 4, "abstract")]
        with self.assertRaisesRegex(ValueError, "not a proof mechanism"):
            self.validate(card=card)

    def test_shallow_structural_and_omitted_member_rejected(self):
        for mutate in [lambda row: row.update(section_map=[]),
                       lambda row: row.update(proof_map=[]),
                       lambda row: row.update(unread_parts=["Proof appendix"]),
                       lambda row: row["source_anchors"][0].update(end_line=6)]:
            row = deepcopy(self.reading)
            mutate(row)
            with self.assertRaises(ValueError):
                self.validate(row)
        extra = self.source_dir / "appendix.tex"
        extra.write_text("A necessary lemma\n")
        ref = {"path": str(extra), "sha256": intake.file_hash(extra), "bytes": extra.stat().st_size,
            **inventory.text_properties(extra.read_bytes()), "role": "primary_tex", "reader_encoding": "plain"}
        assignment = deepcopy(self.assignment)
        assignment["sources"][0]["source_files"].append(ref)
        with self.assertRaisesRegex(ValueError, "full source"):
            intake.validate_batch(assignment, [self.reading], [self.card])

    def test_coverage_accepts_contiguous_chunks_not_gaps(self):
        row = deepcopy(self.reading)
        row["source_anchors"] = [self.anchor(1, 6, "structural-traversal"), self.anchor(7, 13, "structural-traversal")]
        self.validate(row)
        row["source_anchors"][1]["start_line"] = 8
        with self.assertRaisesRegex(ValueError, "unread line gap"):
            self.validate(row)

    def test_complete_depth_rejects_bad_decoding(self):
        assignment = deepcopy(self.assignment)
        assignment["sources"][0]["source_files"][0]["replacement_characters"] = 1
        with self.assertRaisesRegex(ValueError, "decoding replacement"):
            intake.validate_batch(assignment, [self.reading], [self.card])

    def test_partial_truncated_source_never_becomes_complete_by_line_coverage(self):
        assignment = deepcopy(self.assignment)
        source = assignment["sources"][0]
        source.update(asset_status="tex_partial_readable",
                      source_completeness="partial_truncated_archive",
                      exceptional_states=["source_archive_truncated"])
        with self.assertRaisesRegex(ValueError, "partial source"):
            intake.validate_batch(assignment, [self.reading], [self.card])
        reading = deepcopy(self.reading)
        reading.update(reading_depth="incomplete", unread_parts=["Full archive structure unavailable"])
        result = intake.validate_batch(assignment, [reading], [self.card])
        self.assertEqual(result["depths"], {"incomplete": 1})

    def test_unavailable_and_incomplete_are_not_negative_theorems(self):
        row = deepcopy(self.reading)
        row.update(reading_depth="unavailable", source_anchors=[], section_map=[],
            main_results=[], proof_map=[], mechanism_ids=[], unread_parts=["Source unavailable"])
        result = intake.validate_batch(self.assignment, [row], [])
        self.assertEqual(result["depths"], {"unavailable": 1})
        row["mechanism_ids"] = [self.card["mechanism_id"]]
        with self.assertRaisesRegex(ValueError, "unavailable"):
            self.validate(row)
        row = deepcopy(self.reading)
        row.update(reading_depth="incomplete", unread_parts=["Appendix not read"])
        self.validate(row)

    def test_forbidden_authority_and_invented_bindings(self):
        mutations = [{"authority": "proved"}, {"automatic_promotions": 1},
            {"automatic_promotions": False}, {"composable": True},
            {"proof_status": "independently-verified"}, {"executor": "native-constructor"},
            {"native_payload": {}}, {"record_to_port_binding": True}]
        for mutation in mutations:
            card = deepcopy(self.card)
            card.update(mutation)
            with self.subTest(mutation=mutation), self.assertRaises(ValueError):
                self.validate(card=card)
        card = deepcopy(self.card)
        card["atlas_hypotheses"][0]["status"] = "proved"
        with self.assertRaises(ValueError):
            self.validate(card=card)
        card = deepcopy(self.card)
        card["atlas_hypotheses"][0]["atlas_binding"] = "P123"
        with self.assertRaises(ValueError):
            self.validate(card=card)

    def test_duplicate_and_missing_record_ids(self):
        for readings, cards in [([self.reading, self.reading], [self.card]),
                                ([self.reading], [self.card, self.card]),
                                ([self.reading], []), ([], [self.card])]:
            with self.assertRaises(ValueError):
                intake.validate_batch(self.assignment, readings, cards)

    def test_partial_publication_never_counts_pending_papers_as_read(self):
        assignment = deepcopy(self.assignment)
        pending = deepcopy(self.source)
        pending["paper_id"] = "2609.00002v1"
        assignment["paper_ids"].append(pending["paper_id"])
        assignment["sources"].append(pending)
        with self.assertRaisesRegex(ValueError, "every assigned source"):
            intake.validate_batch(assignment, [self.reading], [self.card])
        result = intake.validate_batch(assignment, [self.reading], [self.card], partial=True)
        self.assertEqual(result["source_count"], 1)
        self.assertEqual(result["assignment_source_count"], 2)
        self.assertEqual(result["assignment_missing_papers"], [pending["paper_id"]])
        self.assertFalse(result["publication_complete"])
        self.assertFalse(result["mathematical_claims_verified"])
        for value in (1, "true"):
            with self.assertRaisesRegex(ValueError, "literal boolean"):
                intake.validate_batch(assignment, [self.reading], [self.card], partial=value)
        with self.assertRaisesRegex(ValueError, "actual source receipt"):
            intake.validate_batch(assignment, [], [], partial=True)

    def test_snapshot_pending_is_not_an_automated_reading_receipt(self):
        snapshot = intake.publish_snapshot(self.root, "before-reading")
        pin = next(row for row in snapshot["artifacts"] if row["kind"] == "reading-ledger")
        row = intake.read_jsonl(pin["path"])[0]
        self.assertEqual(row["status"], "pending")
        self.assertIsNone(row["reading_receipt_sha256"])
        self.assertEqual(snapshot["coverage"]["recorded_receipts"], 0)
        self.assertFalse(snapshot["export_generates_readings"])
        self.publish()
        with self.assertRaisesRegex(ValueError, "fresh label"):
            intake.publish_snapshot(self.root, "before-reading")
        after = intake.publish_snapshot(self.root, "after-reading")
        self.assertEqual(after["coverage"]["recorded_receipts"], 1)
        self.assertEqual(after["coverage"]["mechanism_candidates"], 1)

    def test_assignments_disjoint_deterministic_and_never_overwritten(self):
        before = self.assignment_path.read_bytes()
        intake.create_assignments(self.inventory_path, self.root)
        self.assertEqual(before, self.assignment_path.read_bytes())
        with self.assertRaisesRegex(ValueError, "new campaign root"):
            intake.create_assignments(self.inventory_path, self.root, size=1)
        with self.assertRaises(ValueError):
            intake.create_assignments(self.inventory_path, self.root, size=True)
        other_root = self.base / "many"
        many = []
        for number in range(23):
            source = deepcopy(self.source)
            source["paper_id"] = f"2609.{number:05d}v1"
            many.append(source)
        many_path = self.base / "many.jsonl"
        self.write_jsonl(many_path, many)
        manifest = intake.create_assignments(many_path, other_root, size=10)
        self.assertEqual(manifest["source_count"], 23)
        _, assignments = intake.load_assignments(other_root)
        self.assertEqual([len(row["paper_ids"]) for row in assignments.values()], [10, 10, 3])

    def test_pilots_are_immutable_separate_assignments_not_batch_duplicates(self):
        root = self.base / "with-pilots"
        rows = [deepcopy(self.source) for _ in range(3)]
        for row, paper in zip(rows, ["2609.39991v2", "2609.00258v1", "2609.00003v1"]):
            row["paper_id"] = paper
        inventory_path = self.base / "pilot-inventory.jsonl"
        self.write_jsonl(inventory_path, rows)
        intake.create_assignments(inventory_path, root, pilot_papers=["2609.39991v2", "2609.00258v1"])
        manifest, assignments = intake.load_assignments(root)
        self.assertEqual(manifest["source_count"], 3)
        self.assertEqual(set(assignments), {"pilot-39991", "pilot-00258", "batch-0001"})
        self.assertEqual(assignments["batch-0001"]["paper_ids"], ["2609.00003v1"])
        for pilot in ["pilot-39991", "pilot-00258"]:
            self.assertEqual(len(assignments[pilot]["paper_ids"]), 1)
        with self.assertRaisesRegex(ValueError, "new campaign root"):
            intake.create_assignments(inventory_path, root)

    def test_effective_inventory_corrections_are_pinned_without_overwriting_base(self):
        source = deepcopy(self.source)
        source.update(asset_status="tex_readable", exceptional_states=[])
        self.write_jsonl(self.inventory_path, [source])
        base_bytes = self.inventory_path.read_bytes()
        correction = {"schema": "September2026InventoryCorrection-v1",
            "correction_id": "synthetic-readability-guard", "paper_id": source["paper_id"],
            "base_id": source["base_id"], "inventory_sha256": intake.file_hash(self.inventory_path),
            "patch": {"source_completeness": "source_text_available_with_embedded_nul_guard"}}
        corrections_path = self.root / "inventory-corrections.jsonl"
        self.write_jsonl(corrections_path, [correction])
        effective_root = self.base / "effective"
        manifest = intake.create_assignments(self.inventory_path, effective_root)
        self.assertEqual(self.inventory_path.read_bytes(), base_bytes)
        self.assertEqual(manifest["inventory_corrections"]["sha256"], intake.file_hash(corrections_path))
        _, assignments = intake.load_assignments(effective_root)
        self.assertEqual(assignments["batch-0001"]["sources"][0]["inventory_corrections_applied"],
                         ["synthetic-readability-guard"])
        extra = dict(correction, correction_id="later-guard")
        self.write_jsonl(corrections_path, [correction, extra])
        with self.assertRaisesRegex(ValueError, "corrections changed"):
            intake.load_assignments(effective_root)

    def test_corrections_append_new_shards_and_preserve_prior_bytes(self):
        self.publish()
        original_path = self.root / "readings/batch-0001.jsonl"
        before = original_path.read_bytes()
        revised = deepcopy(self.reading)
        revised.update(supersedes_sha256=intake.digest(self.reading),
                       correction_reason="Clarify the limited proof scope")
        revised["limitations"].append("Target map not supplied")
        self.publish([revised], [], suffix="-correction-1")
        self.assertEqual(before, original_path.read_bytes())
        self.assertEqual(len(intake.load_shard_manifests(self.root)), 2)
        self.assertEqual(intake.coverage(self.root)["recorded_receipts"], 1)
        self.write_jsonl(original_path, [revised])
        with self.assertRaisesRegex(ValueError, "overwritten"):
            intake.coverage(self.root)

    def test_unknown_and_wrong_correction_predecessors_rejected(self):
        revised = deepcopy(self.reading)
        revised.update(supersedes_sha256="0" * 64, correction_reason="Bad predecessor")
        with self.assertRaisesRegex(ValueError, "unknown predecessor"):
            self.validate(revised)
        with self.assertRaisesRegex(ValueError, "exact predecessor"):
            self.validate(revised, previous_readings=[self.reading], previous_mechanisms=[self.card],
                          card=deepcopy(self.card))

    def test_validation_idempotence_and_byte_pinned_coverage(self):
        self.publish()
        result = intake.validate_shards(self.root, self.assignment_path)
        self.assertEqual(result["mechanism_count"], 1)
        self.assertEqual(len(intake.load_shard_manifests(self.root)), 1)
        result = intake.coverage(self.root)
        self.assertEqual(result["structurally_read_sources"], 1)
        self.assertFalse(result["source_pins_rechecked"])
        self.assertFalse(result["underlying_proofs_verified"])
        # A coverage receipt reports previous source-pin checking honestly;
        # it does not silently replay unchanged mathematics or source reading.
        self.path.write_text(SOURCE + "Later source change\n")
        self.assertEqual(intake.coverage(self.root)["recorded_receipts"], 1)
        with self.assertRaisesRegex(ValueError, "digest changed"):
            intake.validate_shards(self.root, self.assignment_path)

    def test_index_is_provisional_deterministic_diverse_and_nonexecuting(self):
        second = deepcopy(self.card)
        second["mechanism_id"] += ":alternate"
        second["operation"] = "Integral transfer retains a second proof route"
        self.reading["mechanism_ids"].append(second["mechanism_id"])
        self.publish(cards=[self.card, second])
        metadata = intake.rebuild_index(self.root)
        self.assertEqual(metadata["indexed_cards"], 2)
        first = intake.query_index("integral transfer", self.root, limit=8)
        self.assertEqual(first, intake.query_index("integral transfer", self.root, limit=8))
        self.assertEqual(len(first["matches"]), 1)
        for row in first["matches"]:
            self.assertEqual(row["authority"], intake.AUTHORITY)
            self.assertEqual(row["proof_status"], "source-asserted")
            self.assertFalse(row["composable"])
            self.assertFalse(row["input_objects_supplied"])
            self.assertFalse(row["record_to_port_binding"])
        self.assertEqual(first["native_checker_calls"], 0)
        self.assertEqual(intake.query_index("nonexistentneedle", self.root)["matches"], [])
        escaped = intake.query_index('integral OR " malformed * ()', self.root)
        self.assertEqual([row["mechanism_id"] for row in escaped["matches"]],
                         [row["mechanism_id"] for row in first["matches"]])
        with self.assertRaises(ValueError):
            intake.query_index("integral", self.root, limit=True)

    def test_unvalidated_rows_do_not_enter_index_and_new_manifest_invalidates_it(self):
        self.publish()
        self.write_jsonl(self.root / "mechanisms/unvalidated.jsonl", [dict(self.card, mechanism_id="unvalidated")])
        intake.rebuild_index(self.root)
        revised = deepcopy(self.reading)
        revised.update(supersedes_sha256=intake.digest(self.reading), correction_reason="Add honest debt")
        revised["limitations"].append("A target guard remains missing")
        self.publish([revised], [], suffix="-correction-2")
        with self.assertRaisesRegex(ValueError, "stale"):
            intake.query_index("integral", self.root)
        metadata = intake.rebuild_index(self.root)
        self.assertEqual(metadata["indexed_cards"], 1)

    def test_query_rehashes_source_bytes_without_replaying_proofs(self):
        self.publish()
        intake.rebuild_index(self.root)
        issued = intake.query_index("integral", self.root)
        self.assertTrue(issued["issued_source_pins_rechecked"])
        self.assertFalse(issued["full_mathematics_revalidated"])
        self.path.write_text(SOURCE + "Changed after index build\n")
        with self.assertRaisesRegex(ValueError, "issued source bytes changed"):
            intake.query_index("integral", self.root)

    def test_query_checks_effective_inventory_pin_not_only_shard_manifests(self):
        self.publish()
        intake.rebuild_index(self.root)
        self.write_jsonl(self.inventory_path, [dict(self.source, title="Changed census")])
        with self.assertRaisesRegex(ValueError, "frozen inventory changed"):
            intake.query_index("integral", self.root)

    def test_tar_member_and_gzip_readers_validate_exact_raw_and_text_pins(self):
        archive_path = self.source_dir / "source.tar"
        data = SOURCE.encode()
        with tarfile.open(archive_path, "w") as archive:
            member = tarfile.TarInfo("src/main.tex")
            member.size = len(data)
            archive.addfile(member, io.BytesIO(data))
        ref = {"path": str(archive_path), "archive_member": "src/main.tex",
            "raw_sha256": intake.file_hash(archive_path), "sha256": hashlib.sha256(data).hexdigest(),
            "bytes": len(data), **inventory.text_properties(data),
            "role": "primary_tex", "reader_encoding": "tar-member"}
        source = deepcopy(self.source)
        source["source_files"] = [ref]
        validator = intake.AnchorValidator(source)
        validator.check(self.anchor(10, 12, "proof", ref), proof=True)
        ref["raw_sha256"] = "0" * 64
        with self.assertRaisesRegex(ValueError, "archive digest changed"):
            intake.AnchorValidator(source).check(self.anchor(10, 12, "proof", ref), proof=True)
        compressed = self.source_dir / "main.tex.gz"
        compressed.write_bytes(gzip.compress(data))
        ref = {"path": str(compressed), "sha256": intake.file_hash(compressed),
            "bytes": compressed.stat().st_size, **inventory.text_properties(data),
            "role": "primary_tex", "reader_encoding": "gzip-text"}
        source["source_files"] = [ref]
        intake.AnchorValidator(source).check(self.anchor(10, 12, "proof", ref), proof=True)

    def test_pdf_reference_backend_and_line_ranges(self):
        pdf = self.source_dir / "paper.pdf"
        pdf.write_bytes(b"synthetic PDF fixture, converter mocked")
        conversion = {"backend": "synthetic-test-only", "version": "1"}
        ref = {"path": str(pdf), "sha256": intake.file_hash(pdf), "bytes": pdf.stat().st_size,
            **inventory.text_properties(SOURCE.encode()), "reader_encoding": "pdf-text",
            "role": "primary_pdf", "conversion": conversion}
        source = deepcopy(self.source)
        source["source_files"] = [ref]
        with patch.object(inventory, "_pdf_text", return_value=(SOURCE, conversion)):
            intake.AnchorValidator(source).check(self.anchor(10, 12, "proof", ref), proof=True)
        with patch.object(inventory, "_pdf_text", return_value=(SOURCE, {"backend": "changed"})):
            with self.assertRaisesRegex(ValueError, "backend changed"):
                intake.AnchorValidator(source).check(self.anchor(10, 12, "proof", ref), proof=True)

    def test_command_has_no_execute_or_receipt_generator(self):
        with patch("sys.stderr", io.StringIO()):
            with self.assertRaises(SystemExit):
                intake.parser().parse_args(["query", "integral", "--execute"])
        with patch("sys.stdout", io.StringIO()) as output:
            code = intake.main(["--root", str(self.root), "coverage"])
        self.assertEqual(code, 0)
        self.assertEqual(json.loads(output.getvalue())["recorded_receipts"], 0)
        self.assertFalse((self.root / "readings").exists())


if __name__ == "__main__":
    unittest.main()
