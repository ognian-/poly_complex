#!/usr/bin/env python3
"""Live bounded service adapters preserve their distinct authority scopes."""
import unittest

from mechanism_runtime import run_round
from mechanism_services import meta_grammar_adapter, sketch_adapter, spectral_finite_adapter
from test_mechanism_discovery import state


class ServiceTests(unittest.TestCase):
    def test_finite_spectral_is_not_native_infinite_spectrum(self):
        s = state()
        s["objects"] = {
            "a": {"sort": "FiniteTraceSpectrum", "category": "carrier",
                  "data": {"atoms": [["1/6", "0"], ["1/3", "1"], ["1/2", "4"]]}},
            "b": {"sort": "FiniteTraceSpectrum", "category": "carrier",
                  "data": {"atoms": [["1/6", "0"], ["5/6", "2"]]}},
        }
        s["relations"] = [["coarse_equal", "a", "b"]]
        out = run_round(s, [spectral_finite_adapter("finite-source")], round_id="finite")
        self.assertTrue(out["portfolio"][0]["first_moment_separates"])
        self.assertTrue(out["portfolio"][0]["coarse_equal"])
        self.assertEqual(out["reports"][0]["authority"], "bounded-finite-check")
        self.assertEqual(out["state"]["objects"], s["objects"])

    def test_sketch_partial_and_meta_macro_are_distinct(self):
        s = state()
        s["derivations"] = [
            {"context": "A", "actions": ["fold", "retain-fibre"]},
            {"context": "B", "actions": ["fold", "retain-fibre"]},
        ]
        sketch = sketch_adapter("sketch-source", lambda _: {
            "candidates": [], "partials": [{"reason": "hole-budget", "holes": 5}],
            "rejections": [], "spent": {"calls": 1}})
        out = run_round(s, [sketch, meta_grammar_adapter("grammar-source")],
                        round_id="macro")
        self.assertEqual(len(out["reports"][0]["partials"]), 1)
        self.assertEqual(out["portfolio"][0]["lineage"], "meta-grammar")
        self.assertIn("unproved", out["portfolio"][0]["authority"])


if __name__ == "__main__":
    unittest.main()
