"""Temporary fixtures only. Never replay this repository's mathematical ledger."""
import contextlib
import hashlib
import io
import json
from pathlib import Path
import shutil
import subprocess
import tempfile
import unittest

import run_cached_verifier_v1 as adapter


def write_json(path, value):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, sort_keys=True) + "\n")


def pin(root, name):
    raw = (root / name).read_bytes()
    return {"path": name, "sha256": hashlib.sha256(raw).hexdigest(), "bytes": len(raw)}


def fixture(root, *, qualified=False, linked=False, committed=False, wrong_digest=False,
            extra_ref=None, evidence_bytes=b"fixture evidence\n"):
    root.mkdir(parents=True, exist_ok=True)
    (root / "proof.txt").write_bytes(evidence_bytes)
    ordinary = pin(root, "proof.txt")
    if linked:
        (root / "alias.txt").symlink_to("proof.txt")
        ordinary["path"] = "alias.txt"
    if committed:
        subprocess.run(["git", "init", "-q", str(root)], check=True)
        subprocess.run(["git", "add", "proof.txt"], cwd=root, check=True)
        subprocess.run(["git", "-c", "user.name=Fixture", "-c", "user.email=fixture@example.invalid",
                        "commit", "-qm", "fixture"], cwd=root, check=True)
        ordinary["commit"] = subprocess.check_output(
            ["git", "rev-parse", "HEAD"], cwd=root, text=True).strip()
        # Only the commit blob should matter, as in the original check_ref.
        (root / "proof.txt").write_bytes(b"different worktree contents\n")
    if qualified:
        ordinary["path"] = "../never-open-external-proof.txt"
        write_json(root / "discovery-frontier/evidence-address-qualifications-v1.json", {
            "schema": "ResearchEvidenceAddressQualifications-v1", "adjudicated_by": "root",
            "automatic_promotions": 0,
            "entries": [{"original_evidence_ref": ordinary,
                         "repository_witness": pin(root, "proof.txt")}],
        })
    if wrong_digest:
        ordinary["sha256"] = "0" * 64
    if extra_ref:
        ordinary.update(extra_ref)
    evidence = [ordinary] * 12
    base = {"schema": "ResearchCommitmentEvent-v1", "automatic_promotions": 0,
            "commitment_id": "fixture-question"}
    register = {**base, "sequence": 1, "event": "register", "question": "Full fixture question?",
                "next_action": "Test fixture", "completion_test": "Resolve full fixture",
                "lines": ["fixture-line"], "origin": evidence, "status": "pending",
                "dependencies": [], "watch_lines": ["fixture-line"], "watch_inputs": ["fixture-input"]}
    attempt = {**base, "sequence": 2, "event": "attempt", "scope_id": "fixture-scope",
               "question_addressed": register["question"], "outcome": "partial",
               "result": "Fixture local result", "evidence": evidence, "next_action": "Retain full question",
               "atlas_disposition": {"status": "unchanged", "reason": "Fixture only"},
               "revisit_triggers": ["fixture-input"],
               "changes": {"lines": ["fixture-line"], "inputs": [], "commitment_ids": []}}
    raw_prefix = (json.dumps(register, sort_keys=True) + "\n").encode()
    ledger = raw_prefix + (json.dumps(attempt, sort_keys=True) + "\n").encode()
    ledger_path = root / "discovery-frontier/commitments-v1.jsonl"
    ledger_path.parent.mkdir(parents=True, exist_ok=True)
    ledger_path.write_bytes(ledger)

    def scope(count, raw, name):
        return {"schema": "ResearchCommitmentScope-v1", "automatic_promotions": 0,
                "scope_id": name, "opening_event_count": count,
                "carried_commitment_ids": ["fixture-question"],
                "must_attempt_commitment_ids": ["fixture-question"],
                "execution_batches": [{"commitment_ids": ["fixture-question"]}],
                "primary_deliverable": "searchable typed atlas",
                "opening_prefix": {"bytes": len(raw), "sha256": hashlib.sha256(raw).hexdigest()}}

    write_json(root / "successor.json", scope(2, ledger, "fixture-successor"))
    opening = scope(1, raw_prefix, "fixture-scope")
    opening["closure_evidence"] = {"prospective_search": evidence, "source_mechanisms": evidence,
                                    "atlas_publication": evidence,
                                    "successor_scope": [pin(root, "successor.json")]}
    write_json(root / "scope.json", opening)
    write_json(root / "parent.json", {"event_prefix": ordinary, "baseline_commit": "unused",
                                        "frozen_baseline_pins": evidence})
    write_json(root / "discovery-frontier/manifest-v2.json", {
        "parent_manifest": pin(root, "parent.json"), "pins": evidence})
    write_json(root / "research-frontier-current.json", {
        "frontier_manifest": pin(root, "discovery-frontier/manifest-v2.json"),
        "scope": pin(root, "scope.json"), "commitment_scope": pin(root, "scope.json")})


class CacheTests(unittest.TestCase):
    def setUp(self):
        self.temporary = tempfile.TemporaryDirectory(prefix="continuity-cache-fixture-")
        self.addCleanup(self.temporary.cleanup)
        self.root = Path(self.temporary.name) / "repository"

    def same(self, argv):
        plain, _ = adapter.execute(argv, root=self.root, cached=False)
        cached, counters = adapter.execute(argv, root=self.root)
        self.assertEqual(plain, cached)
        self.assertGreater(counters["digest_cache_hits"], 0)
        self.assertEqual(counters["initial_hashes"], counters["final_hashes"])
        return counters

    def same_error(self, argv, contains):
        messages = []
        for cached in (False, True):
            with self.assertRaises(ValueError) as error:
                adapter.execute(argv, root=self.root, cached=cached)
            messages.append(str(error.exception))
        self.assertEqual(*messages)
        self.assertIn(contains, messages[0])

    def test_all_original_cli_commands(self):
        fixture(self.root)
        for args in (["list"], ["list", "--line", "fixture-line"], ["validate"],
                     ["closure", "--scope", "scope.json", "--changed-line", "fixture-line"]):
            with self.subTest(args=args):
                self.same(args)

    def test_qualified_external_reference(self):
        fixture(self.root, qualified=True)
        self.same(["closure"])
        self.assertFalse((self.root.parent / "never-open-external-proof.txt").exists())

    def test_commit_blob_remains_live(self):
        fixture(self.root, committed=True)
        self.same(["closure"])

    def test_contained_symlink(self):
        fixture(self.root, linked=True)
        self.same(["closure"])

    def test_json_pointer_and_ordinary_byte_count_are_not_validated(self):
        fixture(self.root, extra_ref={"json_pointer": "/absent/not-checked", "bytes": 999999})
        self.same(["closure"])

    def test_changed_digest_same_original_failure(self):
        fixture(self.root, wrong_digest=True)
        self.same_error(["closure"], "changed evidence")

    def test_escaping_symlink_same_original_failure(self):
        fixture(self.root, linked=True)
        (self.root / "alias.txt").unlink()
        (self.root / "alias.txt").symlink_to("../outside.txt")
        self.same_error(["closure"], "evidence outside repository")

    def test_unreviewed_qualification_same_original_failure(self):
        fixture(self.root, qualified=True)
        path = self.root / "discovery-frontier/evidence-address-qualifications-v1.json"
        registry = json.loads(path.read_text())
        registry["adjudicated_by"] = "candidate"
        write_json(path, registry)
        self.same_error(["closure"], "unreviewed evidence address qualification")

    def test_duplicate_qualification_same_original_failure(self):
        fixture(self.root, qualified=True)
        path = self.root / "discovery-frontier/evidence-address-qualifications-v1.json"
        registry = json.loads(path.read_text())
        registry["entries"] *= 2
        write_json(path, registry)
        self.same_error(["closure"], "unqualified evidence outside repository")

    def test_qualified_witness_mismatch_same_original_failure(self):
        fixture(self.root, qualified=True)
        path = self.root / "discovery-frontier/evidence-address-qualifications-v1.json"
        registry = json.loads(path.read_text())
        registry["entries"][0]["repository_witness"]["sha256"] = "0" * 64
        write_json(path, registry)
        self.same_error(["closure"], "qualified witness differs from original pin")

    def mutated(self, mutation, pattern="changed"):
        stdout = io.StringIO()
        with contextlib.redirect_stdout(stdout), self.assertRaisesRegex(ValueError, pattern):
            adapter.execute(["closure"], root=self.root, before_finish=mutation)
        self.assertEqual(stdout.getvalue(), "")

    def test_changed_evidence_before_completion(self):
        fixture(self.root)
        self.mutated(lambda: (self.root / "proof.txt").write_bytes(b"replaced evidence\n"))

    def test_changed_scope_before_completion(self):
        fixture(self.root)
        self.mutated(lambda: (self.root / "scope.json").write_text("{}\n"))

    def test_changed_qualification_before_completion(self):
        fixture(self.root, qualified=True)
        self.mutated(lambda: (self.root / "discovery-frontier/evidence-address-qualifications-v1.json")
                     .write_text("{}\n"))

    def test_same_byte_internal_symlink_retarget_before_completion(self):
        fixture(self.root, linked=True)
        shutil.copyfile(self.root / "proof.txt", self.root / "identical.txt")

        def retarget():
            (self.root / "alias.txt").unlink()
            (self.root / "alias.txt").symlink_to("identical.txt")

        self.mutated(retarget, "address changed")

    def test_source_pin_initial_and_final_rejection(self):
        fixture(self.root)
        copy = self.root / "verifier.py"
        shutil.copyfile(adapter.SOURCE, copy)
        with self.assertRaisesRegex(ValueError, "source pin changed"):
            adapter.execute(["closure"], root=self.root, source=copy,
                            before_finish=lambda: copy.write_text("# changed\n"))
        with self.assertRaisesRegex(ValueError, "source pin changed"):
            adapter.execute(["closure"], root=self.root, source=copy)

    def test_end_rehash_is_not_only_a_stat_check(self):
        fixture(self.root)
        original = adapter.file_digest

        def corrupt_final_hash():
            adapter.file_digest = lambda path: "f" * 64

        self.addCleanup(setattr, adapter, "file_digest", original)
        self.mutated(corrupt_final_hash)


if __name__ == "__main__":
    unittest.main(verbosity=2)
