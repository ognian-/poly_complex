"""Hostile identity, source-read, and mirror non-mutation checks."""
import hashlib
import io
import json
from pathlib import Path
import tarfile
import tempfile
import unittest

from september_inventory import (build_inventory, canonicalize, inspect_directory,
                                 read_source_text, source_role, write_inventory, _page_ranges,
                                 load_effective_inventory)


class SeptemberInventoryTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.mirror = self.root / "mirror"
        self.sources = self.mirror / "sources/arxiv"
        self.sources.mkdir(parents=True)

    def paper(self, name, text="\\documentclass{article}\n\\begin{document}\nClaim.\n\\end{document}\n"):
        directory = self.sources / name
        (directory / "source").mkdir(parents=True)
        (directory / "source/main.tex").write_text(text)
        return directory

    def test_latest_local_version_not_lexicographic_and_old_retained(self):
        self.paper("2609.00001v2")
        self.paper("2609.00001v10")
        rows, historical, manifest = build_inventory(self.mirror, self.root)
        self.assertEqual(rows[0]["version"], 10)
        self.assertEqual(historical[0]["version"], 2)
        self.assertEqual(manifest["acquired_base_count"], 1)

    def test_unversioned_not_guessed_and_digest_alias_resolved(self):
        a = self.paper("2609.00001")
        b = self.paper("2609.00001v3")
        for directory in (a, b):
            (directory / "source.tar").write_bytes(b"same exact asset")
        self.paper("2609.00002")
        rows, history, _ = build_inventory(self.mirror, self.root)
        self.assertEqual(rows[0]["paper_id"], "2609.00001v3")
        self.assertEqual(len(rows[0]["aliases"]), 1)
        self.assertIsNone(rows[1]["version"])
        self.assertEqual(history, [])

    def test_unresolved_distinct_asset_not_called_older(self):
        self.paper("2609.00001")
        self.paper("2609.00001v1")
        rows, history, _ = build_inventory(self.mirror, self.root)
        self.assertEqual(rows[0]["version"], 1)
        self.assertEqual(history[0]["ordering"], "unresolved_not_asserted_older")

    def test_version_conflict_remains_visible(self):
        directory = self.paper("2609.00001v2")
        (directory / "metadata.json").write_text(json.dumps({"id": "2609.00001v3", "version": 3}))
        row = inspect_directory(directory, self.root, {})
        self.assertEqual(row["version"], 2)
        self.assertIn("version_claim_conflict", row["exceptional_states"])

    def test_virtual_archive_members_and_raw_digest_guard(self):
        directory = self.sources / "2609.00001v1"
        directory.mkdir()
        data = b"\\documentclass{article}\n\\begin{document}\nTest\n\\end{document}\n"
        with tarfile.open(directory / "source.tar", "w:gz") as archive:
            member = tarfile.TarInfo("paper.tex")
            member.size = len(data)
            archive.addfile(member, io.BytesIO(data))
            ancillary = tarfile.TarInfo("anc/ignored.bin")
            ancillary.size = 100000
            archive.addfile(ancillary, io.BytesIO(b"x" * ancillary.size))
        row = inspect_directory(directory, self.root, {})
        ref = row["source_files"][0]
        self.assertEqual(ref["reader_encoding"], "tar-member")
        self.assertEqual(ref["sha256"], hashlib.sha256(data).hexdigest())
        self.assertEqual(read_source_text(ref, self.root), data.decode())
        (directory / "source.tar").write_bytes(b"changed")
        with self.assertRaisesRegex(ValueError, "archive digest changed"):
            read_source_text(ref, self.root)

    def test_regular_raw_sha_and_decoding_pinned(self):
        directory = self.paper("2609.00001v1")
        (directory / "source/main.tex").write_bytes(b"\\documentclass{article}\n\xff\n")
        row = inspect_directory(directory, self.root, {})
        ref = row["source_files"][0]
        self.assertEqual(ref["replacement_characters"], 1)
        self.assertIn("\ufffd", read_source_text(ref, self.root))
        (directory / "source/main.tex").write_text("changed")
        with self.assertRaisesRegex(ValueError, "source digest changed"):
            read_source_text(ref, self.root)

    def test_stray_nul_retained_without_dropping_textual_manuscript(self):
        directory = self.paper("2609.00001v1")
        path = directory / "source/main.tex"
        path.write_bytes(path.read_bytes() + b"\0\n")
        row = inspect_directory(directory, self.root, {})
        self.assertEqual(row["asset_status"], "tex_readable")
        self.assertEqual(row["source_files"][0]["embedded_nul_characters"], 1)
        self.assertIn("\0", read_source_text(row["source_files"][0], self.root))
        self.assertIn("embedded_nul_in_text:source/main.tex", row["exceptional_states"])

    def test_truncated_archive_reads_intact_early_member_without_eof_scan(self):
        directory = self.sources / "2609.00001v1"
        directory.mkdir()
        data = b"\\documentclass{article}\n\\begin{document}\nEarly member\n"
        path = directory / "source.tar"
        with tarfile.open(path, "w:gz") as archive:
            member = tarfile.TarInfo("early.tex")
            member.size = len(data)
            archive.addfile(member, io.BytesIO(data))
            later = tarfile.TarInfo("anc/later.bin")
            later.size = 100000
            archive.addfile(later, io.BytesIO(bytes(range(256)) * 390 + b"x" * 160))
        path.write_bytes(path.read_bytes()[:-100])
        row = inspect_directory(directory, self.root, {})
        self.assertTrue(any("archive_parse_failed" in error for error in row["exceptional_states"]))
        self.assertEqual(read_source_text(row["source_files"][0], self.root), data.decode())

    def test_roles_do_not_mistake_main_template_or_examples_for_packages(self):
        self.assertEqual(source_role("elsarticle-template.tex", "\\documentclass{article}"), "primary_tex")
        self.assertEqual(source_role("section/examples.tex", "\\section{Examples}"), "primary_tex")
        self.assertEqual(source_role("packages.tex", "\\usepackage{amsmath}"), "tex_support")
        self.assertEqual(source_role("anc/notes.tex", "\\documentclass{article}"), "ancillary_tex")
        self.assertEqual(source_role("generated/table.tex", "numbers"), "author_generated_companion")

    def test_pdf_page_lines_match_splitlines_across_newline_boundaries(self):
        text = "First\n\fSecond\nThird\fLast"
        lines = text.splitlines()
        ranges = _page_ranges(text)
        self.assertEqual(lines[ranges[0]["start_line"] - 1], "First")
        self.assertEqual(lines[ranges[1]["start_line"] - 1], "Second")
        self.assertEqual(lines[ranges[2]["start_line"] - 1], "Last")

    def test_failed_assets_stay_in_denominator_metadata_only_not_acquired(self):
        archive = self.sources / "2609.00001v1"
        archive.mkdir()
        (archive / "source.tar").write_bytes(b"broken binary\0")
        meta = self.sources / "2609.00002v1"
        meta.mkdir()
        (meta / "metadata.md").write_text("# Metadata\n")
        rows, _, manifest = build_inventory(self.mirror, self.root)
        self.assertEqual(len(rows), 1)
        self.assertEqual(rows[0]["asset_status"], "archive_only_unreadable")
        self.assertEqual(len(manifest["not_acquired_directories"]), 1)

    def test_inventory_build_is_read_only_and_write_refuses_overwrite(self):
        self.paper("2609.00001v1")
        before = {p: p.read_bytes() for p in self.mirror.rglob("*") if p.is_file()}
        rows, history, manifest = build_inventory(self.mirror, self.root)
        after = {p: p.read_bytes() for p in self.mirror.rglob("*") if p.is_file()}
        self.assertEqual(before, after)
        output = self.root / "output"
        write_inventory(output, rows, history, manifest)
        with self.assertRaises(FileExistsError):
            write_inventory(output, rows, history, manifest)

    def test_effective_corrections_are_digest_bound_and_preserve_frozen_files(self):
        self.paper("2609.00001v1")
        rows, history, manifest = build_inventory(self.mirror, self.root)
        output = self.root / "output"
        write_inventory(output, rows, history, manifest)
        frozen = (output / "inventory.jsonl").read_bytes()
        correction = {"schema": "September2026InventoryCorrection-v1", "correction_id": "C001",
            "inventory_sha256": hashlib.sha256(frozen).hexdigest(),
            "paper_id": rows[0]["paper_id"], "base_id": rows[0]["base_id"],
            "patch": {"asset_status": "tex_partial_readable", "source_completeness": "partial_truncated_archive"}}
        (output / "inventory-corrections.jsonl").write_text(json.dumps(correction) + "\n")
        effective = load_effective_inventory(output / "inventory.jsonl")
        self.assertEqual(effective[0]["asset_status"], "tex_partial_readable")
        self.assertEqual(effective[0]["frozen_inventory_asset_status"], "tex_readable")
        self.assertEqual((output / "inventory.jsonl").read_bytes(), frozen)
        correction["inventory_sha256"] = "wrong"
        (output / "inventory-corrections.jsonl").write_text(json.dumps(correction) + "\n")
        with self.assertRaisesRegex(ValueError, "different frozen inventory"):
            load_effective_inventory(output / "inventory.jsonl")


if __name__ == "__main__":
    unittest.main()
