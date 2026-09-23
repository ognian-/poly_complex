"""Fast append-only publication and frozen-parent integrity checks."""
from hashlib import sha256
import json
from pathlib import Path
import unittest

from theory241_common import valid_digest


ROOT = Path(__file__).resolve().parents[1]


def load(path):
    return json.loads((ROOT / path).read_text())


def sha(path):
    return sha256((ROOT / path).read_bytes()).hexdigest()


class Theory253Publication(unittest.TestCase):
    def test_sealed_receipts_and_work_hashes(self):
        closure = load("theory253-closure-panel.json")
        work = load("theory253-work-manifest.json")
        halo = load("halo-deltas/theory253/manifest.json")
        self.assertTrue(all(valid_digest(row) for row in (closure, work, halo)))
        self.assertEqual(closure["failures"], 0)
        self.assertEqual(closure["passed"], closure["check_count"])
        self.assertEqual([r["work"] for r in work["records"]], list(range(38359, 38367)))
        self.assertTrue(all(sha(r["path"]) == r["sha256"] for r in work["records"]))
        self.assertTrue(all(sha(r["path"]) == r["sha256"] for r in halo["packets"]))
        self.assertEqual(halo["parent_manifest_sha256"], sha(halo["parent_manifest"]))

    def test_delta_bytes_and_parent_pins(self):
        atlas = load("atlas-deltas/theory253/atlas/manifest.json")
        grammar = load("atlas-deltas/theory253/grammar-manifest.json")
        coord = load("theory253-coordinate-delta.json")
        self.assertEqual(atlas["parent_manifest_sha256"], sha(atlas["parent_manifest"]))
        self.assertEqual(grammar["parent_manifest_sha256"], sha(grammar["parent_manifest"]))
        self.assertTrue(all(sha(row["path"]) == row["file_sha256"]
                            for row in atlas["deltas"].values()))
        self.assertEqual(grammar["delta_sha256"], sha(grammar["delta_path"]))
        self.assertEqual(coord["jsonl_sha256"], sha(coord["jsonl"]))
        self.assertEqual(coord["new_count"], 5)
        self.assertEqual(grammar["delta_length"], 6)

    def test_benchmark_no_change_hard_gates(self):
        benchmark = load("benchmark-clients/manifest-v31.json")
        old = load("benchmark-clients/manifest-v30.json")
        self.assertTrue(valid_digest(benchmark))
        self.assertEqual(benchmark["previous_manifest_digest"], old["digest"])
        self.assertEqual(benchmark["hard_discharge_count"], 0)
        self.assertEqual(benchmark["automatic_promotions"], 0)
        self.assertEqual(sum(len(load(r["path"])["hard_obligations"])
                             for r in benchmark["clients"]), 15)
        self.assertTrue(all(all(ob["status"] == "open"
                                for ob in load(r["path"])["hard_obligations"])
                            for r in benchmark["clients"]))


if __name__ == "__main__":
    unittest.main()
