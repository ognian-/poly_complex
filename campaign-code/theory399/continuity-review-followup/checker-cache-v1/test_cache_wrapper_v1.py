"""Bounded differential fixtures for the pinned research-commitment cache.

Only temporary repositories below this file's directory are exercised.  The
original checker is the semantic baseline; these tests never run a live ledger
or write to a maintained campaign record.

Run: python -B campaign-code/theory399/continuity-review-followup/checker-cache-v1/test_cache_wrapper_v1.py
"""
from __future__ import annotations

import contextlib
import copy
import hashlib
import importlib.util
import io
import json
import os
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest
from unittest import mock


sys.dont_write_bytecode = True
OWN_DIR = Path(__file__).resolve().parent
SPEC = importlib.util.spec_from_file_location(
    "checker_cache_v1_fixture_target", OWN_DIR / "checker_cache_v1.py"
)
if SPEC is None or SPEC.loader is None:
    raise RuntimeError("cannot load sibling cache wrapper")
WRAPPER = importlib.util.module_from_spec(SPEC)
sys.modules[SPEC.name] = WRAPPER
SPEC.loader.exec_module(WRAPPER)


def digest(raw: bytes) -> str:
    return hashlib.sha256(raw).hexdigest()


class CacheFixtureTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory(prefix="fixture-", dir=OWN_DIR)
        self.addCleanup(self.temp.cleanup)
        self.base = Path(self.temp.name)
        self.root = self.base / "repo"
        self.root.mkdir()
        self.payload = self.write("evidence.json", b'{"a":1,"b":2}\n')
        self.ref = self.pin("evidence.json")

    def write(self, relative: str, raw: bytes) -> Path:
        path = self.root / relative
        path.parent.mkdir(parents=True, exist_ok=True)
        path.write_bytes(raw)
        return path

    def write_json(self, relative: str, value) -> Path:
        return self.write(relative, (json.dumps(value, sort_keys=True) + "\n").encode())

    def pin(self, relative: str, **extra) -> dict:
        raw = (self.root / relative).read_bytes()
        return {"path": relative, "bytes": len(raw), "sha256": digest(raw), **extra}

    def pair(self):
        original = WRAPPER.load_original(self.root)
        cached, cache = WRAPPER.build_checker(self.root, cached=True)
        self.assertIsNotNone(cache)
        return original, cached, cache

    def accept_both(self, ref: dict):
        original, cached, cache = self.pair()
        original.check_ref(self.root, copy.deepcopy(ref))
        cached.check_ref(self.root, copy.deepcopy(ref))
        self.assertIsInstance(cache.seal(), dict)

    def reject_both(self, ref: dict):
        original, cached, _ = self.pair()
        for label, module in (("original", original), ("cached", cached)):
            with self.subTest(checker=label):
                with self.assertRaises((ValueError, FileNotFoundError, subprocess.CalledProcessError)):
                    module.check_ref(self.root, copy.deepcopy(ref))

    def mutate_same_size(self, path: Path):
        before = path.stat()
        raw = path.read_bytes()
        self.assertTrue(raw)
        replacement = bytes([raw[0] ^ 1]) + raw[1:]
        path.write_bytes(replacement)
        os.utime(path, ns=(before.st_atime_ns, before.st_mtime_ns))
        self.assertEqual(path.stat().st_size, before.st_size)
        self.assertEqual(path.stat().st_mtime_ns, before.st_mtime_ns)
        return before

    def qualification(self, ref=None, *, witness=None, duplicate=False):
        if ref is None:
            ref = {**self.ref, "path": "../outside.json", "json_pointer": "/a"}
        registry = {
            "schema": "ResearchEvidenceAddressQualifications-v1",
            "adjudicated_by": "root",
            "automatic_promotions": 0,
            "entries": [{"original_evidence_ref": copy.deepcopy(ref),
                         "repository_witness": copy.deepcopy(witness or self.ref)}],
        }
        if duplicate:
            registry["entries"].append(copy.deepcopy(registry["entries"][0]))
        self.write_json("discovery-frontier/evidence-address-qualifications-v1.json", registry)
        return ref, registry

    def git(self, *args: str) -> str:
        return subprocess.run(
            ["git", *args], cwd=self.root, check=True,
            stdout=subprocess.PIPE, stderr=subprocess.PIPE, text=True,
        ).stdout.strip()

    def init_git(self) -> str:
        self.git("init", "-q")
        self.git("config", "user.name", "Cache Fixture")
        self.git("config", "user.email", "cache-fixture@example.invalid")
        self.git("add", "evidence.json")
        self.git("commit", "-q", "-m", "fixture baseline")
        return self.git("rev-parse", "HEAD")

    def advance_git(self):
        self.write("evidence.json", b'{"a":9,"b":2}\n')
        self.git("add", "evidence.json")
        self.git("commit", "-q", "-m", "fixture mutation")

    def make_cli_fixture(self):
        refs = [{**self.ref, "json_pointer": "/a"},
                {**self.ref, "json_pointer": "/b"}, self.ref]
        register = {
            "schema": "ResearchCommitmentEvent-v1", "sequence": 1,
            "event": "register", "commitment_id": "fixture-question",
            "question": "Does the fixture preserve every original guard?",
            "next_action": "Exercise the next exact fixture.",
            "completion_test": "All explicit fixture guards hold.",
            "lines": ["fixture-line"], "origin": refs, "status": "pending",
            "dependencies": [], "watch_lines": ["fixture-line"],
            "watch_inputs": ["fixture-producer"], "automatic_promotions": 0,
        }
        attempt = {
            "schema": "ResearchCommitmentEvent-v1", "sequence": 2,
            "event": "attempt", "commitment_id": "fixture-question",
            "scope_id": "fixture-executed", "question_addressed": register["question"],
            "outcome": "partial", "result": {"observed": "bounded fixture only"},
            "evidence": refs * 2, "next_action": "Keep the producer pending.",
            "atlas_disposition": {"status": "candidate"},
            "changes": {"lines": [], "inputs": [], "commitment_ids": []},
            "revisit_triggers": {"watch_inputs": ["fixture-producer"]},
            "automatic_promotions": 0,
        }
        first = (json.dumps(register, sort_keys=True) + "\n").encode()
        raw = first + (json.dumps(attempt, sort_keys=True) + "\n").encode()
        self.write("discovery-frontier/commitments-v1.jsonl", raw)

        def scope(name, count, prefix):
            return {
                "schema": "ResearchCommitmentScope-v1", "scope_id": name,
                "opening_event_count": count,
                "opening_prefix": {"bytes": len(prefix), "sha256": digest(prefix)},
                "carried_commitment_ids": ["fixture-question"],
                "must_attempt_commitment_ids": ["fixture-question"],
                "execution_batches": [{"commitment_ids": ["fixture-question"]}],
                "primary_deliverable": "searchable typed atlas", "automatic_promotions": 0,
            }

        successor = scope("fixture-next", 2, raw)
        self.write_json("scope-next.json", successor)
        executed = scope("fixture-executed", 1, first)
        executed["closure_evidence"] = {
            "prospective_search": refs, "source_mechanisms": refs,
            "atlas_publication": refs, "successor_scope": [self.pin("scope-next.json")],
        }
        self.write_json("scope-executed.json", executed)
        self.write_json("discovery-frontier/manifest-v1.json", {
            "event_prefix": self.pin("discovery-frontier/commitments-v1.jsonl"),
            "frozen_baseline_pins": [],
        })
        self.write_json("discovery-frontier/manifest-v2.json", {
            "parent_manifest": self.pin("discovery-frontier/manifest-v1.json"), "pins": refs,
        })
        self.write_json("research-frontier-current.json", {
            "frontier_manifest": self.pin("discovery-frontier/manifest-v2.json"),
            "scope": self.pin("scope-executed.json"),
            "commitment_scope": self.pin("scope-next.json"),
        })

    def original_stdout(self, argv):
        original = WRAPPER.load_original(self.root)
        captured = io.StringIO()
        with mock.patch.object(sys, "argv", ["research_commitments.py", *argv]):
            with contextlib.redirect_stdout(captured):
                original.main()
        return captured.getvalue()

    def test_repeated_pointer_refs_preserve_results_and_reduce_payload_reads(self):
        original, cached, cache = self.pair()
        refs = [{**self.ref, "json_pointer": pointer} for pointer in ("/a", "/b", "/a")]
        read_bytes = Path.read_bytes
        reads = {"original": 0, "cached": 0}
        for label, module in (("original", original), ("cached", cached)):
            def observed_read(path, *, current=label):
                if path.resolve() == self.payload.resolve():
                    reads[current] += 1
                return read_bytes(path)

            with mock.patch.object(Path, "read_bytes", observed_read):
                for ref in refs:
                    module.check_ref(self.root, ref)
        self.assertEqual(reads["original"], 3)
        self.assertLess(reads["cached"], reads["original"])
        report = cache.seal()
        self.assertEqual(report["local_digest_calls"], 3)
        self.assertEqual(report["local_digest_hits"], 2)
        self.assertEqual(report["unique_files"], 1)
        self.assertEqual(report["initial_hashed_bytes"], self.ref["bytes"])
        self.assertEqual(report["final_hashed_bytes"], self.ref["bytes"])

    def test_stale_hash_is_rejected_after_same_path_was_cached(self):
        original, cached, cache = self.pair()
        stale = {**self.ref, "sha256": "0" * 64, "json_pointer": "/b"}
        for module in (original, cached):
            module.check_ref(self.root, self.ref)
            with self.assertRaises(ValueError):
                module.check_ref(self.root, stale)
        self.assertIsInstance(cache.seal(), dict)

    def test_ordinary_bytes_and_json_pointer_remain_ignored(self):
        self.accept_both({**self.ref, "bytes": -987, "json_pointer": "/absent", "extra": True})

    def test_missing_contained_file_is_rejected(self):
        self.reject_both({**self.ref, "path": "does-not-exist.json"})

    def test_contained_symlink_and_normalized_alias_are_accepted(self):
        (self.root / "link.json").symlink_to("evidence.json")
        for path in ("link.json", "folder/../evidence.json", str(self.payload)):
            with self.subTest(path=path):
                self.accept_both({**self.ref, "path": path})

    def test_unqualified_literal_escape_and_symlink_escape_are_rejected(self):
        (self.base / "outside.json").write_bytes(self.payload.read_bytes())
        (self.root / "escape.json").symlink_to(self.base / "outside.json")
        for path in ("../outside.json", "escape.json"):
            with self.subTest(path=path):
                self.reject_both({**self.ref, "path": path})

    def test_exact_external_qualification_uses_witness_even_if_external_differs(self):
        (self.base / "outside.json").write_bytes(b"not the witnessed evidence\n")
        ref, _ = self.qualification()
        self.accept_both(ref)

    def test_qualified_symlink_escape_uses_exact_registered_ref(self):
        (self.root / "escape.json").symlink_to(self.base / "missing-external.json")
        ref, _ = self.qualification({**self.ref, "path": "escape.json"})
        self.accept_both(ref)

    def test_qualification_requires_full_ref_equality_after_cache_hit(self):
        ref, _ = self.qualification()
        original, cached, _ = self.pair()
        for module in (original, cached):
            module.check_ref(self.root, ref)
            for changed in ({**ref, "json_pointer": "/b"},
                            {**ref, "another_json_pointer": "/a"},
                            {key: value for key, value in ref.items() if key != "json_pointer"}):
                with self.subTest(checker=module.__name__, ref=changed):
                    with self.assertRaises(ValueError):
                        module.check_ref(self.root, changed)

    def test_qualification_rejects_duplicate_entries(self):
        ref, _ = self.qualification(duplicate=True)
        self.reject_both(ref)

    def test_qualification_rejects_commit_even_when_exactly_registered(self):
        ref, _ = self.qualification({**self.ref, "path": "../outside.json", "commit": "HEAD"})
        self.reject_both(ref)

    def test_qualification_rejects_non_integer_bytes_and_wrong_witness_size(self):
        for ref_bytes, witness_bytes in ((True, self.ref["bytes"]),
                                         (self.ref["bytes"], self.ref["bytes"] + 1)):
            with self.subTest(ref_bytes=ref_bytes, witness_bytes=witness_bytes):
                ref, _ = self.qualification(
                    {**self.ref, "path": "../outside.json", "bytes": ref_bytes},
                    witness={**self.ref, "bytes": witness_bytes},
                )
                self.reject_both(ref)

    def test_qualification_rejects_unreviewed_registry_and_escaping_witness(self):
        ref, registry = self.qualification()
        for key, value in (("adjudicated_by", "peer"), ("automatic_promotions", False),
                           ("schema", "unreviewed")):
            with self.subTest(key=key):
                changed = {**registry, key: value}
                self.write_json("discovery-frontier/evidence-address-qualifications-v1.json", changed)
                self.reject_both(ref)
        (self.base / "outside.json").write_bytes(self.payload.read_bytes())
        self.qualification(ref, witness={**self.ref, "path": "../outside.json"})
        self.reject_both(ref)

    def test_equal_size_restored_mtime_mutation_rejected_on_reuse(self):
        original, cached, _ = self.pair()
        cached.check_ref(self.root, self.ref)
        self.mutate_same_size(self.payload)
        with self.assertRaises(ValueError):
            original.check_ref(self.root, self.ref)
        with self.assertRaises((ValueError, RuntimeError)):
            cached.check_ref(self.root, self.ref)

    def test_equal_size_restored_mtime_mutation_rejected_at_seal(self):
        _, cached, cache = self.pair()
        cached.check_ref(self.root, self.ref)
        self.mutate_same_size(self.payload)
        with self.assertRaises((ValueError, RuntimeError)):
            cache.seal()

    def test_atomic_replacement_with_same_size_and_mtime_rejected_at_seal(self):
        _, cached, cache = self.pair()
        cached.check_ref(self.root, self.ref)
        before = self.payload.stat()
        replacement = self.root / "replacement.json"
        replacement.write_bytes(b'{"a":9,"b":2}\n')
        os.utime(replacement, ns=(before.st_atime_ns, before.st_mtime_ns))
        replacement.replace(self.payload)
        self.assertEqual(self.payload.stat().st_size, before.st_size)
        self.assertEqual(self.payload.stat().st_mtime_ns, before.st_mtime_ns)
        with self.assertRaises((ValueError, RuntimeError)):
            cache.seal()

    def test_symlink_retarget_after_acceptance_rejected_at_seal(self):
        (self.root / "link.json").symlink_to("evidence.json")
        self.write("alternative.json", self.payload.read_bytes())
        _, cached, cache = self.pair()
        cached.check_ref(self.root, {**self.ref, "path": "link.json"})
        (self.root / "link.json").unlink()
        (self.root / "link.json").symlink_to("alternative.json")
        with self.assertRaises((ValueError, RuntimeError)):
            cache.seal()

    def test_qualification_registry_mutation_cannot_survive_seal(self):
        ref, registry = self.qualification()
        _, cached, cache = self.pair()
        cached.check_ref(self.root, ref)
        registry["adjudicated_by"] = "peer"
        self.write_json("discovery-frontier/evidence-address-qualifications-v1.json", registry)
        with self.assertRaises((ValueError, RuntimeError)):
            cache.seal()

    def test_git_immutable_commit_accepts_and_stale_hash_rejects(self):
        commit = self.init_git()
        ref = {**self.ref, "commit": commit}
        self.accept_both(ref)
        self.reject_both({**ref, "sha256": "0" * 64})

    def test_git_immutable_commit_remains_valid_after_head_moves(self):
        commit = self.init_git()
        original, cached, cache = self.pair()
        ref = {**self.ref, "commit": commit}
        cached.check_ref(self.root, ref)
        self.advance_git()
        original.check_ref(self.root, ref)
        cached.check_ref(self.root, ref)
        self.assertIsInstance(cache.seal(), dict)

    def test_git_symbolic_ref_movement_rejected_on_reuse(self):
        self.init_git()
        original, cached, _ = self.pair()
        ref = {**self.ref, "commit": "HEAD"}
        cached.check_ref(self.root, ref)
        self.advance_git()
        for module in (original, cached):
            with self.assertRaises((ValueError, RuntimeError)):
                module.check_ref(self.root, ref)

    def test_git_symbolic_ref_movement_rejected_at_seal(self):
        self.init_git()
        _, cached, cache = self.pair()
        cached.check_ref(self.root, {**self.ref, "commit": "HEAD"})
        self.advance_git()
        with self.assertRaises((ValueError, RuntimeError)):
            cache.seal()

    def test_real_original_cli_list_validate_and_closure_stdout_match(self):
        self.make_cli_fixture()
        commands = (["list"], ["list", "--line", "absent-line"], ["validate"],
                    ["closure", "--scope", "scope-executed.json"])
        for argv in commands:
            expected = self.original_stdout(argv)
            for cached in (False, True):
                with self.subTest(argv=argv, cached=cached):
                    published = io.StringIO()
                    with contextlib.redirect_stdout(published):
                        actual, report = WRAPPER.run_pinned(self.root, argv, cached=cached)
                    self.assertEqual(actual, expected)
                    self.assertEqual(published.getvalue(), "")
                    self.assertIsInstance(json.loads(actual), dict)
                    self.assertIsInstance(report, dict) if cached else self.assertIsNone(report)

    def test_real_original_cli_guard_failure_matches_without_publishing(self):
        self.make_cli_fixture()
        argv = ["closure", "--scope", "scope-executed.json", "--changed-line", "undeclared"]
        with self.assertRaises(ValueError):
            self.original_stdout(argv)
        for cached in (False, True):
            with self.subTest(cached=cached):
                published = io.StringIO()
                with contextlib.redirect_stdout(published):
                    with self.assertRaises(ValueError):
                        WRAPPER.run_pinned(self.root, argv, cached=cached)
                self.assertEqual(published.getvalue(), "")

    def test_final_seal_failure_discards_original_success_stdout(self):
        self.make_cli_fixture()
        self.assertEqual(json.loads(self.original_stdout(["validate"]))["status"], "PASS")
        published = io.StringIO()
        calls = []

        def before_seal():
            calls.append("after-original-main")
            self.mutate_same_size(self.payload)

        with contextlib.redirect_stdout(published):
            with self.assertRaises((ValueError, RuntimeError)):
                WRAPPER.run_pinned(self.root, ["validate"], before_seal=before_seal)
        self.assertEqual(calls, ["after-original-main"])
        self.assertEqual(published.getvalue(), "")

    def test_semantic_pointer_mutation_rejected_at_seal(self):
        self.make_cli_fixture()
        pointer = self.root / "research-frontier-current.json"
        published = io.StringIO()
        with contextlib.redirect_stdout(published):
            with self.assertRaises((ValueError, RuntimeError)):
                WRAPPER.run_pinned(
                    self.root, ["list"], before_seal=lambda: self.mutate_same_size(pointer)
                )
        self.assertEqual(published.getvalue(), "")

    def test_help_output_matches_original_and_argv_is_restored(self):
        original = WRAPPER.load_original(self.root)
        expected = io.StringIO()
        # argparse includes argv[0] in usage, so supply the original source path
        # that run_pinned uses while still executing only this fixture's module.
        with mock.patch.object(sys, "argv", [original.__file__, "--help"]):
            with contextlib.redirect_stdout(expected):
                with self.assertRaises(SystemExit) as exited:
                    original.main()
        self.assertEqual(exited.exception.code, 0)
        saved_argv = sys.argv
        for cached in (False, True):
            with self.subTest(cached=cached):
                published = io.StringIO()
                with contextlib.redirect_stdout(published):
                    actual, _ = WRAPPER.run_pinned(self.root, ["--help"], cached=cached)
                self.assertEqual(actual, expected.getvalue())
                self.assertEqual(published.getvalue(), "")
                self.assertIs(sys.argv, saved_argv)

    def test_argv_is_restored_after_original_main_failure(self):
        self.make_cli_fixture()
        saved_argv = sys.argv
        for cached in (False, True):
            with self.subTest(cached=cached):
                with self.assertRaises(ValueError):
                    WRAPPER.run_pinned(
                        self.root,
                        ["closure", "--scope", "scope-executed.json",
                         "--changed-line", "undeclared"],
                        cached=cached,
                    )
                self.assertIs(sys.argv, saved_argv)


if __name__ == "__main__":
    unittest.main(verbosity=2)
