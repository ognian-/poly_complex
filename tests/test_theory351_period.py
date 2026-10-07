"""Independent cubical incidence, branch and hostile checks for Theory351."""
from copy import deepcopy
from fractions import Fraction as Q
from itertools import combinations, product
import json
import unittest

import theory351_period as n

POINTS = tuple(product(range(3), repeat=4))
INDEX = {v: i for i, v in enumerate(POINTS)}
AXES = tuple(tuple(combinations(range(4), degree)) for degree in range(5))


def boundary(degree, chain):
    result = {}
    for address, coefficient in chain.items():
        origin, slot = divmod(address, len(AXES[degree]))
        point, axes = POINTS[origin], AXES[degree][slot]
        for i, axis in enumerate(axes):
            face = axes[:i] + axes[i + 1:]
            shifted = tuple((v + int(j == axis)) % 3 for j, v in enumerate(point))
            for endpoint, sign in ((shifted, (-1) ** i), (point, -(-1) ** i)):
                target = len(AXES[degree - 1]) * INDEX[endpoint] + AXES[degree - 1].index(face)
                result[target] = result.get(target, 0) + sign * coefficient
    return {a: q for a, q in result.items() if q}


def pair(cochain, chain):
    return sum((cochain.get(a, 0) * q for a, q in chain.items()), Q(0))


def periods(cochain):
    result = {("attachment", v): pair(cochain, boundary(4, {v: 1})) for v in range(81)}
    for missing in range(4):
        axes = tuple(a for a in range(4) if a != missing)
        result[("torus", axes)] = sum((cochain.get(4 * INDEX[v] + AXES[3].index(axes), 0)
                                      for v in POINTS if v[missing] == 0), Q(0))
    return result


def delta2(cochain):
    return {a: q for a in range(324) if (q := pair(cochain, boundary(3, {a: 1})))}


def mod1(q):
    return q - q.numerator // q.denominator


def distance_to_integer(q):
    p = mod1(q)
    return min(p, 1 - p)


def primes31(count):
    """Independent deterministic Miller-Rabin for these32-bit test denominators."""
    def is_prime(value):
        d, power = value - 1, 0
        while not d % 2:
            d //= 2
            power += 1
        for base in (2, 3, 5, 7, 11):
            z = pow(base, d, value)
            if z in (1, value - 1):
                continue
            for _ in range(power - 1):
                z = z * z % value
                if z == value - 1:
                    break
            else:
                return False
        return True
    values, candidate = [], (1 << 30) + 1
    while len(values) < count:
        if is_prime(candidate):
            values.append(candidate)
        candidate += 2
    return values


class FourFluxLatinDistance(unittest.TestCase):
    def test_branch_lemma_including_all_integer_shift_counts(self):
        # Probe rational corners/interiors of the branch regions.  These are
        # stress checks; the continuous exact theorem is the written lemma.
        samples = ((Q(-1, 2),) * 4, (Q(2, 5),) * 4,
                   (Q(3, 10),) * 3 + (Q(1, 100),),
                   (Q(1, 2), Q(0), Q(0), Q(0)),
                   (Q(-2, 5), Q(2, 5), Q(1, 4), Q(-1, 4)),
                   (Q(7, 31), Q(-2, 17), Q(5, 23), Q(11, 47)))
        counts = set()
        for fluxes in samples:
            for tail in product((-1, 1), repeat=3):
                signs = (1,) + tail
                receipt = n.phase_branches(fluxes, signs)
                representatives = receipt["chosen_signed_flux_representatives"]
                total = sum(representatives, Q(0))
                counts.add(receipt["total_integer_shift"])
                self.assertEqual(abs(total), distance_to_integer(sum((s * q for s, q in zip(signs, fluxes)), Q(0))))
                self.assertTrue(all(mod1(u - s * q) == 0 for u, s, q in zip(representatives, signs, fluxes)))
                self.assertTrue(all(abs(12 * u - 2 * total) <= 9 + abs(total) for u in representatives))
        self.assertEqual(counts, {-2, -1, 0, 1, 2})

    def test_wrapped_minimum_really_requires_a_branch(self):
        fluxes = (Q(3, 10), Q(3, 10), Q(3, 10), Q(1, 100))
        chosen, _ = n.select_branch(fluxes)
        self.assertEqual(abs(chosen["combined_centered_phase"]), Q(9, 100))
        self.assertEqual(sum(chosen["centered_signed_phases"], Q(0)), Q(91, 100))
        self.assertEqual(chosen["coordinate_integer_shifts"], (-1, 0, 0, 0))
        self.assertEqual(chosen["chosen_signed_flux_representatives"], (Q(-7, 10), Q(3, 10), Q(3, 10), Q(1, 100)))
        # Restricting every coordinate representative to its centered branch
        # gives a strictly worse combined absolute sum for this actual class.
        unwrapped = min(abs(sum((s * q for s, q in zip(signs, fluxes)), Q(0)))
                        for signs in product((-1, 1), repeat=4))
        self.assertEqual(unwrapped, Q(29, 100))
        self.assertGreater(unwrapped, abs(chosen["combined_centered_phase"]))

    def test_actual_reflected_incidence_and_four_torus_fluxes(self):
        fluxes = (Q(7, 31), Q(-2, 17), Q(5, 23), Q(11, 47))
        for tail in product((-1, 1), repeat=3):
            signs = (1,) + tail
            branch = n.phase_branches(fluxes, signs)
            for offset in range(3):
                output = n.coupled_cochain(branch["chosen_signed_flux_representatives"], signs, offset=offset)
                actual = periods(output)
                self.assertTrue(all(mod1(actual[("attachment", v)]) == Q(1, 3) for v in range(81)))
                for j in range(4):
                    axes = tuple(a for a in range(4) if a != j)
                    self.assertEqual((-1) ** j * actual[("torus", axes)],
                                     signs[j] * branch["chosen_signed_flux_representatives"][j])
                for c, expected in enumerate((9 + branch["combined_centered_phase"],
                                              -9 + branch["combined_centered_phase"],
                                              branch["combined_centered_phase"])):
                    cycle = n.previous.layer_cycle(signs, c, offset)
                    self.assertEqual(boundary(3, cycle), {})
                    self.assertEqual(sum(map(abs, cycle.values())), 108)
                    self.assertEqual(pair(output, cycle), expected)

    def test_sharp_family_full_integral_comparison_and_negation(self):
        for fluxes, polarity in (((Q(3, 10),) * 3 + (Q(1, 100),), 1),
                                 ((Q(1, 2), Q(0), Q(0), Q(0)), -1),
                                 ((Q(1, 2),) * 4, 1)):
            entered = n.family_input(fluxes, polarity)
            result = n.lift(entered, root=80)
            output, comparison = result["lifted_cochain"], result["class_comparison"]
            expected = Q(1, 12) + min(distance_to_integer(sum((s * q for s, q in zip(signs, fluxes)), Q(0)))
                                     for signs in product((-1, 1), repeat=4)) / 108
            self.assertEqual(max(map(abs, output.values())), expected)
            self.assertEqual(result["actual_norm"], expected)
            before, after = periods(entered), periods(output)
            self.assertTrue(all((after[k] - before[k]).denominator == 1 for k in before))
            self.assertEqual(before, comparison["input_periods"])
            self.assertEqual(after, comparison["output_periods"])
            self.assertEqual(delta2(comparison["coboundary_primitive"]), comparison["literal_coboundary"])
            self.assertEqual(periods(comparison["integral_period_cochain"]), comparison["integral_period_difference"])
            self.assertTrue(all(type(q) is int for q in comparison["integral_period_cochain"].values()))
            self.assertEqual(comparison["original_attachment_defect"], comparison["repaired_attachment_defect"])
            probe = n.candidate_check(output, entered)
            self.assertEqual(probe["literal_cycle_lower_bound"], expected)
            self.assertEqual(result["retained_four_cells"], 0)
            self.assertFalse(result["full_rank84_optimum_claimed"])

    def test_arbitrary_entered_coefficients_and_uncapped_derived_arithmetic(self):
        base = n.family_input((Q(7, 31), Q(-2, 17), Q(5, 23), Q(11, 47)))
        primitive = {a: Q((-1) ** a, p) for a, p in enumerate(primes31(486))}
        shifted = n.prior.add((base, 1), (delta2(primitive), 1), ({0: 3, 223: -11}, 1))
        self.assertEqual(len(shifted), 324)
        self.assertLessEqual(max(max(abs(q.numerator).bit_length(), q.denominator.bit_length())
                                 for q in shifted.values()), 256)
        result = n.lift(shifted, root=37)
        self.assertEqual(result["lifted_cochain"], n.lift(base)["lifted_cochain"])
        comparison = result["class_comparison"]
        self.assertEqual(delta2(comparison["coboundary_primitive"]), comparison["literal_coboundary"])
        self.assertGreater(max(q.denominator.bit_length() for q in comparison["coboundary_primitive"].values()), 256)
        packet = n.fixture()
        packet["cochain"] = n.prior.cochain_rows(shifted)
        native = n.receive_packet(json.loads(json.dumps(packet)))
        self.assertEqual(json.loads(json.dumps(native)), native)
        self.assertTrue(native["accepted"])
        self.assertEqual(native["analysis"]["result"]["output_sort"], n.OUTPUT_SORT)

    def test_wrong_class_and_scope_hostiles(self):
        entered = n.family_input()
        result = n.lift(entered)
        wrong_class = dict(result["lifted_cochain"])
        wrong_class[0] = wrong_class.get(0, 0) + Q(1, 7)
        self.assertFalse(n.candidate_check(wrong_class, entered)["same_period_class"])
        self.assertFalse(n.candidate_check(entered, entered)["below_adjacent_negative_threshold"])
        packet = n.fixture()
        bad_packets = []
        for field, value in (("receiver", n.old.COMPLETED), ("root", True), ("root", 81),
                             ("schema", "wrong"), ("mode", "wrong")):
            bad = deepcopy(packet)
            bad[field] = value
            bad_packets.append(bad)
        for value in (True, 0.1, "1/7"):
            bad = deepcopy(packet)
            bad["cochain"][0][1] = value
            bad_packets.append(bad)
        bad = deepcopy(packet)
        bad["cochain"].append(deepcopy(bad["cochain"][0]))
        bad_packets.append(bad)
        for bad in bad_packets:
            with self.assertRaises(ValueError):
                n.receive_packet(bad)
        with self.assertRaises(ValueError):
            n.lift(n.prior.radial_class()["cochain"])
        with self.assertRaises(ValueError):
            n.phase_branches((True, 0, 0, 0))
        with self.assertRaises(ValueError):
            n.coupled_cochain((Q(4, 5), Q(-4, 5), 0, 0))
        self.assertEqual(result["automatic_promotions"], 0)


if __name__ == "__main__":
    unittest.main()
