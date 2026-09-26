"""Fresh exact tests for paid-coordinate AC proposals; no search tuning."""
from copy import deepcopy
import unittest
from unittest.mock import patch

import theory264_ac_receiver as ac
import theory279_ac as old
import theory280_ac as new
import test_theory270_ac_independent as independent

DOMAINS = {}


def permutation_image(source):
    identity = tuple(range(5))
    x, y = (1, 0, 3, 2, 4), (0, 2, 4, 3, 1)
    multiply = lambda a, b: tuple(a[b[i]] for i in range(5))
    inv = lambda a: tuple(a.index(i) for i in range(5))
    values = {1: x, -1: inv(x), 2: y, -2: inv(y)}
    images = []
    for word in source:
        image = identity
        for a in word: image = multiply(image, values[a])
        images.append(image)
    closure, frontier = {identity}, [identity]
    while frontier:
        at = frontier.pop()
        for g in (x, y):
            value = multiply(at, g)
            if value not in closure:
                closure.add(value); frontier.append(value)
    return images, len(closure), x != identity


class ProposalTests(unittest.TestCase):
    def test_coordinates_and_all_native_transports(self):
        count = transports = 0
        samples = (ac.TARGET, ((1, 2, -1), (-2, 1, 2)), ((-2, 1, -2), (1, 1, 2)))
        for basis_path in new.coordinate_paths(3):
            beta, gamma = new.coordinates(basis_path)
            self.assertEqual(ac.replay(ac.TARGET, basis_path).target, beta)
            self.assertEqual(ac.replay(beta, tuple(ac.inverse_move(m, ac.ORDINARY) for m in reversed(basis_path))).target, ac.TARGET)
            count += 1
            for source in samples:
                lifted_source = tuple(new.substitute(w, beta) for w in source)
                for atom in range(14):
                    lifted, _ = new.lift_schedule((atom,), ("test",), beta, ())
                    expected = tuple(new.substitute(w, beta) for w in ac.apply(source, atom))
                    result = independent.independent_trace(lifted_source, lifted)
                    self.assertEqual(result["target"], expected)
                    transports += 1
        DOMAINS.update(coordinate_depth_three_witnesses=count, all_move_transport_cases=transports)

    def test_lifted_streaming_family(self):
        count = 0
        for basis_path in new.coordinate_paths(2):
            beta, _ = new.coordinates(basis_path)
            for a in (1, 2):
                b = 3-a
                for epsilon in (1, -1):
                    for row in (0, 1):
                        for sign in (1, -1):
                            helper = (b, epsilon*a, b)
                            active = (a, sign*b, -a)
                            small = (helper, active) if row == 0 else (active, helper)
                            source = tuple(new.substitute(w, beta) for w in small)
                            data = old.recognize(small)
                            coordinate_path, phases = new.streaming_schedule(small, data)
                            lifted, lifted_phases = new.lift_schedule(coordinate_path, phases, beta, basis_path)
                            proposal = {"selected": {"basis_path": basis_path, "native_path": lifted,
                                                      "predicted_exact_atoms": len(lifted)}}
                            result = new.execute(source, proposal, limits=ac.Limits(1000, 1000, 1000000))
                            self.assertEqual(result["status"], "found")
                            old.audit(source, result)
                            self.assertEqual(result["certificate"]["atomic_length"], len(lifted))
                            count += 1
        DOMAINS["signed_row_address_streaming_cases"] = count

    def test_new_guard_and_nontrivial_controls(self):
        source = ((1, 2, 1, 2, 2), (1, 2, 1, 2, 1, 2, 2))
        with self.assertRaises(ac.GuardError): old.recognize(source)
        proposed = new.propose(source)
        self.assertIsNotNone(proposed["selected"])
        result = new.execute(source, proposed)
        self.assertEqual(result["status"], "found")
        old.audit(source, result)
        nontrivial = ((1, 1, -2, -2, -2), (1, 1)+(2, -1)*5)
        source = (ac.free_reduce((2,)+nontrivial[0]+(-2,)), ac.inverse(nontrivial[1]))
        images, order, nonidentity = permutation_image(source)
        self.assertEqual(images, [tuple(range(5))]*2)
        self.assertEqual(order, 60)
        self.assertTrue(nonidentity)
        self.assertIsNone(new.propose(source)["selected"])
        self.assertIsNone(new.propose(((1, 1), (2, 2)))["selected"])
        DOMAINS["changed_nontrivial_control"] = {"source": source, "relator_images": images,
            "image_order": order, "nonidentity_generator": nonidentity}

    def test_hostile_inputs_forgery_and_costs(self):
        for source in (((True,), (2,)), ((3,), (2,)), ((1, -1), (2,)), ((1,),)):
            with self.assertRaises(ac.GuardError): new.propose(source)
        for bad in ((True,), (0,), [2]):
            with self.assertRaises(ac.GuardError): new.coordinates(bad)
        for value in (True, -1, 1.5):
            with self.assertRaises(ac.GuardError): new.run_arm(ac.TARGET, "Nielsen-stream", allowance=value)
        with self.assertRaises(ac.GuardError): new.run_arm(ac.TARGET, "cost-aware", target=((2,), (1,)))
        source = ((2,), (1,))
        proposal = new.propose(source)
        full = new.execute(source, proposal)
        c = full["certificate"]
        for key in ("native_path", "predicted_exact_atoms"):
            forged = deepcopy(proposal)
            forged["selected"][key] = () if key == "native_path" else -1
            with self.assertRaises(ac.GuardError): new.execute(source, forged)
        for limits in (ac.Limits(c["atomic_length"]-1, 96, 8192),
                       ac.Limits(96, c["peak_total_length"]-1, 8192),
                       ac.Limits(96, 96, c["work"]-1)):
            result = new.execute(source, proposal, limits=limits)
            self.assertEqual(result["status"], "bounded_stop")
            old.audit(source, result)
        result = new.execute(source, proposal, allowance=2*c["atomic_length"]-1)
        self.assertEqual(result["status"], "bounded_stop")
        old.audit(source, result)

    def test_policy_accounting_and_symbolic_no_native_calls(self):
        source = ((1, 2, 1, 2, 2), (1, 2, 1, 2, 1, 2, 2))
        with patch.object(ac, "apply", side_effect=AssertionError("native proposal precomputation")):
            proposal = new.propose(source)
        self.assertGreater(proposal["non_native"]["morphism_expanded_letters"], 0)
        for case in (source, ac.TARGET, ((1, 1), (2, 2))):
            with patch.object(ac, "apply", wraps=ac.apply) as counted:
                result = new.run_arm(case, "cost-aware", allowance=700)
            self.assertEqual(result["native_calls_total"], counted.call_count)
            self.assertLessEqual(counted.call_count, 700)
            new.audit_all(case, result)


if __name__ == "__main__":
    unittest.main()
