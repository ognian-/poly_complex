"""Actual byte-resolution and inherited native execution hostility tests."""
from copy import deepcopy
import hashlib
import importlib.util
import json
from pathlib import Path
import tempfile
import unittest
from unittest.mock import patch

import theory357_policy as policy


def sha(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


class OccurrenceResolutionTests(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.addCleanup(self.tmp.cleanup)
        self.root = Path(self.tmp.name)
        destination = self.root / policy.RESOLUTION_PATH
        destination.parent.mkdir(parents=True)
        (self.root / "AGENTS.md").write_text("current user policy\n")
        (self.root / "historical-policy.md").write_text("historical policy\n")
        (self.root / "mathematics.md").write_text("unchanged mathematical proof\n")
        old = sha(self.root / "historical-policy.md")
        manifest = {"pins": [{"path": "AGENTS.md", "sha256": old},
                             {"path": "mathematics.md", "sha256": sha(self.root / "mathematics.md")}]}
        (self.root / "runtime.json").write_text(json.dumps(manifest))
        packet = {"automatic_promotions": 0,
                  "historical_policy": {"logical_origin": "AGENTS.md", "expected_historical_sha256": old,
                                        "physical_snapshot": "historical-policy.md"},
                  "current_policy": {"path": "AGENTS.md", "sha256": sha(self.root / "AGENTS.md")},
                  "affected_runtime_manifests": [{"module": "fixture", "path": "runtime.json",
                                                  "sha256": sha(self.root / "runtime.json")}]}
        destination.write_text(json.dumps(packet))
        self.packet = packet
        self.expected = sha(destination)
        self.patcher = patch.object(policy, "RESOLUTION_SHA", self.expected)
        self.patcher.start()
        self.addCleanup(self.patcher.stop)

    def test_old_occurrence_reads_real_snapshot_and_current_policy_separately(self):
        result = policy.verify(root=self.root)
        self.assertEqual(result["source_occurrences_verified"], 2)
        row = policy.resolve_source_pin("AGENTS.md", self.packet["historical_policy"]["expected_historical_sha256"], root=self.root)
        self.assertEqual(row["physical_path"], "historical-policy.md")
        self.assertEqual(row["physical_sha256"], row["expected_sha256"])
        resolver = policy.SnapshotRoot(self.root)
        self.assertEqual((resolver / "AGENTS.md").read_text(), "historical policy\n")
        self.assertEqual((resolver / "mathematics.md").read_text(), "unchanged mathematical proof\n")
        self.assertEqual((self.root / "AGENTS.md").read_text(), "current user policy\n")

    def test_changed_mathematical_dependency_rejects(self):
        (self.root / "mathematics.md").write_text("changed proof\n")
        with self.assertRaisesRegex(ValueError, "inherited source occurrence"):
            policy.verify(root=self.root)

    def test_changed_snapshot_rejects(self):
        (self.root / "historical-policy.md").write_text("changed snapshot\n")
        with self.assertRaisesRegex(ValueError, "inherited source occurrence"):
            policy.verify(root=self.root)

    def test_changed_live_policy_rejects_instead_of_using_snapshot_as_current(self):
        (self.root / "AGENTS.md").write_text("changed current policy\n")
        with self.assertRaisesRegex(ValueError, "current campaign policy"):
            policy.verify(root=self.root)

    def test_changed_frozen_manifest_rejects(self):
        (self.root / "runtime.json").write_text("{}")
        with self.assertRaisesRegex(ValueError, "frozen runtime manifest"):
            policy.verify(root=self.root)

    def test_unreviewed_policy_version_and_receipt_drift_reject(self):
        with self.assertRaisesRegex(ValueError, "unreviewed historical policy"):
            policy.resolve_source_pin("AGENTS.md", "0" * 64, root=self.root)
        (self.root / policy.RESOLUTION_PATH).write_text("{}")
        with self.assertRaisesRegex(ValueError, "resolution receipt"):
            policy.verify(root=self.root)


@unittest.skipUnless(importlib.util.find_spec("sympy"), "installed repository SymPy interpreter required")
class InheritedNativeExecutionTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        cls.bridge = policy.DetachedServices()

    def test_detached313_service_executes_preserving_old_module_globals(self):
        import theory313_services as old
        original_root, original_verify, original_hash = old.ROOT, old.verify, old.file_sha
        packet = {"coefficient": "Q", "receiver": "coupled-three-state-integral-pencil", "frequency": "0"}
        fn = self.bridge.service("theory313_services", "spectral")
        result = fn(packet)
        self.assertEqual(result["status"], "constructed")
        self.assertEqual(result["boundary_one_integral_minimum"], 25)
        self.assertIs(old.ROOT, original_root)
        self.assertIs(old.verify, original_verify)
        self.assertIs(old.file_sha, original_hash)
        self.assertIs(fn.__globals__["file_sha"], original_hash)
        with self.assertRaises(ValueError):
            fn({**packet, "coefficient": "F2"})

    def test_detached356_activation_and_literal_checks_still_execute(self):
        import theory356_services as old
        from theory356_geometry import fixture
        original = old.verify
        self.bridge.service("theory356_services", "verify")()
        self.assertIs(old.verify, original)
        result = self.bridge.service("theory356_services", "geometry")(fixture("affine-cube-cover"))
        self.assertTrue(result["accepted"])
        self.assertEqual(result["analysis"]["result"]["finite_etale_degree"], 81)
        with self.assertRaises(ValueError):
            self.bridge.service("theory356_services", "geometry")({"coefficient": "Q", "pretend": True})

    def test_builder_preserves_full_inherited_registry_and_distinct_policy_pins(self):
        from theory303_probe import example_payloads
        from theory356_geometry import fixture
        given, _, target = example_payloads(("cube", "named-geometric-producer",
                                             "Theory356GeometricProducerInput",
                                             "Theory356GeometricProducerConstruction",
                                             fixture("affine-cube-cover")))
        engine = policy.engine(given)
        packet = policy._resolution()
        old = packet["historical_policy"]
        self.assertEqual(engine._pins["AGENTS.md"], packet["current_policy"]["sha256"])
        self.assertEqual(engine._pins[old["physical_snapshot"]], old["expected_historical_sha256"])
        self.assertGreater(len(engine._rules), 300)
        self.assertIn("finite-computation-component", engine._rules)
        self.assertIn("nonlinear-scroll-producer", engine._rules)
        self.assertEqual(engine._rules["forcing-covariance"].contract_id, "T344-inherited4D-chart-boundary-v1")
        engine._verify()
        outcome = engine.execute(engine.plan(target), goal=target, reviewer="Theory357 bridge regression",
                                 evidence="unchanged literal affine cube component", checker_budget=1)
        self.assertEqual(outcome["status"], "constructed")
        self.assertEqual(outcome["checker_calls"], 1)
        import theory342_pole as old_force
        from theory261_search import GuardError
        with self.assertRaisesRegex(GuardError, "no actual4D"):
            engine._rules["forcing-covariance"].fn([old_force.fixture("chart-isometry")])


if __name__ == "__main__":
    unittest.main()
