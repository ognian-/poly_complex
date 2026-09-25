"""Receiver-local tests; the sibling oracle is optional and read-only."""
from dataclasses import replace
import itertools
import json
from pathlib import Path
import sys
import unittest

if __package__:
    from . import theory264_ac_receiver as ac
    from . import theory264_ac_geometry as geometry
else:
    import theory264_ac_receiver as ac
    import theory264_ac_geometry as geometry

ROOT = Path(__file__).resolve().parents[1]
SIBLING = ROOT.parent / "Andrews-Curtis"


class ExactKernelTests(unittest.TestCase):
    def test_geometric_calibrations(self):
        packet = geometry.packet()
        self.assertEqual(packet["theta_same_rotations"]["faces"], 1)
        self.assertEqual(packet["theta_opposite_rotations"]["faces"], 3)
        self.assertEqual(packet["disk_wedge"]["triangle_boundary_words"], ((-1,), (-2,)))

    def test_reduction(self):
        for length in range(5):
            for raw in itertools.product((1, -1, 2, -2), repeat=length):
                word = ac.free_reduce(raw)
                self.assertEqual(ac.free_reduce(word), word)
                self.assertEqual(ac.free_reduce(word + ac.inverse(word)), ())
        for raw in ((0,), (True,), (1.0,)):
            with self.assertRaises(ac.GuardError):
                ac.free_reduce(raw)

    def test_all_ordinary_inverses_and_fox(self):
        states = [ac.TARGET, ((1, 2, -1), (-2, 1, 2)),
                  ((1, 2, -1, -2), (1, 1, 2)), ((), (2,))]
        for state in states:
            for move_id in range(14):
                target = ac.apply(state, move_id)
                self.assertEqual(ac.apply(target, ac.inverse_move(move_id)), state)
                self.assertTrue(ac.fox_transport(state, move_id)["exact"])

    def test_stable_fox_and_legality(self):
        for rank in range(9):
            state = tuple((i + 1,) for i in range(rank))
            for move_id in range(257):
                try:
                    target = ac.apply(state, move_id, ac.STABLE)
                except ac.GuardError:
                    continue
                ac.validate_state(target, ac.STABLE)
                self.assertTrue(ac.fox_transport(state, move_id, ac.STABLE)["exact"])
        # A relator position and its singleton generator need not have the same index.
        self.assertEqual(ac.apply(((2,), (1,), (3,)), 15, ac.STABLE), ((1,), (2,)))
        for state, move_id in [(((1,), (1, 2)), 15), (((-1,), (2,)), 15),
                               (((1, 2, -1), (2,)), 15), ((), 15)]:
            with self.assertRaises(ac.GuardError):
                ac.apply(state, move_id, ac.STABLE)
        with self.assertRaises(ac.GuardError):
            ac.apply(ac.TARGET, 14, ac.ORDINARY)
        stable = ac.replay(ac.TARGET, (16, 15), spec=ac.STABLE, target=())
        self.assertEqual(stable.atomic_length, 2)

    def test_exact_target_and_bad_input(self):
        cyclic = ((2, 1, -2), (2,))
        for state in (cyclic, ((2,), (1,))):
            with self.assertRaises(ac.GuardError):
                ac.replay(state, (), target=ac.TARGET)
        for move in (True, -1, 14, 1.0, "0"):
            with self.assertRaises(ac.GuardError):
                ac.apply(ac.TARGET, move)
        for state in (((3,), (2,)), ((1, -1), (2,)), ((True,), (2,))):
            with self.assertRaises(ac.GuardError):
                ac.replay(state, ())

    def test_cost_and_composition(self):
        left = ac.replay(ac.TARGET, (2, 8))
        right = ac.replay(left.target, (9, 3), target=ac.TARGET)
        total = ac.compose(left, right)
        self.assertEqual(total.atomic_length, 4)
        self.assertEqual(total.work, left.work + right.work - sum(map(len, left.target)))
        self.assertEqual(ac.reverse(left).target, ac.TARGET)
        for changed in (replace(left, atomic_length=0), replace(left, work=0),
                        replace(left, target=ac.TARGET), replace(left, states_digest="fake")):
            with self.assertRaises(ac.GuardError):
                ac.check_certificate(changed)
        one = ac.replay(ac.TARGET, (0,))
        with self.assertRaises(ac.GuardError):
            ac.check_certificate(replace(one, atomic_length=True))
        for limit in (ac.Limits(1, 100, 100), ac.Limits(10, 2, 100), ac.Limits(10, 100, 2)):
            with self.assertRaises(ac.GuardError):
                ac.check_certificate(left, limit)
        with self.assertRaises(ac.GuardError):
            ac.replay(ac.TARGET, (), limits=ac.Limits(0, 1, 1))

    def test_representative_lifts(self):
        x = ((2, 1, -2), (2,))
        x_lift = ac.replay(x, (9,), target=ac.TARGET)
        y = ((-1,), (2,))
        y_lift = ac.replay(y, (0,), target=ac.TARGET)
        middle = ac.replay(ac.TARGET, ())
        lifted = ac.lifted_edge(x_lift, middle, y_lift)
        self.assertEqual(lifted.source, x)
        self.assertEqual(lifted.target, y)
        self.assertEqual(lifted.moves, (9, 0))
        with self.assertRaises(ac.GuardError):
            ac.lifted_edge(replace(x_lift, moves=()), middle, y_lift)
        with self.assertRaises(ac.GuardError):
            ac.lifted_edge(ac.replay(((2,), (1,)), ()), middle, y_lift)

    def test_search_budget_and_macro(self):
        source = ac.replay(ac.TARGET, (2, 8)).target
        macro = ac.replay(source, (9, 3), target=ac.TARGET)
        found = ac.search(source, budget=20, macros=(macro,), ordering="length")
        self.assertEqual(found.status, "found")
        self.assertEqual(found.certificate.moves, (9, 3))
        self.assertGreaterEqual(found.atomic_probes, 2)
        stop = ac.search(source, budget=1, macros=(macro,))
        self.assertEqual(stop.status, "bounded_stop")
        self.assertEqual(stop.atomic_probes, 1)
        self.assertEqual(stop.macro_edges_completed, 0)
        forged = replace(macro, atomic_length=0)
        rejected = ac.search(source, budget=2, macros=(forged,))
        self.assertEqual(rejected.status, "bounded_stop")
        self.assertEqual(rejected.rejected, 1)
        self.assertEqual(rejected.macro_edges_completed, 0)


@unittest.skipUnless(SIBLING.exists(), "optional read-only sibling oracle unavailable")
class SiblingConformanceTests(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        sys.dont_write_bytecode = True  # importing sibling must not create __pycache__ there
        sys.path.insert(0, str(SIBLING / "competition" / "tools"))
        from verifier import core, stable_core
        cls.core, cls.stable_core = core, stable_core

    def test_every_frozen_move_and_reason(self):
        states = [ac.TARGET, ((1, 2, -1), (-2, 1, 2)), ((), (1, 2))]
        for state in states:
            for move in range(14):
                self.assertEqual(ac.apply(state, move), self.core.apply_move(state, move))
        for rank in range(9):
            state = tuple((i + 1,) for i in range(rank))
            for move in range(257):
                expected, reason = self.stable_core.apply_move(state, move)
                if reason is not None:
                    with self.assertRaisesRegex(ac.GuardError, reason):
                        ac.apply(state, move, ac.STABLE)
                else:
                    self.assertEqual(ac.apply(state, move, ac.STABLE), expected)

    def test_published_training_certificates(self):
        paths = (("training_424.json", ac.ORDINARY), ("stable_training_424.json", ac.STABLE))
        for filename, spec in paths:
            dataset = json.loads((SIBLING / "competition" / "examples" / filename).read_text())
            for row in dataset["instances"]:
                state = tuple(tuple(word) for word in row["initial_relators"])
                target = tuple(tuple(word) for word in row["target_relators"])
                receipt = ac.replay(state, row["moves"], spec=spec, target=target)
                self.assertEqual(receipt.atomic_length, row["length"])
                self.assertEqual(receipt.peak_total_length, row["peak_total_relator_length"])
                self.assertEqual(receipt.work, row["work"])


if __name__ == "__main__":
    unittest.main()
