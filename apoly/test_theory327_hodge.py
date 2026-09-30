"""Independent tensor expansion through arity eight, and actual-cut hostiles."""
from collections import defaultdict
from copy import deepcopy
from fractions import Fraction as Q
from itertools import product
import unittest

import theory327_hodge as h


def independent_b(word):
    # Deliberately separate direct expansion; no calls to companion b/core functions.
    degrees = {"e": 0, "c0": 1, "ci": 1, "v": 2}
    multiplication = {("e", "e"): "e", ("c0", "e"): "c0", ("ci", "e"): "ci",
                      ("e", "v"): "v", ("v", "e"): "v"}
    out = defaultdict(int)
    for i, a in enumerate(word):
        prefix = sum(degrees[x]-1 for x in word[:i])
        if a == "e":
            for c in ("c0", "ci"):
                out[word[:i]+(c,)+word[i+1:]] += (-1)**(prefix % 2+1)
        if i+1 < len(word) and (a, word[i+1]) in multiplication:
            target = multiplication[a, word[i+1]]
            out[word[:i]+(target,)+word[i+2:]] += (-1)**((prefix+degrees[a]) % 2)
    return {key: value for key, value in out.items() if value}


def independent_r(word):
    degrees = {"e": 0, "c0": 1, "ci": 1, "v": 2}
    out = defaultdict(int)
    for length in range(1, len(word)+1):
        tail = word[-length:]
        if tail == ("c0",)*length or tail == ("ci",)*length:
            endpoint = 1 if tail[0] == "c0" else -1
            prefix = word[:-length]
            power = sum(degrees[x]-1 for x in prefix)+length
            out[prefix+("v",)] += endpoint*((-1)**(power % 2))
    return {key: value for key, value in out.items() if value}


def independent_compose(vector, fun):
    out = defaultdict(int)
    for word, coefficient in vector.items():
        for target, value in fun(word).items():
            out[target] += coefficient*value
    return {key: value for key, value in out.items() if value}


class Relative327(unittest.TestCase):
    def test_bar_differential_squared_independently(self):
        for n in range(1, 6):
            for word in product(("e", "c0", "ci", "v"), repeat=n):
                self.assertFalse(independent_compose(independent_b(word), independent_b), word)

    def test_independent_all_words_through_arity_eight(self):
        checked = 0
        for n in range(1, 9):
            for word in product(("e", "c0", "ci", "v"), repeat=n):
                checked += 1
                b, r = independent_b(word), independent_r(word)
                self.assertEqual(b, h.bar_differential(word), word)
                self.assertEqual(r, h.bar_log(word), word)
                br = independent_compose(r, independent_b)
                rb = independent_compose(b, independent_r)
                residual = defaultdict(int, br)
                for target, value in rb.items():
                    residual[target] += value
                self.assertFalse({k: v for k, v in residual.items() if v}, word)
                self.assertFalse(independent_compose(r, independent_r), word)
        self.assertEqual(checked, sum(4**n for n in range(1, 9)))

    def test_comodule_filtrations_symmetry_and_finite_Tate(self):
        out = h.all_arity_checks(8)
        self.assertTrue(out["left_comodule_identity"])
        self.assertTrue(out["F_DecW_preserved"])
        self.assertTrue(out["finite_Tate_commutes"])
        self.assertFalse(out["inherited_W_preserved"])
        self.assertFalse(out["singular_Betti_comparison_supplied"])

    def test_first_and_next_coherences_and_new_gauge(self):
        self.assertEqual(h.log_core(("c0", "c0")), {("v",): 1})
        self.assertEqual(h.log_core(("ci", "ci")), {("v",): -1})
        self.assertEqual(h.log_core(("c0",)*3), {("v",): -1})
        self.assertEqual(h.log_core(("ci",)*3), {("v",): 1})
        for parameter in (Q(-3), Q(-1), Q(-1, 2), Q(0), Q(2, 7)):
            tensor = h.next_core(parameter)
            for slot in range(3):
                for a, b in product(("c0", "ci"), repeat=2):
                    marginal = 0
                    for c in ("c0", "ci"):
                        word = list((a, b)); word.insert(slot, c)
                        marginal += tensor[tuple(word)]
                    expected = -1 if a == b == "c0" else 1 if a == b == "ci" else 0
                    self.assertEqual(marginal, expected)
            for word, value in tensor.items():
                self.assertEqual(tensor[h.swap_word(word)], -value)
        self.assertTrue(all(value == 0 for word, value in h.next_core(-1).items()
                            if len(set(word)) > 1))
        self.assertTrue(any(value != 0 for word, value in h.next_core(0).items()
                            if len(set(word)) > 1))

    def test_old_W_obstruction_and_nonuniform_amplitude(self):
        self.assertEqual(h.bar_differential(("e", "c0")),
                         {("c0", "c0"): -1, ("ci", "c0"): -1})
        self.assertEqual(h.log_core(("c0", "c0")), {("v",): 1})
        self.assertEqual(2*h.W["c0"]+1, -1)
        self.assertEqual(h.W["v"], 0)
        for n in range(2, 9):
            self.assertEqual(h.W["v"]-(n*h.W["c0"]+1), n-1)

    def test_missing_next_core_is_a_real_failure(self):
        # Removing r3 while keeping r1,r2 leaves the next actual boundary nonzero.
        word = ("e", "c0", "c0")
        def truncated(w):
            out = {}
            for length in range(1, min(2, len(w))+1):
                tail, prefix = w[-length:], w[:-length]
                if tail == ("c0",)*length or tail == ("ci",)*length:
                    endpoint = 1 if tail[0] == "c0" else -1
                    power = sum(h.DEG[x]-1 for x in prefix)+length
                    out[prefix+("v",)] = endpoint*((-1)**(power % 2))
            return out
        residual = defaultdict(int, independent_compose(truncated(word), independent_b))
        for target, value in independent_compose(independent_b(word), truncated).items():
            residual[target] += value
        self.assertEqual({k: v for k, v in residual.items() if v}, {("v",): -1})
        # r3(de,c0,c0) has the opposite core +v and supplies the cancellation.
        self.assertEqual(h.log_core(("c0",)*3), {("v",): -1})


class Cut327(unittest.TestCase):
    def test_actual_cut_resolved_exceptional_chart_and_attachments(self):
        for s in (Q(-1), Q(-3, 4), Q(-1, 2), Q(0), Q(1, 2), Q(3, 4), Q(1)):
            z_imag, r, eps = h.exceptional_cut(s)
            self.assertEqual(-z_imag*z_imag+r*r-eps*eps, 0)
        self.assertEqual(h.exceptional_cut(-1), (Q(-2), Q(2), Q(0)))
        self.assertEqual(h.exceptional_cut(1), (Q(2), Q(2), Q(0)))
        # Actual prelimit conic equation in r=x+1; no fitted path.
        for eps, s in product((Q(-1, 16), Q(-1, 32), Q(1, 16)),
                              (Q(-1), Q(-1, 2), Q(0), Q(1, 2), Q(1))):
            a = eps-1
            r = eps*(1+s*s)/(s*s+a)
            z_imag = -s*(a*a-1)/(s*s+a)
            self.assertEqual(-z_imag*z_imag+r*r-eps*eps-eps*r*r+eps*eps*r, 0)

    def test_graph_specialization_is_chain_map_and_primitive(self):
        for chain in product(range(-1, 2), repeat=4):
            boundary = h.graph_boundary(chain)
            mapped_boundary = [boundary[0], sum(boundary[1:])]
            self.assertEqual(mapped_boundary, h.graph_boundary([chain[0], chain[3]]))
        for m in (-7, -1, 0, 1, 7):
            out = h.cut_obstruction(m)
            self.assertEqual(out["integral_winding"], m)
            self.assertEqual(out["local_membrane_obstructed"], m != 0)
            self.assertTrue(out["ambient_K3_membrane_exists"])
            self.assertFalse(out["regular_regulator_data_produced"])
        # One edge reversed destroys the graph cycle; constant cycle iff all entries equal.
        self.assertNotEqual(h.graph_boundary([1, -1, 1, 1]), [0]*4)
        for chain in product(range(-2, 3), repeat=4):
            self.assertEqual(h.graph_boundary(chain) == [0]*4, len(set(chain)) == 1)

    def test_strict_packets_preserve_missing_producers(self):
        for mode in ("cut", "relative"):
            packet = h.fixture(mode)
            if mode == "relative": packet["max_arity"] = 3
            saved = deepcopy(packet)
            out = h.receive_packet(packet)
            self.assertTrue(out["accepted"])
            self.assertFalse(out["analysis"]["standing_hard_gate_discharged"])
            self.assertEqual(packet, saved)
            for key, value in (("promote", True), ("regular_germ", [1, 2, 3]),
                               ("regulator_bound", 4), ("ambient_membrane", "asserted")):
                self.assertFalse(h.receive_packet({**packet, key: value})["accepted"])
        for bad in ({**h.fixture("relative"), "filtration": "inherited W"},
                    {**h.fixture("cut"), "membrane_scope": "local evaluated membrane"},
                    {**h.fixture("cut"), "multiplicity": True},
                    {**h.fixture("relative"), "max_arity": 9}):
            self.assertFalse(h.receive_packet(bad)["accepted"])


if __name__ == "__main__":
    unittest.main()
