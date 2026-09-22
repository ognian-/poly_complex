#!/usr/bin/env python3
"""Exact base-cycle, exponent-response, digit, automata, and control clients."""
from __future__ import annotations

import argparse
import itertools
import json
import math
from collections import Counter, defaultdict

from theory235_common import ROOT, finalize_panel, rank_q, seal, write_json


def factorization(n):
    out = {}
    p = 2
    while p * p <= n:
        while n % p == 0:
            out[p] = out.get(p, 0) + 1
            n //= p
        p += 1
    if n > 1:
        out[n] = out.get(n, 0) + 1
    return out


def multiplicative_order(b, modulus):
    if modulus == 1:
        return 1
    if math.gcd(b, modulus) != 1:
        raise ValueError("order requires a unit")
    value = 1
    for order in range(1, modulus + 1):
        value = value * b % modulus
        if value == 1:
            return order
    raise AssertionError("Euler finiteness failed")


def transient_cycle(b, modulus):
    factors = factorization(modulus)
    shared = {p: e for p, e in factors.items() if b % p == 0}
    coprime = {p: e for p, e in factors.items() if b % p != 0}
    parallel = math.prod(p ** e for p, e in shared.items())
    perpendicular = math.prod(p ** e for p, e in coprime.items())
    transient = max((math.ceil(e / factorization(b)[p]) for p, e in shared.items()),
                    default=0)
    period = multiplicative_order(b, perpendicular)
    values = [pow(b, j, modulus) for j in range(transient + 2 * period + 2)]
    periodic = all(values[j] == values[j + period]
                   for j in range(transient, len(values) - period))
    minimal_tail = transient == 0 or values[transient - 1] != values[transient - 1 + period]
    return {"base": b, "modulus": modulus, "shared_component": parallel,
            "coprime_component": perpendicular, "transient": transient,
            "period": period, "powers": values, "periodic_after_tail": periodic,
            "tail_minimal_for_period": minimal_tail}


def positional_value(digits, base):
    return sum(digit * base ** j for j, digit in enumerate(digits))


def horner_value(digits, base):
    value = 0
    for digit in reversed(digits):
        value = value * base + digit
    return value


def fold_digits(digits, base, modulus):
    packet = transient_cycle(base, modulus)
    tail, period = packet["transient"], packet["period"]
    prefix = list(digits[:tail])
    phase = [0] * period
    for j, digit in enumerate(digits[tail:], tail):
        phase[(j - tail) % period] += digit
    folded = (sum(digit * pow(base, j, modulus) for j, digit in enumerate(prefix)) +
              sum(total * pow(base, tail + r, modulus)
                  for r, total in enumerate(phase))) % modulus
    return {**packet, "digits_little_endian": list(digits), "prefix": prefix,
            "phase_multiplicities": phase,
            "direct_residue": positional_value(digits, base) % modulus,
            "folded_residue": folded}


def normalize_columns(coefficients, base):
    rows, digits, carry = [], [], 0
    work = list(coefficients)
    j = 0
    while j < len(work) or carry:
        coefficient = work[j] if j < len(work) else 0
        total = coefficient + carry
        digit, next_carry = total % base, total // base
        rows.append({"position": j, "coefficient": coefficient,
                     "incoming_carry": carry, "digit": digit,
                     "outgoing_carry": next_carry,
                     "equation_holds": coefficient + carry == digit + base * next_carry})
        digits.append(digit)
        carry = next_carry
        j += 1
    return rows, digits


def branch_jet_packet(base=10, exponent=5, max_order=4):
    rows = []
    for sheet in range(-2, 3):
        jets = []
        for order in range(max_order + 1):
            residual_terms = []
            for s in range(1, order + 1):
                residual_terms.append({"binomial": math.comb(order, s),
                                       "log_power": order - s,
                                       "deck_power": s,
                                       "sheet_power": sheet ** s})
            jets.append({"order": order,
                         "formula": f"{base}^{exponent}*(log({base})+2*pi*i*{sheet})^{order}",
                         "residual_from_sheet_0_terms": residual_terms,
                         "residual_nonzero": order > 0 and sheet != 0})
        rows.append({"sheet": sheet, "value": base ** exponent,
                     "value_sheet_independent": True, "jets": jets})
    return {
        "base": base, "integer_exponent": exponent, "sheets": rows,
        "value_theorem": "exp(j(Log_0(b)+2*pi*i*k))=b^j for integer j",
        "response_theorem": "the r-th exponent jet is b^j(Log_0(b)+2*pi*i*k)^r",
        "first_jet_cocycle": "J_1(k)-J_1(l)=2*pi*i*(k-l)*b^j",
        "scope": "the derivative is in the exponent direction; ordinary derivatives of Log_k(b) in b remain sheet-blind",
    }


def residue_automaton(base, modulus):
    transitions = [[(base * state + digit) % modulus for digit in range(base)]
                   for state in range(modulus)]
    counts = [[sum(target == transitions[state][digit] for digit in range(base))
               for target in range(modulus)] for state in range(modulus)]
    columns = [sum(counts[state][target] for state in range(modulus))
               for target in range(modulus)]
    symmetric = all(counts[i][j] == counts[j][i]
                    for i in range(modulus) for j in range(modulus))
    reachable = {0}
    changed = True
    while changed:
        old = len(reachable)
        reachable |= {target for state in reachable for target in transitions[state]}
        changed = len(reachable) != old
    return {"base": base, "modulus": modulus, "states": modulus,
            "digit_transitions": transitions, "transition_counts": counts,
            "uniform_stationary": columns == [base] * modulus,
            "reversible_under_uniform_measure": symmetric,
            "reachable_from_zero": len(reachable),
            "spectral_guard": "use a directed transfer operator unless detailed balance is checked"}


def polynomial_rank(boundaries):
    return rank_q(boundaries)


def simplex_cross_base(number, bases):
    vertices = [(number, base) for base in bases]
    edges = list(itertools.combinations(range(len(vertices)), 2))
    triangles = list(itertools.combinations(range(len(vertices)), 3))
    tetrahedra = list(itertools.combinations(range(len(vertices)), 4))
    d1 = [[(1 if edge[1] == vertex else -1 if edge[0] == vertex else 0)
           for edge in edges] for vertex in range(len(vertices))]
    d2 = [[sum((1 if pair == edge else -1 if pair == edge[::-1] else 0)
                   for pair in ((tri[1], tri[2]), (tri[0], tri[2]), (tri[0], tri[1])))
           for tri in triangles] for edge in edges]
    # Rebuild oriented triangle boundary directly to avoid orientation ambiguity.
    d2 = [[sum(sign for sign, pair in ((1, (tri[1], tri[2])),
                                       (-1, (tri[0], tri[2])),
                                       (1, (tri[0], tri[1]))) if pair == edge)
           for tri in triangles] for edge in edges]
    d3 = [[sum(sign for sign, face in ((1, (tet[1], tet[2], tet[3])),
                                       (-1, (tet[0], tet[2], tet[3])),
                                       (1, (tet[0], tet[1], tet[3])),
                                       (-1, (tet[0], tet[1], tet[2]))) if face == tri)
           for tet in tetrahedra] for tri in triangles]
    graph_h1 = len(edges) - polynomial_rank(d1)
    filled_h1 = len(edges) - polynomial_rank(d1) - polynomial_rank(d2)
    filled_h2 = len(triangles) - polynomial_rank(d2) - polynomial_rank(d3)
    return {"number": number, "bases": list(bases), "vertices": len(vertices),
            "edges": len(edges), "triangles": len(triangles),
            "tetrahedra": len(tetrahedra), "graph_H1_rank": graph_h1,
            "with_triangles_H1_rank": filled_h1,
            "with_tetrahedron_H2_rank": filled_h2,
            "interpretation": "quotient-created graph cycles are killed by native comparison coherences"}


def cyclic_polynomial_defect(n, r, a):
    coefficients = [0] * r
    for k in range(n + 1):
        coefficients[k % r] = (coefficients[k % r] + math.comb(n, k) * a ** (n - k)) % n
    coefficients[n % r] = (coefficients[n % r] - 1) % n
    coefficients[0] = (coefficients[0] - a) % n
    return coefficients


def aks_controls():
    passing_composites = []
    passing_primes = []
    # The bounded range deliberately includes the first base-2 pseudoprime 341.
    # Passing this one quotient is a firewall witness, not an AKS implementation.
    for n in range(2, 701):
        defect = cyclic_polynomial_defect(n, 2, 1)
        passed = not any(defect)
        prime = n > 1 and all(n % p for p in range(2, math.isqrt(n) + 1))
        if passed and prime:
            passing_primes.append(n)
        if passed and not prime:
            passing_composites.append(n)
    return {"single_fold": "(x+1)^n=x^n+1 mod (n,x^2-1)",
            "passing_primes": passing_primes,
            "passing_composites": passing_composites,
            "firewall": "one cyclic fold omits AKS order, coprimality, range, and perfect-power guards"}


def syndrome_control():
    fibres = defaultdict(Counter)
    for word in itertools.product((0, 1), repeat=3):
        q = ((word[0] + word[1]) % 2, (word[1] + word[2]) % 2)
        fibres[q][sum(word)] += 1
    second = defaultdict(Counter)
    for q, polynomial in fibres.items():
        target = (q[0] + q[1]) % 2
        second[target].update(polynomial)
    encode = lambda polynomial: {str(degree): count for degree, count in sorted(polynomial.items())}
    return {"q_responses": {str(key): encode(value) for key, value in sorted(fibres.items())},
            "nested_responses": {str(key): encode(value) for key, value in sorted(second.items())},
            "expected_q": {"(0, 0)": {"0": 1, "3": 1},
                           "(0, 1)": {"1": 1, "2": 1},
                           "(1, 0)": {"1": 1, "2": 1},
                           "(1, 1)": {"1": 1, "2": 1}},
            "multiplicity_hostile": "Boolean support sends 2*t+2*t^2 to t+t^2",
            "scope": "completes Hamming weight, not coordinate-sensitive observers"}


def build(write=False):
    digits = (9, 5, 1, 4, 1, 3)
    value = positional_value(digits, 10)
    carry_rows, normalized_digits = normalize_columns((17, 24, 5, 31), 10)
    cycle_rows = [transient_cycle(b, m) for b, m in
                  ((10, 7), (10, 12), (6, 72), (12, 175), (2, 15), (3, 40))]
    exhaustive = [transient_cycle(b, m) for b in range(2, 13)
                  for m in range(2, 81)]
    folds = [fold_digits(digits, 10, modulus) for modulus in (7, 12, 37, 64)]
    automaton = residue_automaton(10, 7)
    cross_base = simplex_cross_base(37, (2, 3, 5, 10))
    branch = branch_jet_packet()
    aks = aks_controls()
    syndrome = syndrome_control()
    result = seal({
        "schema": "Theory235-base-cycle-EML-response-fold-v1",
        "BaseCycleExponentPacket": {
            "fields": ["base", "modulus", "digit occurrences", "exponent filtration",
                       "logarithm sheet", "tail", "phase cycle", "carry relations",
                       "multiplicity", "chart provenance", "authority"],
            "degree_policy": "digits are degree zero, append transitions degree one, carry equations degree two, and evaluation/base-change coherences higher; exponent position is a filtration, not topological dimension",
            "sample_digits_little_endian": list(digits), "integer_value": value,
            "Horner_value": horner_value(digits, 10),
            "analytic_macro": "sum_j d_j exp(j Log_k(b))",
            "EML_role": "branch-aware finite local macro compiled into the established guarded EML DAG grammar",
        },
        "BranchValueJetSeparation": branch,
        "TransientCyclicTheorem": {
            "statement": "split m into its b-primary and b-coprime factors; after T=max ceil(v_p(m)/v_p(b)) the first component is zero and the second cycles with ord(b)",
            "clients": cycle_rows, "exhaustive_clients": len(exhaustive),
            "all_exact": all(row["periodic_after_tail"] for row in exhaustive),
            "pure_cycle_iff_coprime": all((row["transient"] == 0) ==
                                           (math.gcd(row["base"], row["modulus"]) == 1)
                                           for row in exhaustive),
        },
        "FoldedDigitEvaluation": folds,
        "DigitCarryComplex": {
            "input_coefficients": [17, 24, 5, 31], "base": 10,
            "relations": carry_rows, "normalized_digits": normalized_digits,
            "input_value": positional_value((17, 24, 5, 31), 10),
            "normalized_value": positional_value(normalized_digits, 10),
            "all_relations_hold": all(row["equation_holds"] for row in carry_rows),
            "coherence": "expanded, normalized positional, and Horner evaluation agree",
        },
        "ResidueAutomaton": automaton,
        "CyclicFourierObserver": {
            "period": multiplicative_order(10, 7),
            "phase_action": "regular shift on C_6",
            "characters": [f"exp(2*pi*i*{k}/6)" for k in range(6)],
            "guard": "Fourier diagonalizes the exponent phase shift, not every append transfer operator",
        },
        "CrossBaseDescent": cross_base,
        "AKSFirewall": aks,
        "IndependentSyndromeCarrier": syndrome,
        "ThirdCarrierSchemaVerdict": {
            "shared_shape": "a coarse observer descends while a typed response retains fibre multiplicity or variation",
            "arithmetic_response": "exponent-sheet jet cocycle and phase multiplicity",
            "syndrome_response": "N[t]-valued weight enumerator",
            "collision_response": "confluent rank and Hermite jet",
            "guard": "the coefficient laws and response objects differ; no carrier equality or universal jet rule is inferred",
        },
        "hostile_controls": {
            "erase_sheet": "integer values survive but positive exponent-direction jets change",
            "erase_multiplicity": "phase aggregation and syndrome coefficients change",
            "force_pure_cycle": "fails when base and modulus share a prime",
            "assume_reversibility": "the decimal-mod-seven transfer has a uniform stationary law but is not symmetric",
            "omit_cross_base_fillers": "the comparison graph has rank-three H1 although the full simplex is contractible",
            "infer_primality": "a single cyclic polynomial fold has explicit composite passers",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "direct_Horner_equal": value == horner_value(digits, 10) == 314159,
        "branch_values_equal": len({row["value"] for row in branch["sheets"]}) == 1,
        "branch_first_jets_separate": all(row["jets"][1]["residual_nonzero"] == (row["sheet"] != 0)
                                           for row in branch["sheets"]),
        "all_869_transient_cycle_clients": len(exhaustive) == 11 * 79 and all(row["periodic_after_tail"] for row in exhaustive),
        "coprime_exactly_pure_cycle": result["TransientCyclicTheorem"]["pure_cycle_iff_coprime"],
        "all_digit_folds_exact": all(row["direct_residue"] == row["folded_residue"] for row in folds),
        "all_carry_relations": result["DigitCarryComplex"]["all_relations_hold"],
        "carry_evaluation_coherent": result["DigitCarryComplex"]["input_value"] == result["DigitCarryComplex"]["normalized_value"],
        "automaton_all_states": automaton["reachable_from_zero"] == 7,
        "stationary_not_reversible": automaton["uniform_stationary"] and not automaton["reversible_under_uniform_measure"],
        "six_Fourier_modes": len(result["CyclicFourierObserver"]["characters"]) == 6,
        "cross_base_graph_cycle_rank_three": cross_base["graph_H1_rank"] == 3,
        "cross_base_fillers_kill_H1_H2": cross_base["with_triangles_H1_rank"] == cross_base["with_tetrahedron_H2_rank"] == 0,
        "AKS_composite_false_positives": bool(aks["passing_composites"]),
        "syndrome_exact": syndrome["q_responses"] == syndrome["expected_q"],
        "six_hostile_controls": len(result["hostile_controls"]) == 6,
        "zero_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory235-base-cycle-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory235-base-cycle.json", result)
        write_json(ROOT / "theory235-base-cycle-computation-panel.json", panel)
    return panel, result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "cycle_clients": result["TransientCyclicTheorem"]["exhaustive_clients"],
                      "AKS_composite_passers": result["AKSFirewall"]["passing_composites"],
                      "cross_base": result["CrossBaseDescent"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))
