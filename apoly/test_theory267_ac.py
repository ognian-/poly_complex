from __future__ import annotations

from dataclasses import asdict
import json
from pathlib import Path
import sys
import unittest

import theory264_ac_receiver as ac
import theory266_ac_acquisition as aq
import theory267_ac_inputs as inputs
import theory267_ac_masks as masks
import theory267_ac_search as search
import theory267_ac_graph as graph

ROOT = Path(__file__).resolve().parents[1]
sys.dont_write_bytecode = True
sys.path.insert(0, str(ROOT.parent / "Andrews-Curtis/competition/tools"))
from verifier import core, stable_core


def mask_conformance():
    rank_two = graph.states_at_cap(3)
    fixtures = list(rank_two)
    for rank in range(9):
        fixtures += [tuple((g,) for g in range(1, rank + 1)),
                     tuple((-g,) for g in range(1, rank + 1)),
                     tuple(() for _ in range(rank))]
        if rank >= 2:
            fixtures.append(((1,), (1, 2)) + tuple((g,) for g in range(3, rank + 1)))
    fixtures = tuple(dict.fromkeys(fixtures))
    allowed_count = rejected_count = 0
    for state in fixtures:
        mask, costs = masks.legal_mask(state)
        assert costs.charge == 3 * sum(map(len, state)) + 257
        for move, allowed in enumerate(mask):
            target, reason = stable_core.apply_move(state, move)
            assert allowed == (reason is None)
            try:
                local = ac.apply(state, move, ac.STABLE)
            except ac.GuardError:
                assert not allowed
                rejected_count += 1
            else:
                assert allowed and local == target
                allowed_count += 1
    for state in rank_two:
        mask, costs = masks.legal_mask(state, ac.ORDINARY)
        assert all(mask) and len(mask) == 14
        for move in range(14):
            assert ac.apply(state, move) == core.apply_move(state, move)
    return {"stable_states": len(fixtures), "stable_move_checks": len(fixtures) * 257,
            "legal": allowed_count, "illegal": rejected_count,
            "ordinary_states": len(rank_two), "ordinary_move_checks": len(rank_two) * 14,
            "independent_sibling_conformance": True}


class Theory267AC(unittest.TestCase):
    def test_freeze(self):
        frozen = json.loads((ROOT / "theory267-ac-freeze.json").read_text())
        self.assertEqual(frozen, json.loads(json.dumps(inputs.build_freeze())))
        old = json.loads((ROOT / "theory266-ac-freeze.json").read_text())
        def states(rows):
            return {tuple(tuple(w) for w in row["source"]) for row in rows}
        self.assertFalse(states(frozen["cases"]) & states(old["cases"]))

    def test_exact_mask_domains_independent_apply(self):
        result = mask_conformance()
        self.assertGreater(result["stable_move_checks"], 55000)

    def test_mask_is_not_cost_pruning_and_hostiles(self):
        state = ((1,), (2,))
        mask, _ = masks.legal_mask(state)
        self.assertTrue(mask[14])
        with self.assertRaises(ac.GuardError):
            ac.replay(state, (14,), spec=ac.STABLE, limits=ac.Limits(0, 2, 2))
        self.assertTrue(masks.legal_mask(((), ()))[0][0])  # legal no-op
        self.assertFalse(masks.legal_mask(((-1,), (2,)))[0][15])
        self.assertFalse(masks.legal_mask(((1,), (1, 2)))[0][15])
        self.assertEqual(sum(masks.legal_mask(())[0]), 1)
        for state in (((True,), (2,)), ((3,), (2,)), ((1, -1), (2,)), [[1], [2]]):
            with self.assertRaises(ac.GuardError):
                masks.legal_mask(state)

    def test_metered_acquisition_same_witness_and_costs(self):
        freeze = inputs.build_freeze()
        for item in freeze["cases"] + freeze["controls"]:
            state = item["source"]
            ledger = search.Ledger(4096, 100000)
            packet = search.acquire_charged(state, ledger)
            self.assertEqual(asdict(packet), asdict(aq.acquire(state)))
            self.assertEqual(ledger.named, sum(v for k, v in asdict(packet.costs).items()
                                               if k != "peak_projected_word_length"))
        ledger = search.Ledger(10, 1)
        with self.assertRaises(search.Exhausted):
            search.acquire_charged(((1,), (2,)), ledger)
        self.assertLessEqual(ledger.named, 1)

    def test_charged_search_and_native_baseline_equivalence(self):
        state = ((1, 2), (2,))
        raw = search.run(state, arm="raw", budget=2048, named_budget=100000)
        inherited = ac.search(state, (), spec=ac.STABLE, budget=2048, limits=ac.Limits(300, 180, 20000), ordering="length")
        self.assertEqual(raw["certificate"], asdict(inherited.certificate))
        self.assertEqual(raw["ledger"]["native_probes"], inherited.atomic_probes)
        self.assertEqual(tuple(raw["proof_arcs"]), inherited.proof_arcs)
        for arm in ("raw", "masked", "exposing"):
            result = search.run(state, arm=arm)
            self.assertEqual(result["status"], "found")
            self.assertLessEqual(result["ledger"]["native_probes"], 4096)
            self.assertLessEqual(result["ledger"]["named_charge"], 16384)
            if arm != "raw":
                self.assertEqual(result["rejected"], 0)
        for arm in ("raw", "masked", "exposing"):
            result = search.run(state, arm=arm, budget=0)
            self.assertEqual(result["status"], "bounded_stop")
            self.assertEqual(result["ledger"]["native_probes"], 0)

    def test_coherence(self):
        result = graph.coherence()
        self.assertEqual(result["finite_rank_two_checks"], 10850)
        self.assertFalse(result["critical_overlap"]["commutes"])
        overlap = result["critical_overlap"]
        for moves, trace in ((overlap["left_moves"], overlap["left_trace"]),
                             (overlap["right_moves"], overlap["right_trace"]),
                             (overlap["repaired_right_moves"], overlap["repaired_trace"])):
            state = tuple(tuple(w) for w in overlap["source"])
            for m, expected in zip(moves, trace[1:]):
                state = core.apply_move(state, m)
                self.assertEqual(state, expected)

    def test_prefix_state_cap_counts_acquisition_at_leaves(self):
        state = ((1, 1, -2, -2, -2), (1, 1) + (2, -1) * 5)
        result = search.run(state, arm="exposing", prefix_depth=0, prefix_states=1)
        self.assertEqual(len(result["acquisition_attempts"]), 1)
        self.assertEqual(result["exposure_visited"], 1)
        self.assertEqual(result["ledger"]["native_probes"], 0)
        result = search.run(state, arm="exposing", prefix_states=2)
        self.assertEqual(len(result["acquisition_attempts"]), 2)

    def test_compile_native_and_combined_prefix_caps(self):
        packet = aq.acquire(((1, 2), (2,)))
        ledger = search.Ledger(2, 10000)
        result = search.compile_charged(packet, ledger, ac.Limits(300, 180, 20000), (0, 3))
        self.assertEqual(result["status"], "bounded_stop")
        self.assertEqual(ledger.native, 2)
        self.assertEqual(ac.replay(packet.source, result["moves"], spec=ac.STABLE).target, result["state"])
        ledger = search.Ledger(100, 10000)
        result = search.compile_charged(packet, ledger, ac.Limits(1, 180, 20000), (1, 6))
        self.assertEqual(result["status"], "bounded_stop")
        self.assertEqual(ledger.native, 0)

    def test_graph_and_exact_fold(self):
        result = graph.graph_pilot()
        self.assertEqual((result["laplacian"]["vertices"], result["laplacian"]["edges"]), (217, 348))
        self.assertEqual(result["laplacian"]["kernel_dimension"], 28)
        self.assertEqual(len(result["fold"]["orbits"]), 111)
        self.assertEqual(result["rayleigh"]["quotient"], "2866/841")
        for i, j, move in result["native_arcs_including_loops"]:
            self.assertEqual(core.apply_move(result["vertices"][i], move), result["vertices"][j])


if __name__ == "__main__":
    unittest.main()
