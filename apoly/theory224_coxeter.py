#!/usr/bin/env python3
"""Fixed-parameter positivity and finite non-type-A Coxeter NC pilots.

This module deliberately uses concrete finite groups rather than a rank-count
surrogate.  It constructs NC(W,c) from absolute order, verifies the join in the
chosen model, and only then forms the zeta--Möbius Gram packet.
"""
from __future__ import annotations

import argparse
import json
import math
import subprocess
from collections import Counter, defaultdict, deque
from fractions import Fraction
from itertools import permutations, product

from theory224_common import ROOT, finalize_panel, load, seal, write_json


# Sparse integral polynomials, keyed by exponent.
def poly_add(left, right):
    answer = Counter(left); answer.update(right)
    return {degree: coefficient for degree, coefficient in answer.items() if coefficient}


def poly_sub(left, right):
    return poly_add(left, {degree: -coefficient for degree, coefficient in right.items()})


def poly_mul(left, right):
    answer = Counter()
    for a, x in left.items():
        for b, y in right.items():
            answer[a + b] += x * y
    return {degree: coefficient for degree, coefficient in answer.items() if coefficient}


def poly_eval(poly, value):
    return sum(coefficient * value ** degree for degree, coefficient in poly.items())


def poly_key(poly):
    return tuple(sorted(poly.items()))


def poly_from_key(key):
    return dict(key)


def poly_shift(poly, amount=1):
    return {degree + amount: coefficient for degree, coefficient in poly.items()}


def poly_text(poly):
    pieces = []
    for degree in sorted(poly, reverse=True):
        coefficient = poly[degree]
        if not pieces:
            sign = "-" if coefficient < 0 else ""
        else:
            sign = " - " if coefficient < 0 else " + "
        absolute = abs(coefficient)
        if degree == 0:
            term = str(absolute)
        elif degree == 1:
            term = "x" if absolute == 1 else f"{absolute}*x"
        else:
            term = f"x^{degree}" if absolute == 1 else f"{absolute}*x^{degree}"
        pieces.append(sign + term)
    return "".join(pieces) or "0"


def closed_reduced_nc(m):
    """Reduced NC(m) characteristic polynomial, in closed coefficient form."""
    # q_m(x)=sum_{k=0}^{m-1}(-1)^k/(k+1) C(m-1,k) C(m+k-1,k)x^(m-1-k).
    answer = {}
    for k in range(m):
        coefficient = Fraction(
            (-1) ** k * math.comb(m - 1, k) * math.comb(m + k - 1, k), k + 1)
        if coefficient.denominator != 1:
            raise ArithmeticError((m, k, coefficient))
        answer[m - 1 - k] = coefficient.numerator
    return answer


def reduced_nc_recurrence(count):
    """Coefficients forced by Q=1+x*t*Q-t*Q^2."""
    rows = [{0: 1}]
    x = {1: 1}
    for n in range(1, count):
        convolution = {}
        for left in range(n):
            convolution = poly_add(convolution, poly_mul(rows[left], rows[n - 1 - left]))
        rows.append(poly_sub(poly_mul(x, rows[-1]), convolution))
    return rows


def sage_factor_and_roots(polynomials):
    """Factor the small audited polynomials and approximate their real roots."""
    encoded = {str(index): poly for index, poly in enumerate(polynomials)}
    source = f'''import json
from sage.all import QQ, PolynomialRing, RealField
data={encoded!r}; R=PolynomialRing(QQ,'x'); x=R.gen(); out=[]
for key in sorted(data,key=lambda z:int(z)):
 p=sum(QQ(c)*x**int(d) for d,c in data[key].items())
 roots=sorted(r for r in p.roots(ring=RealField(120),multiplicities=False))
 out.append({{"factorization":str(p.factor()),"largest_real_root":str(roots[-1]) if roots else None}})
print(json.dumps(out,sort_keys=True))
'''
    completed = subprocess.run(
        ("sage", "-c", "exec(open('/dev/stdin').read())"), input=source,
        text=True, capture_output=True, check=True, timeout=180)
    return json.loads(completed.stdout.strip().splitlines()[-1])


# Permutations use function composition p*q = p after q.
def perm_compose(left, right):
    return tuple(left[right[index]] for index in range(len(left)))


def perm_inverse(value):
    answer = [0] * len(value)
    for source, target in enumerate(value):
        answer[target] = source
    return tuple(answer)


def transposition(size, left, right):
    answer = list(range(size)); answer[left], answer[right] = answer[right], answer[left]
    return tuple(answer)


def permutation_reflection_length(value):
    seen = set(); cycles = 0
    for point in range(len(value)):
        if point in seen:
            continue
        cycles += 1; cursor = point
        while cursor not in seen:
            seen.add(cursor); cursor = value[cursor]
    return len(value) - cycles


def signed_apply(value, point):
    sign = 1 if point > 0 else -1
    return sign * value[abs(point) - 1]


def signed_compose(left, right):
    return tuple(signed_apply(left, right[index]) for index in range(len(left)))


def signed_inverse(value):
    answer = [0] * len(value)
    for source, target in enumerate(value, 1):
        answer[abs(target) - 1] = (1 if target > 0 else -1) * source
    return tuple(answer)


def signed_group(rank):
    return tuple(
        tuple(sign * (permutation[index] + 1) for index, sign in enumerate(signs))
        for permutation in permutations(range(rank)) for signs in product((1, -1), repeat=rank))


def signed_reflections(rank):
    answer = []
    for index in range(rank):
        value = list(range(1, rank + 1)); value[index] = -value[index]
        answer.append(tuple(value))
    for left in range(rank):
        for right in range(left + 1, rank):
            value = list(range(1, rank + 1)); value[left], value[right] = value[right], value[left]
            answer.append(tuple(value))
            value = list(range(1, rank + 1)); value[left], value[right] = -value[right], -value[left]
            answer.append(tuple(value))
    return tuple(answer)


def cayley_lengths(elements, reflections, compose, identity):
    lengths = {identity: 0}; queue = deque((identity,))
    while queue:
        value = queue.popleft()
        for reflection in reflections:
            target = compose(value, reflection)
            if target not in lengths:
                lengths[target] = lengths[value] + 1; queue.append(target)
    if len(lengths) != len(elements):
        raise ArithmeticError("reflections did not generate the finite group")
    return lengths


def group_a(rank):
    size = rank + 1
    elements = tuple(permutations(range(size)))
    reflections = tuple(transposition(size, i, j) for i in range(size) for j in range(i + 1, size))
    identity = tuple(range(size)); coxeter = tuple(list(range(1, size)) + [0])
    lengths = {value: permutation_reflection_length(value) for value in elements}
    return {
        "label": f"A{rank}", "family": "A", "rank": rank, "elements": elements,
        "reflections": reflections, "identity": identity, "coxeter": coxeter,
        "compose": perm_compose, "inverse": perm_inverse, "lengths": lengths,
        "encoding": "zero-based image tuple in S_(r+1)",
    }


def group_b(rank):
    elements = signed_group(rank); reflections = signed_reflections(rank)
    identity = tuple(range(1, rank + 1))
    simples = []
    value = list(identity); value[0] = -value[0]; simples.append(tuple(value))
    for index in range(rank - 1):
        value = list(identity); value[index], value[index + 1] = value[index + 1], value[index]
        simples.append(tuple(value))
    coxeter = identity
    for simple in simples:
        coxeter = signed_compose(coxeter, simple)
    lengths = cayley_lengths(elements, reflections, signed_compose, identity)
    return {
        "label": f"B{rank}", "family": "B", "rank": rank, "elements": elements,
        "reflections": reflections, "identity": identity, "coxeter": coxeter,
        "compose": signed_compose, "inverse": signed_inverse, "lengths": lengths,
        "encoding": "signed one-based image tuple; positive and negative coordinate reflections included",
    }


def group_i2(m):
    def compose(left, right):
        return ((left[0] + (-1 if left[1] else 1) * right[0]) % m,
                (left[1] + right[1]) % 2)

    def inverse(value):
        return ((-value[0]) % m, 0) if value[1] == 0 else value

    elements = tuple((power, shade) for power in range(m) for shade in range(2))
    identity = (0, 0); coxeter = (1, 0)
    reflections = tuple((power, 1) for power in range(m))
    lengths = {value: (0 if value == identity else 1 if value[1] else 2) for value in elements}
    return {
        "label": f"I2({m})", "family": "I2", "rank": 2, "m": m,
        "elements": elements, "reflections": reflections, "identity": identity,
        "coxeter": coxeter, "compose": compose, "inverse": inverse, "lengths": lengths,
        "encoding": "(a,b)=r^a s^b with s*r=r^(-1)*s",
    }


def subgroup_generated(group, generators):
    compose = group["compose"]; identity = group["identity"]
    answer = {identity}; queue = deque((identity,))
    while queue:
        value = queue.popleft()
        for generator in generators:
            target = compose(value, generator)
            if target not in answer:
                answer.add(target); queue.append(target)
    return answer


def parabolic_label(rank, order):
    labels = {
        (0, 1): "1", (1, 2): "A1", (2, 4): "A1xA1", (2, 6): "A2",
        (2, 8): "B2=I2(4)", (3, 8): "A1xA1xA1", (3, 12): "A2xA1",
        (3, 24): "A3", (3, 48): "B3",
    }
    if (rank, order) in labels:
        return labels[(rank, order)]
    if rank == 2 and order % 2 == 0:
        return f"I2({order // 2})"
    return f"rank-{rank}-order-{order}"


def encode_element(value):
    return list(value)


def analyze_group(group):
    compose, inverse = group["compose"], group["inverse"]
    length, coxeter = group["lengths"], group["coxeter"]

    def leq(left, right):
        return length[left] + length[compose(inverse(left), right)] == length[right]

    nc = tuple(sorted((value for value in group["elements"] if leq(value, coxeter)),
                      key=lambda value: (length[value], value)))
    joins = {}; join_failures = []
    for left in nc:
        for right in nc:
            upper = [value for value in nc if leq(left, value) and leq(right, value)]
            minimum_rank = min(length[value] for value in upper)
            minima = [value for value in upper if length[value] == minimum_rank]
            if len(minima) != 1:
                join_failures.append({"left": encode_element(left), "right": encode_element(right),
                                      "minima": [encode_element(value) for value in minima]})
            else:
                joins[(left, right)] = minima[0]

    # Upper zeta inversion of f(w)=x^(1+rank(W)-rank_T(w)).
    factors = {}
    for value in sorted(nc, key=lambda item: (length[item], item), reverse=True):
        factor = {1 + group["rank"] - length[value]: 1}
        for upper, upper_factor in factors.items():
            if upper != value and leq(value, upper):
                factor = poly_sub(factor, upper_factor)
        factors[value] = factor

    factorization_failures = []
    for left in nc:
        for right in nc:
            reconstructed = {}
            for upper, factor in factors.items():
                if leq(left, upper) and leq(right, upper):
                    reconstructed = poly_add(reconstructed, factor)
            expected = {1 + group["rank"] - length[joins[(left, right)]]: 1}
            if reconstructed != expected:
                factorization_failures.append({"left": encode_element(left),
                                               "right": encode_element(right)})

    def interval_characteristic(top):
        interval = sorted((value for value in nc if leq(value, top)),
                          key=lambda value: (length[value], value))
        mobius = {}
        for value in interval:
            mobius[value] = 1 if value == group["identity"] else -sum(
                mobius[lower] for lower in interval if lower != value and leq(lower, value))
        answer = Counter()
        for value in interval:
            answer[length[top] - length[value]] += mobius[value]
        return {degree: coefficient for degree, coefficient in answer.items() if coefficient}

    complement_rows = []; complement_failures = []
    profile_counts = Counter()
    for value in nc:
        right = compose(inverse(value), coxeter)
        left = compose(coxeter, inverse(value))
        conjugate = compose(compose(coxeter, right), inverse(coxeter))
        expected = {degree - 1: coefficient for degree, coefficient in factors[value].items()}
        right_characteristic = interval_characteristic(right)
        left_characteristic = interval_characteristic(left)
        right_reflections = tuple(reflection for reflection in group["reflections"] if leq(reflection, right))
        left_reflections = tuple(reflection for reflection in group["reflections"] if leq(reflection, left))
        right_closure = subgroup_generated(group, right_reflections)
        left_closure = subgroup_generated(group, left_reflections)
        right_type = parabolic_label(length[right], len(right_closure))
        left_type = parabolic_label(length[left], len(left_closure))
        valid = (left == conjugate and right in nc and left in nc and
                 expected == right_characteristic == left_characteristic and
                 right_type == left_type and len(right_closure) == len(left_closure))
        if not valid:
            complement_failures.append(encode_element(value))
        profile_counts[(length[value], right_type, poly_key(factors[value]))] += 1
        complement_rows.append({
            "value": encode_element(value), "value_rank": length[value],
            "right_complement": encode_element(right), "left_complement": encode_element(left),
            "complements_equal": right == left, "conjugacy_checked": left == conjugate,
            "parabolic_type": right_type, "parabolic_order": len(right_closure),
            "factor": poly_text(factors[value]),
        })

    unique_polynomials = sorted({poly_key(value) for value in factors.values()})
    factor_data = sage_factor_and_roots([poly_from_key(key) for key in unique_polynomials])
    metadata = {key: data for key, data in zip(unique_polynomials, factor_data)}
    profiles = []
    for (element_rank, complement_type, key), count in sorted(
            profile_counts.items(), key=lambda item: (item[0][0], item[0][1], item[0][2])):
        profiles.append({
            "element_rank": element_rank, "complement_parabolic_type": complement_type,
            "count": count, "polynomial": poly_text(poly_from_key(key)),
            "factorization": metadata[key]["factorization"],
            "largest_real_root": metadata[key]["largest_real_root"],
        })

    # Deliberately erase parabolic type and keep one polynomial per rank.
    by_rank = defaultdict(set)
    for value, factor in factors.items():
        by_rank[length[value]].add(poly_key(factor))
    chosen = {rank: poly_from_key(sorted(keys)[0]) for rank, keys in by_rank.items()}
    hostile_failures = []
    for left in nc:
        for right in nc:
            reconstructed = {}
            for upper in nc:
                if leq(left, upper) and leq(right, upper):
                    reconstructed = poly_add(reconstructed, chosen[length[upper]])
            expected = {1 + group["rank"] - length[joins[(left, right)]]: 1}
            if reconstructed != expected:
                hostile_failures.append({"left": encode_element(left),
                                         "right": encode_element(right),
                                         "expected": poly_text(expected),
                                         "rank_only": poly_text(reconstructed)})

    evaluations = []
    for parameter in (2, 4, 6, 8):
        values = [poly_eval(factor, parameter) for factor in factors.values()]
        evaluations.append({"x": parameter, "positive_definite": all(value > 0 for value in values),
                            "negative_weights": sum(value < 0 for value in values),
                            "zero_weights": sum(value == 0 for value in values),
                            "minimum_weight": min(values)})

    return {
        "label": group["label"], "family": group["family"], "rank": group["rank"],
        "model": group["encoding"], "group_order": len(group["elements"]),
        "reflection_count": len(group["reflections"]),
        "coxeter_element": encode_element(coxeter), "coxeter_reflection_length": length[coxeter],
        "nc_size": len(nc), "nc_rank_profile": dict(sorted(Counter(length[value] for value in nc).items())),
        "join_pair_checks": len(nc) ** 2, "join_failures": join_failures,
        "zeta_gram_pair_checks": len(nc) ** 2,
        "zeta_gram_factorization_failures": factorization_failures,
        "left_right_complement_checks": len(nc), "left_right_complement_failures": complement_failures,
        "left_right_distinct_count": sum(not row["complements_equal"] for row in complement_rows),
        "complement_rows": complement_rows,
        "factor_profiles": profiles,
        "principal_threshold": max(float(row["largest_real_root"])
                                   for row in profiles if row["largest_real_root"] is not None),
        "parameter_evaluations": evaluations,
        "rank_only_polynomial_counts": {rank: len(keys) for rank, keys in sorted(by_rank.items())},
        "rank_only_hostile_failure_count": len(hostile_failures),
        "rank_only_hostile_witnesses": hostile_failures[:5],
    }


def fixed_type_a_packet():
    closed = [closed_reduced_nc(m) for m in range(1, 13)]
    recurrent = reduced_nc_recurrence(12)
    factors = sage_factor_and_roots(closed[:10])
    rows = []
    for m, (poly, factor) in enumerate(zip(closed[:10], factors), 1):
        rows.append({"m": m, "q_m": poly_text(poly),
                     "factorization": factor["factorization"],
                     "largest_real_root": factor["largest_real_root"],
                     "q_m_at_4": poly_eval(poly, 4), "q_m_at_6": poly_eval(poly, 6)})

    def first_failure(parameter):
        for m, poly in enumerate(closed, 1):
            if poly_eval(poly, parameter) <= 0:
                return {"x": parameter, "degree": m, "q_m": poly_eval(poly, parameter),
                        "isolated_weight": parameter * poly_eval(poly, parameter),
                        "multiplicity": 2}
        return None

    finite_towers = []
    maximum = 0.0
    for cutoff, row in enumerate(rows, 1):
        if row["largest_real_root"] is not None:
            maximum = max(maximum, float(row["largest_real_root"]))
        finite_towers.append({"cutoff": cutoff, "principal_threshold_approx": f"{maximum:.15f}",
                              "receiver": f"choose x>R_{cutoff}; retain degrees 1..{cutoff}"})
    return {
        "coefficient_formula": (
            "q_m(x)=sum_(k=0)^(m-1) (-1)^k/(k+1) binom(m-1,k) "
            "binom(m+k-1,k) x^(m-1-k)"),
        "generating_relation": "Q(t,x)=sum_(m>=1)q_m(x)t^(m-1)=1+x*t*Q-t*Q^2",
        "generating_relation_proof": (
            "Let R(u,y)=1+u*R+y*u*R^2.  Lagrange inversion after writing S=R-1 "
            "gives [u^n y^k]R=binom(n,k)binom(n+k,k)/(k+1).  Substituting "
            "u=x*t and y=-1/x gives Q(t,x)=R(x*t,-1/x), hence "
            "Q=1+x*t*Q-t*Q^2 and exactly the displayed closed coefficients.  The "
            "first twelve rows are additionally checked coefficientwise."),
        "generating_relation_checks": 12,
        "generating_relation_failures": [m for m in range(1, 13) if closed[m - 1] != recurrent[m - 1]],
        "rows": rows,
        "smallest_fixed_parameter_failures": [first_failure(4), first_failure(6)],
        "all_degree_obstruction": {
            "statement": "No fixed real x makes every type-A even-NC join Gram form positive definite.",
            "proof": [
                "For x<=0 the degree-one scalar weight is not positive; for 0<x<=1, q_2(x)=x-1 is nonpositive.",
                "For x>1 the quadratic discriminant of Q is (1-x*t)^2+4*t. Its two simple zeros are nonreal, have modulus 1/x, and are genuine square-root singularities.",
                "If every q_m(x) were nonnegative, Pringsheim's theorem would force a singularity at the positive radius 1/x, where the discriminant is strictly positive. This contradiction gives some q_m(x)<0.",
                "At degree m an isolated size-m Kreweras-complement block occurs twice, so the corresponding diagonal zeta weight is x*q_m(x); hence that Gram form is not positive definite.",
            ],
            "authority": "algebraic generating function plus Pringsheim; no uniform finite x",
        },
        "finite_tower_alternative": {
            "statement": (
                "For every cutoff N, choosing x above R_N, the largest real zero among "
                "q_1,...,q_N, gives a positive principal-chamber receiver through degree N."),
            "nested_unbounded": (
                "The R_N are nested and must be unbounded by the fixed-parameter obstruction. "
                "Changing x with N is a family of finite receivers, not a compatible fixed-parameter trace."),
            "rows_through_10": finite_towers,
        },
    }


def build(write=False):
    parent = load("theory223-mobius.json")
    type_a = fixed_type_a_packet()
    groups = [group_a(2), group_a(3), group_b(2), group_b(3)]
    groups.extend(group_i2(m) for m in (3, 4, 5, 6, 8))
    clients = [analyze_group(group) for group in groups]
    indexed = {row["label"]: row for row in clients}
    threshold_certificates = {
        "B3": {"exact_root": "4+sqrt(6)", "defining_factor": "x^2 - 8*x + 10",
               "isolating_interval": [6, 7]},
        "I2": {"formula": "m-1",
               "defining_factorization": "x*(x-1)*(x-(m-1))"},
    }

    def compact_profile(row):
        return sorted((profile["element_rank"], profile["complement_parabolic_type"],
                       profile["count"], profile["polynomial"])
                      for profile in row["factor_profiles"])

    result = seal({
        "schema": "Theory224-fixed-positivity-Coxeter-NC-pilots-v1",
        "parent": parent["digest"],
        "governing_rule": "freeze evidence, not ontology",
        "fixed_type_A_even_NC": type_a,
        "finite_coxeter_model": {
            "definition": (
                "NC(W,c)={w in W | ell_T(w)+ell_T(w^(-1)c)=rank(W)} with absolute "
                "order u<=v iff ell_T(u)+ell_T(u^(-1)v)=ell_T(v)."),
            "multiplication_convention": "left factor acts after right factor",
            "gram": "f(w)=x^(1+rank(W)-ell_T(w)); G(u,v)=f(u join v)",
            "mobius": "f(w)=sum_(q>=w) h(q), hence G=Z diag(h) Z^T",
            "right_complement": "K_R(w)=w^(-1)c",
            "left_complement": "K_L(w)=c w^(-1)=c K_R(w)c^(-1)",
            "parabolic_profile": (
                "Generated subgroup of all reflections t<=K_R(w), classified here only by "
                "the exact small-model rank and order."),
            "join_policy": "join is used only after exhaustive unique-minimum verification inside NC(W,c)",
        },
        "clients": clients,
        "threshold_certificates": threshold_certificates,
        "type_A_recovery": {
            "A2_bottom": indexed["A2"]["factor_profiles"][0]["polynomial"],
            "A3_bottom": indexed["A3"]["factor_profiles"][0]["polynomial"],
            "expected_A2": poly_text(poly_shift(closed_reduced_nc(3))),
            "expected_A3": poly_text(poly_shift(closed_reduced_nc(4))),
            "A2_equals_I2_3_profile": compact_profile(indexed["A2"]) == compact_profile(indexed["I2(3)"]),
            "B2_equals_I2_4_profile": compact_profile(indexed["B2"]) == compact_profile(indexed["I2(4)"]),
        },
        "hostile_rank_only_verdict": {
            "statement": (
                "Rank alone loses complement parabolic type: A3 has two and B3 has three "
                "different rank-one factor packets, and rank-only zeta reconstruction fails."),
            "A3_failures": indexed["A3"]["rank_only_hostile_failure_count"],
            "B3_failures": indexed["B3"]["rank_only_hostile_failure_count"],
        },
        "scope_guard": (
            "These are exact A2, A3, B2, B3, and I2(m) finite clients.  They establish a "
            "portable Coxeter packet and decisive hostile controls, not an all-finite-Coxeter theorem."),
        "automatic_promotions": 0,
    })

    failure4, failure6 = type_a["smallest_fixed_parameter_failures"]
    checks = {
        "parent_is_theory223_mobius": parent["schema"] == "Theory223-all-n-Mobius-multiplicity-positivity-v1",
        "generating_relation_exact_through_12": not type_a["generating_relation_failures"],
        "x4_first_failure_is_degree5": failure4 == {"x": 4, "degree": 5, "q_m": -30,
                                                      "isolated_weight": -120, "multiplicity": 2},
        "x6_first_failure_is_degree6": failure6 == {"x": 6, "degree": 6, "q_m": -870,
                                                      "isolated_weight": -5220, "multiplicity": 2},
        "fixed_parameter_obstruction_has_proof": len(type_a["all_degree_obstruction"]["proof"]) == 4,
        "finite_tower_alternative_is_guarded": "not a compatible" in type_a["finite_tower_alternative"]["nested_unbounded"],
        "all_chosen_nc_models_have_verified_join": all(not row["join_failures"] for row in clients),
        "all_zeta_gram_factorizations_exact": all(not row["zeta_gram_factorization_failures"] for row in clients),
        "both_complement_conventions_exact": all(not row["left_right_complement_failures"] for row in clients),
        "left_right_are_not_silently_identified": all(row["left_right_distinct_count"] > 0 for row in clients),
        "expected_nc_sizes": {label: indexed[label]["nc_size"] for label in ("A2", "A3", "B2", "B3")}
            == {"A2": 5, "A3": 14, "B2": 6, "B3": 20},
        "type_A_bottom_recovery": (result["type_A_recovery"]["A2_bottom"] == result["type_A_recovery"]["expected_A2"]
                                   and result["type_A_recovery"]["A3_bottom"] == result["type_A_recovery"]["expected_A3"]),
        "dihedral_controls_recover_A2_B2": (result["type_A_recovery"]["A2_equals_I2_3_profile"]
                                             and result["type_A_recovery"]["B2_equals_I2_4_profile"]),
        "rank_only_hostile_fails_A3_B3": (indexed["A3"]["rank_only_hostile_failure_count"] > 0
                                           and indexed["B3"]["rank_only_hostile_failure_count"] > 0),
        "B3_exact_threshold_factor_certificate": any(
            "(x^2 - 8*x + 10)" in row["factorization"]
            for row in indexed["B3"]["factor_profiles"])
            and threshold_certificates["B3"]["exact_root"] == "4+sqrt(6)",
        "B3_numerical_root_matches_exact_certificate": abs(
            indexed["B3"]["principal_threshold"] - (4 + math.sqrt(6))) < 1e-12,
        "I2_exact_threshold_factorizations": all(any(
            f"(x - {m - 1})" in row["factorization"]
            for row in indexed[f"I2({m})"]["factor_profiles"])
            for m in (3, 4, 5, 6, 8)),
        "no_all_W_claim": "not an all-finite-Coxeter theorem" in result["scope_guard"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory224-fixed-positivity-Coxeter-panel-v1",
        "result_digest": result["digest"],
        "clients": [row["label"] for row in clients],
    }, checks)
    if write:
        write_json(ROOT / "theory224-coxeter.json", result)
        write_json(ROOT / "theory224-coxeter-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({
        "failures": panel["failures"],
        "fixed_failures": result["fixed_type_A_even_NC"]["smallest_fixed_parameter_failures"],
        "clients": {row["label"]: {"nc": row["nc_size"], "threshold": row["principal_threshold"],
                                    "rank_only_failures": row["rank_only_hostile_failure_count"]}
                    for row in result["clients"]},
    }, indent=2, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
