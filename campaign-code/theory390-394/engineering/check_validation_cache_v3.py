"""Bounded synthetic controls for the exact official document-pin cache."""
from hashlib import sha256
import json
import os
from pathlib import Path
import sys
import tempfile
import unittest
from unittest import mock

import validate_commitments_v3 as v


def pin(path, raw, **extra):
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest(), **extra)


class DocumentPinCacheControls(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name) / "repository"
        self.root.mkdir()
        self.outside = Path(self.tmp.name) / "outside"
        self.outside.mkdir()
        self.file = self.root / "a"
        self.file.write_bytes(b"good")
        self.ref = pin("a", b"good")
        self.registry = self.root / v.module.EVIDENCE_ADDRESS_QUALIFICATIONS
        self.registry.parent.mkdir(parents=True)
        v.cache.clear()
        for key in v.counts:
            v.counts[key] = 0

    def qualified(self, external=None, witness=None):
        external = external or pin("../outside/not-read", b"good")
        witness = witness or self.ref
        qualification = dict(
            schema="ResearchEvidenceAddressQualifications-v1",
            adjudicated_by="root", automatic_promotions=0,
            entries=[dict(original_evidence_ref=external, repository_witness=witness)],
        )
        self.registry.write_text(json.dumps(qualification))
        return external, qualification

    def test_unchanged_local_evidence_reuses_successful_check(self):
        v.cached(self.root, self.ref)
        v.cached(self.root, self.ref)
        self.assertEqual(v.counts["original_checks"], 1)
        self.assertEqual(v.counts["document_pin_cache_hits"], 1)

    def test_same_size_changed_local_bytes_rejected(self):
        v.cached(self.root, self.ref)
        original_stat = self.file.stat()
        self.file.write_bytes(b"evil")
        os.utime(self.file, ns=(original_stat.st_atime_ns, original_stat.st_mtime_ns))
        with self.assertRaises(ValueError):
            v.cached(self.root, self.ref)

    def test_unchanged_qualified_evidence_reuses_registry_and_witness_check(self):
        external, _ = self.qualified()
        v.cached(self.root, external)
        checks = v.counts["original_checks"]
        v.cached(self.root, external)
        self.assertEqual(v.counts["original_checks"], checks)
        self.assertEqual(v.counts["qualified_reference_cache_hits"], 1)

    def test_changed_qualification_registry_rejected(self):
        external, qualification = self.qualified()
        v.cached(self.root, external)
        self.registry.write_text(json.dumps(dict(qualification, entries=[])))
        with self.assertRaises(ValueError):
            v.cached(self.root, external)

    def test_changed_qualified_witness_rejected(self):
        external, _ = self.qualified()
        v.cached(self.root, external)
        self.file.write_bytes(b"evil")
        with self.assertRaises(ValueError):
            v.cached(self.root, external)

    def test_changed_registry_can_replace_deleted_witness(self):
        external, _ = self.qualified()
        v.cached(self.root, external)
        (self.root / "replacement").write_bytes(b"good")
        self.qualified(external, pin("replacement", b"good"))
        self.file.unlink()
        v.original(self.root, external)
        previous = v.counts["original_checks"]
        v.cached(self.root, external)
        self.assertGreater(v.counts["original_checks"], previous)

    def test_retargeted_symlink_rejected(self):
        (self.root / "b").write_bytes(b"evil")
        link = self.root / "link"
        link.symlink_to("a")
        ref = pin("link", b"good")
        v.cached(self.root, ref)
        link.unlink()
        link.symlink_to("b")
        with self.assertRaises(ValueError):
            v.cached(self.root, ref)

    def test_same_document_different_pointer_uses_document_pin_cache(self):
        self.file.write_bytes(b'{"present": 1}')
        first = pin("a", self.file.read_bytes(), json_pointer="/present")
        second = dict(first, json_pointer="/absent", bytes=-1)
        # The official predicate checks the document pin, not either pointer
        # or a contained noncommit reference's declared byte-count field.
        v.original(self.root, first)
        v.original(self.root, second)
        v.cached(self.root, first)
        v.cached(self.root, second)
        self.assertEqual(v.counts["original_checks"], 1)
        self.assertEqual(v.counts["document_pin_cache_hits"], 1)

    def test_changed_expected_hash_rejected(self):
        v.cached(self.root, self.ref)
        with self.assertRaises(ValueError):
            v.cached(self.root, dict(self.ref, sha256=sha256(b"evil").hexdigest()))

    def test_external_full_reference_identity_preserved(self):
        external, _ = self.qualified(pin("../outside/not-read", b"good", json_pointer="/one"))
        v.cached(self.root, external)
        with self.assertRaises(ValueError):
            v.cached(self.root, dict(external, json_pointer="/two"))
        with self.assertRaises(ValueError):
            v.cached(self.root, dict(external, bytes=5))

    def test_local_symlink_retargeted_outside_rejected(self):
        (self.outside / "same").write_bytes(b"good")
        link = self.root / "link"
        link.symlink_to("a")
        ref = pin("link", b"good")
        v.cached(self.root, ref)
        self.qualified()
        link.unlink()
        link.symlink_to(self.outside / "same")
        with self.assertRaises(ValueError):
            v.cached(self.root, ref)

    def test_external_symlink_retargeted_inside_rechecked(self):
        (self.outside / "same").write_bytes(b"good")
        (self.root / "b").write_bytes(b"evil")
        link = self.root / "link"
        link.symlink_to(self.outside / "same")
        external, _ = self.qualified(pin("link", b"good"))
        v.cached(self.root, external)
        link.unlink()
        link.symlink_to("b")
        with self.assertRaises(ValueError):
            v.cached(self.root, external)

    def test_registry_symlink_retargeted_outside_rejected(self):
        external, qualification = self.qualified()
        v.cached(self.root, external)
        target = self.outside / "registry.json"
        target.write_text(json.dumps(qualification))
        self.registry.unlink()
        self.registry.symlink_to(target)
        with self.assertRaises(ValueError):
            v.cached(self.root, external)

    def test_witness_symlink_retargeted_outside_rejected(self):
        link = self.root / "witness"
        link.symlink_to("a")
        external, _ = self.qualified(witness=pin("witness", b"good"))
        v.cached(self.root, external)
        (self.outside / "same").write_bytes(b"good")
        link.unlink()
        link.symlink_to(self.outside / "same")
        with self.assertRaises(ValueError):
            v.cached(self.root, external)

    def test_symlink_dotdot_literal_key_collision_rechecked(self):
        (self.root / "target" / "sub").mkdir(parents=True)
        (self.root / "target" / "a").write_bytes(b"evil")
        (self.root / "link").symlink_to("target/sub")
        v.cached(self.root, self.ref)
        alias = dict(self.ref, path="link/../a")
        with self.assertRaises(ValueError):
            v.original(self.root, alias)
        with self.assertRaises(ValueError):
            v.cached(self.root, alias)

    def test_symlink_dotdot_external_classification_matches_official(self):
        (self.outside / "sub").mkdir()
        (self.outside / "a").write_bytes(b"good")
        (self.root / "link").symlink_to(self.outside / "sub")
        self.qualified()
        v.cached(self.root, self.ref)
        alias = dict(self.ref, path="link/../a")
        with self.assertRaises(ValueError):
            v.original(self.root, alias)
        with self.assertRaises(ValueError):
            v.cached(self.root, alias)

    def test_registry_mutation_during_reparse_rejected(self):
        external, qualification = self.qualified()
        real_read = Path.read_text
        reads = 0

        def read_text(path, *args, **kwargs):
            nonlocal reads
            if path == self.registry:
                reads += 1
                if reads == 2:
                    self.registry.write_text(json.dumps(dict(qualification, adjudicated_by="changed")))
            return real_read(path, *args, **kwargs)

        with mock.patch.object(Path, "read_text", read_text):
            with self.assertRaises(ValueError):
                v.cached(self.root, external)
        self.assertEqual(reads, 2)

    def test_commit_reference_always_uses_official_reader(self):
        ref = dict(self.ref, commit="test-commit")
        with mock.patch.object(v.module.subprocess, "check_output", return_value=b"good") as read:
            v.cached(self.root, ref)
            v.cached(self.root, ref)
        self.assertEqual(read.call_count, 2)
        self.assertEqual(v.counts["original_checks"], 2)
        self.assertEqual(v.counts["document_pin_cache_hits"], 0)


if __name__ == "__main__":
    suite = unittest.defaultTestLoader.loadTestsFromTestCase(DocumentPinCacheControls)
    names = [test.id().split(".")[-1] for test in suite]
    result = unittest.TextTestRunner(stream=sys.stderr, verbosity=2).run(suite)
    print(json.dumps(dict(
        schema="Theory390394CommitmentDocumentPinCacheHostiles-v3",
        status="PASS" if result.wasSuccessful() else "FAIL",
        checks=names,
        tests_run=result.testsRun,
        python_optimization_level=sys.flags.optimize,
        official_check_ref_sha256=v.OFFICIAL_CHECK_REF_SHA256,
        official_predicates_unchanged=True,
        validates_json_pointer=False,
        automatic_promotions=0,
    ), indent=2))
    raise SystemExit(0 if result.wasSuccessful() else 1)
