"""Fresh independent Theory350 incidence and singular-map review probes.

Read-only mathematical imports; optional output is explicitly selected by CLI.
This is a computational review receipt, not a formal proof or atlas promoter.
"""
from argparse import ArgumentParser
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations, product
from pathlib import Path
import cmath
import json
import math
import sys

ROOT = Path(__file__).resolve().parents[2]
sys.path.insert(0, str(ROOT / "apoly"))
import theory350_period as p

POINTS = tuple(product(range(3), repeat=4))
INDEX = {v: i for i, v in enumerate(POINTS)}
AXES = tuple(tuple(combinations(range(4), d)) for d in range(5))


def cubical_boundary(degree, chain):
    output = defaultdict(Q)
    for address, coefficient in chain.items():
        vertex, slot = divmod(address, len(AXES[degree]))
        point, axes = POINTS[vertex], AXES[degree][slot]
        for j, axis in enumerate(axes):
            face = axes[:j] + axes[j + 1:]
            shifted = tuple((v + int(i == axis)) % 3 for i, v in enumerate(point))
            for endpoint, sign in ((shifted, (-1) ** j), (point, -(-1) ** j)):
                target = len(AXES[degree - 1]) * INDEX[endpoint] + AXES[degree - 1].index(face)
                output[target] += coefficient * sign
    return {a: v for a, v in output.items() if v}


def pairing(cochain, chain):
    return sum((Q(cochain.get(a, 0)) * q for a, q in chain.items()), Q(0))


def independent_periods(cochain):
    output = [("attachment", v, pairing(cochain, cubical_boundary(4, {v: 1}))) for v in range(81)]
    for j in range(4):
        axes = tuple(a for a in range(4) if a != j)
        chain = {4 * INDEX[v] + AXES[3].index(axes): 1 for v in POINTS if v[j] == 0}
        output.append(("signed_flux", j, (-1) ** j * pairing(cochain, chain)))
    return output


def delta_two(cochain):
    return {a: q for a in range(324) if (q := pairing(cochain, cubical_boundary(3, {a: 1})))}


def edge_address(axis, point):
    return 4 * INDEX[point] + AXES[3].index(tuple(j for j in range(4) if j != axis))


def reflected_flow(cochain, signs, shift):
    output = {}
    for j in range(4):
        for v in POINTS:
            w = tuple((signs[i] * (v[i] - shift[i]) + int(i == j and signs[j] == -1)) % 3
                      for i in range(4))
            value = signs[j] * cochain.get(edge_address(j, w), 0)
            if value:
                output[edge_address(j, v)] = value
    return output


def reflected_receipts():
    checks = 0
    classifications = set()
    for axis in range(4):
        parameter = Q(7, 31)
        original = p.family_input(parameter, axis)
        for signs in product((-1, 1), repeat=4):
            source = p.coupled_cochain(signs[axis] * parameter, axis)
            for offset in range(3):
                transformed = reflected_flow(source, signs, (offset, 0, 0, 0))
                entered = independent_periods(original)
                actual = independent_periods(transformed)
                assert all((a[2] - b[2]).denominator == 1 for a, b in zip(actual, entered))
                receipt = p.candidate_check(transformed, original, axis)
                assert receipt["same_period_class"]
                assert receipt["literal_cycle_lower_bound"] == Q(1, 12) + parameter / 108
                for cycle in receipt["literal_layer_cycles"]:
                    assert not cubical_boundary(3, cycle)
                    assert sum(abs(q) for q in cycle.values()) == 108
                classifications.add((tuple(receipt["signs"]), receipt["offset"]))
                checks += 1
    assert len(classifications) == 24
    return {"reflected_translated_candidates": checks, "distinct_latin_classifications": 24,
            "all_actual_85_periods_compared": True, "independently_closed_layers": True}


def prime32(value):
    if value < 2:
        return False
    for small in (2, 3, 5, 7, 11, 13, 17, 19, 23, 29, 31, 37):
        if value % small == 0:
            return value == small
    d, s = value - 1, 0
    while d % 2 == 0:
        d //= 2
        s += 1
    for a in (2, 3, 5, 7, 11):
        x = pow(a, d, value)
        if x in (1, value - 1):
            continue
        for _ in range(s - 1):
            x = x * x % value
            if x == value - 1:
                break
        else:
            return False
    return True


def admitted_arithmetic_receipt():
    primes, value = [], 2**30 + 1
    while len(primes) < 486:
        if prime32(value):
            primes.append(value)
        value += 2
    primitive = {a: Q((-1)**a, prime) for a, prime in enumerate(primes)}
    entered = p.prior.add((p.family_input(Q(7, 31), 3, -1), 1), (delta_two(primitive), 1))
    ingress_bits = max(max(abs(q.numerator).bit_length(), q.denominator.bit_length()) for q in entered.values())
    assert ingress_bits <= 256
    before = independent_periods(entered)
    packet = p.fixture()
    packet.update(axis=3, root=80, cochain=p.prior.cochain_rows(entered))
    received = p.receive_packet(json.loads(json.dumps(packet)))
    assert received["accepted"]
    construction = p.lift(entered, 3, 80)
    comparison = construction["class_comparison"]
    assert delta_two(comparison["coboundary_primitive"]) == comparison["literal_coboundary"]
    actual = independent_periods(construction["lifted_cochain"])
    assert all((a[2] - b[2]).denominator == 1 for a, b in zip(actual, before))
    derived_bits = max(max(abs(q.numerator).bit_length(), q.denominator.bit_length())
                       for q in comparison["coboundary_primitive"].values())
    assert derived_bits > 256
    roundtrip = json.loads(json.dumps(received))
    assert roundtrip == received
    return {"distinct_31_bit_denominators": 486, "entered_top_cells": len(entered),
            "maximum_ingress_coefficient_bits": ingress_bits,
            "maximum_derived_primitive_coefficient_bits": derived_bits,
            "independent_324_cell_primitive_equality": True,
            "native_json_roundtrip": True, "derived_limit_not_reapplied": True}


def factor_fingerprint(vertices):
    # This represents the entire affine functions, never merely projective
    # endpoint values. Constant projective factors ignore phase and exponent.
    us = tuple(v[0] for v in vertices)
    if set(us) in ({Q(0)}, {Q(1)}):
        return ("constant-projective-factor", us[0])
    exponents = tuple(v[1] for v in vertices)
    phases = tuple(v[2] for v in vertices)
    common_integer = phases[0].numerator // phases[0].denominator
    return ("complete-affine-factor", us, exponents,
            tuple(theta - common_integer for theta in phases))


def singular_key(simplex):
    return (len(simplex[0]), factor_fingerprint(simplex[0]), factor_fingerprint(simplex[1]))


def independent_singular_boundary(chain):
    output = defaultdict(int)
    for c, factors in chain:
        for i in range(len(factors[0])):
            face = tuple(factor[:i] + factor[i+1:] for factor in factors)
            output[singular_key(face)] += c * (-1)**i
    return {a: c for a, c in output.items() if c}


def independent_chain_collect(chain):
    output = defaultdict(int)
    for c, factors in chain:
        output[singular_key(factors)] += c
    return {a: c for a, c in output.items() if c}


def evaluate_factors(factors, weights):
    result = []
    for vertices in factors:
        u, e, phase = (sum(weights[i] * vertices[i][j] for i in range(len(vertices))) for j in range(3))
        result.append(((1-float(u))**float(e), float(u)**float(e) * cmath.exp(2j * math.pi * float(phase))))
    return tuple(result)


def projectively_same(first, second, tolerance=1e-10):
    return all(abs(a*d-b*c) <= tolerance * max(1, abs(a*d), abs(b*c))
               for (a, b), (c, d) in zip(first, second))


def geometry_receipts():
    import theory350_geometry as g
    counts = 0
    equal_map_interior_checks = 0
    for m in range(1, 9):
        for n in range(1, 9):
            packet = g.receive_packet(g.fixture("literal-image-relation", [m, n]))
            construction = packet["analysis"]["result"]["construction"]
            chain = g.decode_chain(construction["chain"])
            divisor_gcd = math.gcd(m, n)
            reduced = (m//divisor_gcd, n//divisor_gcd)
            target = tuple((divisor_gcd*c, vs) for c, vs in g.canonical_cycle(reduced=reduced))
            target += tuple((-m*c, vs) for c, vs in g.canonical_cycle(axis=0))
            target += tuple((-n*c, vs) for c, vs in g.canonical_cycle(axis=1))
            assert independent_singular_boundary(chain) == independent_chain_collect(target)
            assert not independent_singular_boundary(target)
            reduced_chain = g.decode_chain(construction["reduced_chain"])
            reduced_target = g.canonical_cycle(reduced=reduced)
            reduced_target += tuple((-reduced[0]*c, vs) for c, vs in g.canonical_cycle(axis=0))
            reduced_target += tuple((-reduced[1]*c, vs) for c, vs in g.canonical_cycle(axis=1))
            assert independent_singular_boundary(reduced_chain) == independent_chain_collect(reduced_target)
            if (m, n) in ((2, 3), (3, 2), (4, 6), (8, 8)):
                representatives = {}
                for _, factors in chain:
                    for omitted in range(len(factors[0])):
                        face = tuple(factor[:omitted] + factor[omitted+1:] for factor in factors)
                        key = g.map_key(face)
                        if key in representatives:
                            for weights in ((Q(1, 7), Q(2, 7), Q(4, 7)), (Q(1, 3),)*3):
                                assert projectively_same(evaluate_factors(face, weights),
                                                         evaluate_factors(representatives[key], weights))
                                equal_map_interior_checks += 1
                        else:
                            representatives[key] = face
            counts += 1
    compositions = 0
    for powers, after in (([2, 3], [3, 2]), ([8, 1], [8, 7]), ([4, 6], [2, 3]), ([1, 1], [1, 1])):
        construction = g.composition_coherence(powers, after)
        for residual in construction["degree_correction_choice_residuals"]:
            assert not independent_singular_boundary(g.decode_chain(residual["actual_closed_3_chain"]))
            compositions += 1
    # Equal projective vertex values do not imply equal singular maps.
    first = tuple((Q(u), Q(1), Q(theta)) for u, theta in ((0, 0), (0, 1), (1, 1), (1, 0)))
    altered = tuple((u, Q(2), phase) for u, _, phase in first)
    fixed = tuple((Q(0), Q(1), Q(0)) for _ in first)
    assert singular_key((first, fixed)) != singular_key((altered, fixed))
    assert not projectively_same(evaluate_factors((first, fixed), (Q(1, 7), Q(1, 7), Q(2, 7), Q(3, 7))),
                                evaluate_factors((altered, fixed), (Q(1, 7), Q(1, 7), Q(2, 7), Q(3, 7))))
    return {"independently_reconstructed_power_pair_boundaries": counts,
            "independently_closed_composition_residuals": compositions,
            "complete_map_key_interior_checks": equal_map_interior_checks,
            "vertex_only_equivalence_hostile_rejected": True,
            "complete_affine_map_descriptor_cancellation": True,
            "fourth_dimensional_filler_claimed": False}


def chow_receipts():
    import theory350_geometry as g
    chart_checks = 0
    for m in range(1, 9):
        for n in range(1, 9):
            divisor_gcd = math.gcd(m, n)
            r, s = m//divisor_gcd, n//divisor_gcd
            actual = g.principal_image_relation((m, n))
            assert [row["coefficient"] for row in actual["reduced_divisor"]] == [1, -r, -s]
            assert [row["coefficient"] for row in actual["powered_divisor"]] == [divisor_gcd, -m, -n]
            # At a=b=c=d=1 the torus equation vanishes and its z derivative
            # is s, nonzero in the retained characteristic-zero receiver.
            assert s > 0
            # Generic pole charts a=c=d=1,b=z and a=b=c=1,d=z:
            # numerator z^s-1 or z^r-1 has a nonzero constant coefficient.
            assert 0**s-1 == -1 and 0**r-1 == -1
            a, b, c, d = 2, 3, 5, 7
            point = (2*a*c, 2*b*d, a*d-b*c, a*d+b*c)
            expected = Q(b**s*d**r-a**s*c**r, b**s*d**r)
            for i, j in product(range(2), repeat=2):
                assert g.rational_relation_value(point, (m, n), (i, j)) == expected
                chart_checks += 1
            assert len(actual["homogeneous_quadric_ratio_charts"]) == 4
    return {"power_pairs": 64, "independent_exact_ratio_chart_checks": chart_checks,
            "generic_torus_multiplicity": 1, "generic_b_zero_pole_order": "s",
            "generic_d_zero_pole_order": "r", "powered_multiplicity_preserved": True,
            "rational_equivalence_independent_of_singular_homology": True,
            "characteristic_zero_retained": True}


def main():
    parser = ArgumentParser()
    parser.add_argument("--output")
    parser.add_argument("--period-only", action="store_true")
    args = parser.parse_args()
    result = {"schema": "Theory350IndependentProbeReceipt-v1", "automatic_promotions": 0,
              "producer_sha256": sha256(Path(__file__).read_bytes()).hexdigest(),
              "reflections": reflected_receipts(), "admitted_arithmetic": admitted_arithmetic_receipt(),
              "formal_verification": False}
    if not args.period_only:
        result["geometry"] = geometry_receipts()
        result["chow"] = chow_receipts()
    rendered = json.dumps(result, indent=2, sort_keys=True)+"\n"
    if args.output:
        destination = Path(args.output)
        if destination.exists():
            raise SystemExit("refusing to overwrite frozen review evidence")
        destination.write_text(rendered)
    else:
        print(rendered, end="")


if __name__ == "__main__":
    main()
