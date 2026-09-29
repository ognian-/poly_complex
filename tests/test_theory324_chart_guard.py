"""Finite real-driver fixtures; all tampering is confined to copied code trees."""
import hashlib
import json
import os
from pathlib import Path
import shutil
import subprocess
import sys
import tempfile
import textwrap
import unittest


ROOT = Path(__file__).resolve().parents[1]
COLLECTIONS = ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")


def fixture(root):
    rows = {key: [] for key in COLLECTIONS}
    rows["nodes"] = [
        {"id": "node-q", "name": "rational chain", "features": ["chain"],
         "fiber": {"coefficient": "Q"}},
        {"id": "node-f2", "name": "finite chain", "features": ["chain"],
         "fiber": {"coefficient": "F2"}},
    ]
    base = root / "fixture-base.json"
    base.write_text(json.dumps(rows))
    deltas = {}
    for collection in COLLECTIONS:
        relative = "fixture-" + collection + ".jsonl"
        (root / relative).write_bytes(b"")
        deltas[collection] = {"path": relative, "record_count": 0,
                              "file_sha256": hashlib.sha256(b"").hexdigest()}
    manifest = {
        "parent": base.name,
        "parent_file_sha256": hashlib.sha256(base.read_bytes()).hexdigest(),
        "deltas": deltas,
        "collections": {key: {"delta_length": 0} for key in COLLECTIONS},
        "top_level_overlay": {"global_counts": {key: len(rows[key]) for key in COLLECTIONS}},
    }
    (root / "fixture-manifest.json").write_text(json.dumps(manifest))


class ChartCodeGuardTests(unittest.TestCase):
    def setUp(self):
        temporary = tempfile.TemporaryDirectory()
        self.addCleanup(temporary.cleanup)
        self.root = Path(temporary.name)
        manifest = "theory324-chart-code-pins-v1.json"
        pins = json.loads((ROOT / manifest).read_text())["code_pins"]
        for relative in (*pins, manifest, "apoly/theory324_chart_guard.py"):
            destination = self.root / relative
            destination.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(ROOT / relative, destination)
        fixture(self.root)

    def execute(self, source):
        prelude = """
            import hashlib
            import json
            from pathlib import Path
            import sqlite3
            import unittest
            from unittest.mock import patch
            import theory324_chart_guard as guard
            root = Path.cwd()
            check = unittest.TestCase()
            request = {"name": "finite-chart", "required_tokens": ["chain"],
                       "axes": {"coefficient": "Q"}, "hops": 0,
                       "beam_width": 8, "mask_labels": False}
            def run(**kwargs):
                return guard.run_chart(request, root=root, manifest="fixture-manifest.json",
                                       cache_dir=root / "managed-cache", **kwargs)
        """
        environment = dict(os.environ, PYTHONPATH=str(self.root / "apoly"),
                           PYTHONDONTWRITEBYTECODE="1")
        answer = subprocess.run([sys.executable, "-c", textwrap.dedent(prelude) + textwrap.dedent(source)],
                                cwd=self.root, env=environment, capture_output=True, text=True,
                                timeout=20)
        self.assertEqual(answer.returncode, 0, answer.stdout + answer.stderr)
        return answer.stdout

    def test_literal_manifest_anchor_and_complete_expected_pins(self):
        self.execute("""
            receipt = guard.verify_code_closure()
            check.assertEqual(receipt["automatic_promotions"], 0)
            check.assertEqual(receipt["code_paths"], 11)
            expected = guard._load_expected_pins()
            with check.assertRaises(TypeError):
                expected["apoly/atlas_search_driver_v3.py"] = "0" * 64
            with check.assertRaises(TypeError):
                guard.verify_code_closure(expected_manifest_sha256="0" * 64)
        """)

    def test_each_changed_dependency_is_rejected_before_chart_construction(self):
        self.execute("""
            from theory323_source_index import ManagedChartDriver
            pins = dict(guard._load_expected_pins())
            for relative in pins:
                path = root / relative
                original = path.read_bytes()
                try:
                    path.write_bytes(original + b"\\n# hostile changed code\\n")
                    with patch.object(ManagedChartDriver, "__init__",
                                      side_effect=AssertionError("construction reached")):
                        with check.assertRaisesRegex(guard.ChartCodeIntegrityError,
                                                     "code source changed"):
                            run()
                finally:
                    path.write_bytes(original)
            check.assertFalse((root / "managed-cache").exists())
        """)

    def test_recomputed_self_asserted_manifest_and_stale_manifest_are_rejected(self):
        self.execute("""
            path = root / guard._PIN_MANIFEST
            original = path.read_bytes()
            data = json.loads(original)
            dependency = root / "apoly/atlas_search_driver_v3.py"
            dependency.write_bytes(dependency.read_bytes() + b"\\n# changed\\n")
            data["code_pins"]["apoly/atlas_search_driver_v3.py"] = hashlib.sha256(dependency.read_bytes()).hexdigest()
            path.write_text(json.dumps(data))
            with check.assertRaisesRegex(guard.ChartCodeIntegrityError, "expected-pin manifest mismatch"):
                run()
            path.write_bytes(original + b"\\n")
            with check.assertRaisesRegex(guard.ChartCodeIntegrityError, "expected-pin manifest mismatch"):
                run()
        """)

    def test_missing_dependency_and_missing_manifest_fail_closed(self):
        self.execute("""
            dependency = root / "apoly/theory323_cache.py"
            original = dependency.read_bytes()
            dependency.unlink()
            with check.assertRaisesRegex(guard.ChartCodeIntegrityError, "missing or unreadable"):
                run()
            dependency.write_bytes(original)
            (root / guard._PIN_MANIFEST).unlink()
            with check.assertRaisesRegex(guard.ChartCodeIntegrityError, "missing or unreadable"):
                run()
            check.assertFalse((root / "managed-cache").exists())
        """)

    def test_wrong_import_origin_is_rejected(self):
        self.execute("""
            import sys
            from types import SimpleNamespace
            sys.modules["atlas_search_driver_v3"] = SimpleNamespace(__file__="/unreviewed/v3.py")
            with check.assertRaisesRegex(guard.ChartCodeIntegrityError, "unpinned location"):
                run()
        """)

    def test_finite_real_managed_chart_preserves_result_and_strict_coefficient_guard(self):
        self.execute("""
            from theory323_search import validate_chart
            from theory323_source_index import ManagedChartDriver
            first = run()
            check.assertEqual(first["promotion"], "forbidden-to-driver")
            check.assertEqual([row["ids"] for row in first["strict"]], [["node-q"]])
            check.assertIn(["node-f2"], [row["ids"] for row in first["rejected"]])
            driver = ManagedChartDriver(root, "fixture-manifest.json", cache_dir=root / "managed-cache")
            try:
                check.assertTrue(driver.atlas.cache_reused)
                check.assertEqual(first, driver.run(validate_chart(request)))
                report = driver.atlas.cache_report()
                check.assertEqual(report["max_snapshots"], 3)
                check.assertEqual(report["max_bytes"], 2 * 1024 ** 3)
            finally:
                driver.close()
            check.assertEqual(first, run())
        """)

    def test_actual_default_remains_managed_and_no_legacy_constructor_runs(self):
        self.execute("""
            import theory323_cache
            from federated_atlas import FederatedAtlas
            from persistent_federated_atlas import PersistentFederatedAtlas
            default = root / "default-managed-cache"
            with patch.object(theory323_cache, "DEFAULT_CACHE_ROOT", default), \
                 patch.object(FederatedAtlas, "__init__", side_effect=AssertionError("legacy memory builder")), \
                 patch.object(PersistentFederatedAtlas, "__init__", side_effect=AssertionError("legacy persistent builder")):
                result = guard.run_chart(request, root=root, manifest="fixture-manifest.json")
            check.assertEqual(result["driver"], "common-atlas-search/v3")
            owner = json.loads((default / ".owner.json").read_text())
            check.assertEqual(owner["max_bytes"], 2 * 1024 ** 3)
            check.assertEqual(owner["max_snapshots"], 3)
            check.assertEqual(len(list(default.glob("*/index.sqlite"))), 1)
        """)

    def test_current_cli_chart_routes_through_guard_without_native_backend(self):
        self.execute("""
            from contextlib import redirect_stderr, redirect_stdout
            import io
            import theory323_cache
            from theory324_search import main
            (root / "apoly/theory323_live_search_current.py").write_text(
                "raise AssertionError('chart imported native backend')\\n")
            config = {"backend": "theory323_live_search_current", "data": {
                "atlas": "fixture-manifest.json", "grammar": "fixture-base.json",
                "coordinates": "fixture-base.json", "registry": "fixture-base.json"}}
            (root / "config.json").write_text(json.dumps(config))
            (root / "query.json").write_text(json.dumps(request))
            arguments = ["--config", str(root / "config.json"), "chart", "--request", str(root / "query.json")]
            output, errors = io.StringIO(), io.StringIO()
            with patch.object(theory323_cache, "DEFAULT_CACHE_ROOT", root / "cli-managed-cache"), \
                 redirect_stdout(output), redirect_stderr(errors):
                check.assertEqual(main(arguments), 0)
            result = json.loads(output.getvalue())
            check.assertEqual(result["automatic_promotions"], 0)
            check.assertFalse(result["atlas_mutated"])
            check.assertEqual(result["result"]["driver"], "common-atlas-search/v3")
            check.assertEqual(result["result"]["promotion"], "forbidden-to-driver")
            dependency = root / "apoly/theory323_source_index.py"
            dependency.write_bytes(dependency.read_bytes() + b"\\n# changed CLI dependency\\n")
            with redirect_stdout(io.StringIO()), redirect_stderr(errors):
                check.assertEqual(main(arguments), 2)
            check.assertIn("code source changed", errors.getvalue())
        """)

    def test_changed_code_during_real_run_is_rejected_and_connection_closed(self):
        self.execute("""
            from theory323_source_index import ManagedChartDriver
            original_run = ManagedChartDriver.run
            captured = []
            def mutate(driver, query):
                result = original_run(driver, query)
                captured.append(driver.atlas.connection)
                path = root / "apoly/atlas_search_driver_v3.py"
                path.write_bytes(path.read_bytes() + b"\\n# changed during execution\\n")
                return result
            with patch.object(ManagedChartDriver, "run", mutate):
                with check.assertRaisesRegex(guard.ChartCodeIntegrityError, "code source changed"):
                    run()
            with check.assertRaises(sqlite3.ProgrammingError):
                captured[0].execute("SELECT 1")
        """)

    def test_changed_cli_routing_during_close_is_rejected(self):
        self.execute("""
            from theory323_source_index import ManagedChartDriver
            original_close = ManagedChartDriver.close
            def mutate(driver):
                original_close(driver)
                path = root / "apoly/theory324_search.py"
                path.write_bytes(path.read_bytes() + b"\\n# changed CLI routing\\n")
            with patch.object(ManagedChartDriver, "close", mutate):
                with check.assertRaisesRegex(guard.ChartCodeIntegrityError, "theory324_search.py"):
                    run()
        """)

    def test_manifest_changed_during_run_rejected_even_if_result_exists(self):
        self.execute("""
            from theory323_source_index import ManagedChartDriver
            original_run = ManagedChartDriver.run
            def mutate(driver, query):
                result = original_run(driver, query)
                path = root / guard._PIN_MANIFEST
                path.write_bytes(path.read_bytes() + b"\\n")
                return result
            with patch.object(ManagedChartDriver, "run", mutate):
                with check.assertRaisesRegex(guard.ChartCodeIntegrityError, "expected-pin manifest mismatch"):
                    run()
        """)

    def test_missing_canonical_source_rejected_on_cold_and_cached_paths(self):
        self.execute("""
            source = root / "fixture-nodes.jsonl"
            source.unlink()
            with check.assertRaises(OSError):
                run()
            source.write_bytes(b"")
            run()
            source.unlink()
            with check.assertRaises(OSError):
                run()
        """)

    def test_canonical_source_change_during_run_rejected_and_connection_closed(self):
        self.execute("""
            from theory323_source_index import ManagedChartDriver
            original_run = ManagedChartDriver.run
            captured = []
            def mutate(driver, query):
                result = original_run(driver, query)
                captured.append(driver.atlas.connection)
                path = root / "fixture-base.json"
                path.write_bytes(path.read_bytes() + b"\\n")
                return result
            with patch.object(ManagedChartDriver, "run", mutate):
                with check.assertRaisesRegex(ValueError, "pinned atlas source changed"):
                    run()
            with check.assertRaises(sqlite3.ProgrammingError):
                captured[0].execute("SELECT 1")
        """)

    def test_finite_query_controls_reject_hard_relaxation_nonfinite_and_boolean_budgets(self):
        self.execute("""
            cases = ({"relaxable_axes": ["authority"]}, {"beam_width": float("nan")},
                     {"beam_width": True}, {"max_inputs": 5}, {"horn_first": 1})
            for change in cases:
                original = dict(request)
                request.update(change)
                with check.assertRaises(ValueError):
                    run()
                request.clear()
                request.update(original)
            check.assertFalse((root / "managed-cache").exists())
        """)


if __name__ == "__main__":
    unittest.main()
