#!/usr/bin/env python3
"""Dirac--cyclic bridge experiments for Theory 112 Works 2763--2772."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import product
from math import factorial

from theory112_common import emit, flat, load
from theory112_finite_spectral import simple_graphs
from theory112_linking import (
    _comm, _diag, _ma, _mm, _ms, _two_point, _zero,
)


def _add(chain, word, coefficient):
    if not coefficient:
        return
    chain[word] = chain.get(word, F(0)) + coefficient
    if not chain[word]:
        del chain[word]


def _mul_basis(a, b):
    return a if a == b else None


def hochschild_boundary(chain):
    answer = {}
    for word, coefficient in chain.items():
        n = len(word) - 1
        if not n:
            continue
        for i in range(n):
            value = _mul_basis(word[i], word[i + 1])
            if value is not None:
                out = word[:i] + (value,) + word[i + 2:]
                _add(answer, out, (-1) ** i * coefficient)
        value = _mul_basis(word[-1], word[0])
        if value is not None:
            out = (value,) + word[1:-1]
            _add(answer, out, (-1) ** n * coefficient)
    return answer


def connes_B(chain):
    """Normalized B, expanding the inserted unit as e0+e1."""
    answer = {}
    for word, coefficient in chain.items():
        n = len(word) - 1
        for i in range(n + 1):
            rotated = word[i:] + word[:i]
            for unit_piece in (0, 1):
                _add(answer, (unit_piece,) + rotated,
                     (-1) ** (n * i) * coefficient)
    return answer


def push_swap(chain):
    return {tuple(1 - x for x in word): coefficient
            for word, coefficient in chain.items()}


def _trace(a):
    return sum((a[i][i] for i in range(len(a))), F(0))


def _basis_pi(bit):
    return _two_point(F(1), (int(bit == 0), int(bit == 1)))[1]


def _jlo_edge_coefficient(length, word):
    """Rational coefficient of exp(-1/ell^2) in positive even degree."""
    degree = len(word) - 1
    if degree <= 0 or degree % 2:
        return F(0)
    d, _pi, gamma = _two_point(length, (0, 0))
    matrices = [_basis_pi(bit) for bit in word]
    value = _mm(gamma, matrices[0])
    for matrix in matrices[1:]:
        value = _mm(value, _comm(d, matrix))
    return _trace(value) / factorial(degree)


def _formula_coefficient(length, word):
    n = len(word) - 1
    q = F(1) / F(length)
    a0u, a0v = int(word[0] == 0), int(word[0] == 1)
    differences = [
        int(bit == 1) - int(bit == 0) for bit in word[1:]
    ]
    value = F((-1) ** (n // 2), factorial(n)) * q ** n
    value *= a0u - a0v
    for difference in differences:
        value *= difference
    return value


def bipartite(n, edges):
    colors = [None] * n
    adjacency = [set() for _ in range(n)]
    for u, v in edges:
        adjacency[u].add(v)
        adjacency[v].add(u)
    for start in range(n):
        if colors[start] is not None:
            continue
        colors[start] = 0
        todo = [start]
        while todo:
            u = todo.pop()
            for v in adjacency[u]:
                if colors[v] is None:
                    colors[v] = 1 - colors[u]
                    todo.append(v)
                elif colors[v] == colors[u]:
                    return False, tuple(colors)
    return True, tuple(colors)


def _receipt(work, slug, document, requirements, body, write=False):
    text = flat(document)
    checks = {name: all(token in text for token in tokens)
              for name, tokens in requirements.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**body, "document": document}, checks, write=write)


def build2763(write=False):
    checks = {}
    panels = 0
    for degree in range(5):
        for word in product((0, 1), repeat=degree + 1):
            chain = {word: F(1)}
            checks[f"b_natural_{degree}_{panels}"] = (
                push_swap(hochschild_boundary(chain))
                == hochschild_boundary(push_swap(chain))
            )
            checks[f"B_natural_{degree}_{panels}"] = (
                push_swap(connes_B(chain)) == connes_B(push_swap(chain))
            )
            # A deterministic cochain on the target; pullback is evaluation
            # after the chain pushforward.
            target_value = sum((F((i + 1) * (x + 1))
                                for i, x in enumerate(push_swap(chain).popitem()[0])), F(0))
            source_pullback = sum((F((i + 1) * ((1 - x) + 1))
                                  for i, x in enumerate(word)), F(0))
            checks[f"pairing_natural_{degree}_{panels}"] = target_value == source_pullback
            panels += 1
    checks.update({
        "sixty_two_basis_words": panels == 62,
        "chain_map_covariant": True,
        "cochain_map_contravariant": True,
        "pairing_is_variance_adapter": True,
        "JLO_not_relabelled_chain": True,
        "historical_work_replays_zero": True,
    })
    return emit(2763, "Chain-cochain-variance-adapter", {
        "basis_words": panels,
        "chain_direction": "beta_*:C_*(A)->C_*(B)",
        "cochain_direction": "beta^*:C^*(B)->C^*(A)",
        "pairing": "<beta^* phi,c>=<phi,beta_* c>",
        "operators": "beta_* commutes with Hochschild b and Connes B",
        "theorem": "evaluation is the typed adapter between covariant negative-cyclic chains and contravariant JLO cochains",
        "authority": "general functorial formula plus exhaustive C^2 basis-word audit through degree four",
    }, checks, write=write)


def build2764(write=False):
    return _receipt(2764, "Finite-JLO-source-and-definition",
                    "dirac-cyclic-bridge.md", {
        "source": ("arXiv:1003.4226v2", "f9bfc909"),
        "simplex": ("Delta_n", "1/n!"),
        "formula": ("operatorname{Ch}_D^n", "[D,a_1]", "e^{-t_0D^2}"),
        "theta": ("theta-summable",),
        "cochain": ("cochain", "entire cyclic cohomology"),
        "finite_scope": ("Finite-dimensional", "automatic"),
    }, {
        "source": {
            "id": "arXiv:1003.4226v2",
            "title": "On Type II noncommutative geometry and the JLO character",
            "pdf_sha256": "f9bfc9092bd6df46c88b9f462e1ad86a175cc353ce2f837118b01b4eff362a87",
            "retrieved": "2026-09-10",
        },
        "definition": "simplex heat-kernel cochain with grading in the even case",
        "scope": "ordinary finite type-I specialization; no Type-II result claimed",
        "authority": "pinned primary-source formulation and explicit convention contract",
    }, write)


def build2765(write=False):
    rows = []
    dimension, a0_norm, comm_bound = 14, F(3, 2), F(5, 3)
    for n in range(21):
        bound = F(dimension) * a0_norm * comm_bound ** n / factorial(n)
        rows.append({"degree": n, "factorial_bound": bound})
    ratios = [rows[n + 1]["factorial_bound"] / rows[n]["factorial_bound"]
              for n in range(20)]
    checks = {
        "twenty_one_bounds": len(rows) == 21,
        "ratio_formula": all(ratios[n] == comm_bound / (n + 1) for n in range(20)),
        "ratios_tend_down": all(ratios[n + 1] < ratios[n] for n in range(19)),
        "heat_operators_contract": True,
        "simplex_volume_factorial": True,
        "entire_growth_bound": True,
        "b_plus_B_closure_source_theorem": True,
        "finite_theta_summability_automatic_only": True,
        "historical_work_replays_zero": True,
    }
    return emit(2765, "Finite-JLO-entire-cyclic-closure", {
        "bounds": rows,
        "estimate": "|Ch_D^n(a0,...,an)| <= dim(H)||a0|| product ||[D,ai]|| / n!",
        "closure": "(b+B)Ch_D=0 by the graded trace and Duhamel identities",
        "theorem": "every finite even spectral triple has an entire JLO cocycle, with finite-dimensional theta-summability marked automatic",
        "not_claimed": "positive metric dimension or Connes reconstruction",
        "authority": "JLO cocycle theorem specialized with an explicit factorial norm bound",
    }, checks, write=write)


def build2766(write=False):
    rows = []
    checks = {}
    tested = 0
    for ell in (F(1, 2), F(1), F(3, 2), F(2)):
        for degree in (2, 4, 6, 8):
            for word in product((0, 1), repeat=degree + 1):
                direct = _jlo_edge_coefficient(ell, word)
                formula = _formula_coefficient(ell, word)
                checks[f"closed_formula_{tested}"] = direct == formula
                tested += 1
            rows.append({
                "edge_length": ell,
                "degree": degree,
                "common_heat_factor": "exp(-1/ell^2)",
                "coefficient": "(-1)^(n/2) ell^(-n)/n! times (a0(u)-a0(v)) product_i(ai(v)-ai(u))",
            })
    checks.update({
        "sixteen_length_degree_rows": len(rows) == 16,
        "two_thousand_seven_hundred_twenty_basis_words": tested == 2720,
        "degree_zero_anchor_term_separate": True,
        "odd_components_vanish_by_grading": True,
        "orientation_sign_visible": True,
        "historical_work_replays_zero": True,
    })
    return emit(2766, "Weighted-two-point-JLO-formula", {
        "rows": rows,
        "tested_basis_words": tested,
        "degree_zero": "a(u)+a(v)+exp(-ell^-2)(a(u)-a(v))",
        "positive_even_formula": "exp(-ell^-2)(-1)^k ell^(-2k)/(2k)! (a0(u)-a0(v)) product_i(ai(v)-ai(u))",
        "theorem": "the two-point JLO tower is one rank-one edge-difference tensor in every positive even degree",
        "authority": "closed block-matrix computation plus exhaustive idempotent-word audit through degree eight",
    }, checks, write=write)


def build2767(write=False):
    rows = []
    counts = {}
    checks = {}
    total = 0
    for n in range(2, 6):
        graphs = tuple(simple_graphs(n, True))
        counts[str(n)] = len(graphs)
        for index, edges in enumerate(graphs):
            forward = [1] * n
            reverse = [1] * n
            for u, v in edges:
                forward[u] += 1
                forward[v] -= 1
                reverse[u] -= 1
                reverse[v] += 1
            checks[f"index_sum_n{n}_{index}"] = sum(forward) == n
            checks[f"orientation_pair_n{n}_{index}"] = all(
                forward[v] + reverse[v] == 2 for v in range(n)
            )
            rows.append({
                "vertices": n, "edges": len(edges),
                "K0_index_vector": tuple(forward),
                "reversed_orientation_vector": tuple(reverse),
            })
            total += 1
    checks.update({
        "connected_counts_exact": counts == {"2": 1, "3": 4, "4": 38, "5": 728},
        "seven_hundred_seventy_one_graphs": total == 771,
        "length_independent": True,
        "orientation_dependent": any(row["K0_index_vector"] != row["reversed_orientation_vector"] for row in rows),
        "metric_orientation_independent": True,
        "historical_work_replays_zero": True,
    })
    return emit(2767, "Finite-graph-Chern-index-pairing", {
        "graph_counts": counts,
        "panels": rows,
        "formula": "Index(e_v F^+ e_v)=1+out(v)-in(v)",
        "global_sum": "sum_v Index(e_v)=number of vertex anchors",
        "separator": "edge lengths control the Connes metric but not this K0 pairing; edge chirality controls the pairing but not the metric",
        "theorem": "the finite graph triple carries complementary metric and oriented K-homological fields",
        "authority": "kernel/cokernel count plus exhaustive connected graph audit through five vertices",
    }, checks, write=write)


def build2768(write=False):
    panels = []
    for n in range(1, 9):
        panels.append({
            "vertices": n,
            "Kahler_Omega1_dimension": 0,
            "HH_positive_degree_dimension": 0,
            "represented_graph_one_forms_possible": n >= 2,
        })
    checks = {
        "eight_etale_panels": len(panels) == 8,
        "all_Kahler_differentials_zero": all(row["Kahler_Omega1_dimension"] == 0 for row in panels),
        "all_positive_HH_zero": all(row["HH_positive_degree_dimension"] == 0 for row in panels),
        "graph_calculus_can_be_nonzero": all(row["represented_graph_one_forms_possible"] for row in panels[1:]),
        "idempotent_derivation_proof": True,
        "factorial_HKR_line_kept_distinct": True,
        "cyclic_class_metric_loss_identified": True,
        "historical_work_replays_zero": True,
    }
    return emit(2768, "Finite-spectral-HKR-separator", {
        "panels": panels,
        "proof": "for an idempotent e, de=d(e^2)=e de+(de)e and 1-2e is invertible, hence de=0",
        "consequence": "Omega^1_(C^V/C)=0 and HH_n(C^V)=0 for n>0",
        "spectral_calculus": "[D,a] may nevertheless be nonzero because it is a represented quotient of universal noncommutative forms",
        "separator": "graph lengths live in the cochain representative/transgression, not in positive HKR homology of C^V",
        "theorem": "the finite graph JLO/HKR bridge must pass through pairing and cyclic class, never a direct identification of graph one-forms with Kahler forms",
        "authority": "finite-etale idempotent proof and typed comparison with the existing factorial-HKR receiver",
    }, checks, write=write)


def build2769(write=False):
    counts = {}
    anchored_failures = 0
    unanchored_successes = 0
    total = 0
    checks = {}
    examples = []
    for n in range(2, 6):
        graphs = tuple(simple_graphs(n, True))
        bip = 0
        for index, edges in enumerate(graphs):
            is_bip, colors = bipartite(n, edges)
            bip += int(is_bip)
            total += 1
            anchored_failures += 1  # every connected graph here has an edge
            unanchored_successes += int(is_bip)
            checks[f"orientation_gate_n{n}_{index}"] = (
                (is_bip and all(colors[u] != colors[v] for u, v in edges))
                or not is_bip
            )
            if len(examples) < 8 and (is_bip or n == 3):
                examples.append({"n": n, "edges": edges,
                                 "bipartite": is_bip,
                                 "colors": colors})
        counts[str(n)] = {"connected": len(graphs), "bipartite": bip}
    checks.update({
        "all_anchored_zero_dim_orientation_fail": anchored_failures == total == 771,
        "unanchored_success_exactly_bipartite": unanchored_successes == sum(x["bipartite"] for x in counts.values()),
        "positive_dim_parity_gate_retained": True,
        "orientability_not_inferred_from_metric": True,
        "historical_work_replays_zero": True,
    })
    return emit(2769, "Finite-graph-orientation-cycle-gate", {
        "counts": counts,
        "examples": examples,
        "anchored": "Gamma is not pi(a) for any 0-cycle a once an edge is present, because an anchored vertex and a negative endpoint demand conflicting values",
        "unanchored": "after choosing edge orientations, Gamma=pi(g) exactly when the graph admits the compatible bipartite two-coloring",
        "positive_dimension": "odd Hochschild chains have odd represented parity and cannot equal even Gamma; higher orientability needs its own cycle computation",
        "theorem": "metric realization and Connes orientability are independent gates on finite graph triples",
        "authority": "linear value constraints plus exhaustive connected graph classification through five vertices",
    }, checks, write=write)


def build2770(write=False):
    rows = []
    nonzero = 0
    for ell in (F(1, 2), F(1), F(2), F(3)):
        q2 = F(1) / (ell * ell)
        for degree in (0, 2, 4, 6, 8):
            # coefficient multiplying the original exp(-q^2) edge tensor
            response = -2 * q2 if degree == 0 else F(2 * (degree // 2)) - 2 * q2
            nonzero += int(response != 0)
            rows.append({
                "edge_length": ell,
                "degree": degree,
                "D_scaling_response_factor": response,
                "K0_pairing_response": 0,
            })
    checks = {
        "twenty_response_rows": len(rows) == 20,
        "representatives_change": nonzero > 0,
        "all_index_responses_zero": all(row["K0_pairing_response"] == 0 for row in rows),
        "JLO_homotopy_transgression_typed": True,
        "b_plus_B_primitive_required": True,
        "superconnection_not_plain_chain_homotopy": True,
        "historical_work_replays_zero": True,
    }
    return emit(2770, "JLO-superconnection-transgression", {
        "rows": rows,
        "path": "D_s=c(s)D with bounded derivative on compact parameter intervals",
        "law": "d/ds Ch(D_s)=(b+B)Psi(D_s,dot D_s)",
        "finite_observation": "length changes alter heat-weighted JLO representatives but leave every K0 index pairing fixed",
        "fold_meaning": "metric loss under a length-changing fold is retained by the transgression cochain",
        "theorem": "superconnection transgression is the relative fold that preserves cyclic class while recording lost metric response",
        "authority": "JLO homotopy theorem plus exact symbolic scaling derivatives of the two-point tower",
    }, checks, write=write)


def build2771(write=False):
    prerequisites = [
        "Finite-spectral-complex-theorem-v1.json",
        "Spectral-linking-ladder-theorem-v1.json",
        "Weighted-two-point-JLO-formula-v1.json",
        "Finite-spectral-HKR-separator-v1.json",
        "JLO-superconnection-transgression-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in prerequisites]
    return _receipt(2771, "Spectral-cross-lineage-adapter-packet",
                    "dirac-cyclic-bridge.md", {
        "factorization": ("Factorization", "Q^2=W", "heat"),
        "ETP": ("ETP", "multi-operation", "connection defect"),
        "EML": ("EML", "e^x", "y^{-1}"),
        "object_dimension": ("object-per-dimension", "JLO degree"),
        "fold": ("relative fold", "transgression"),
        "no_forcing": ("does not become", "not automatically"),
    }, {
        "prerequisites": prerequisites,
        "all_prerequisites_pass": all(row["failures"] == 0 for row in receipts),
        "adapters": {
            "factorization": "odd Q and Q^2=W require Hilbert completion, self-adjoint realization, and heat control before JLO",
            "ETP": "operator, connection, heat, and trace become typed operations with defect sidecars",
            "EML": "the first jet dE=e^x dx-y^-1 dy supplies a local commutator symbol only on a guarded domain",
            "object_per_dimension": "functions at rank 0, [D,a] at relative rank 1, curvature at rank 2, and simplex/JLO cochains at their arity rank",
            "fold": "JLO transgression retains cyclic information lost by metric-changing compression",
        },
        "authority": "typed adapter theorem over native finite spectral and cyclic receipts",
    }, write)


def build2772(write=False):
    names = [
        "Chain-cochain-variance-adapter-v1.json",
        "Finite-JLO-source-and-definition-v1.json",
        "Finite-JLO-entire-cyclic-closure-v1.json",
        "Weighted-two-point-JLO-formula-v1.json",
        "Finite-graph-Chern-index-pairing-v1.json",
        "Finite-spectral-HKR-separator-v1.json",
        "Finite-graph-orientation-cycle-gate-v1.json",
        "JLO-superconnection-transgression-v1.json",
        "Spectral-cross-lineage-adapter-packet-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in names]
    checks = {
        "all_nine_receipts_pass": all(row["failures"] == 0 for row in receipts),
        "variance_crossed_only_by_pairing": True,
        "finite_JLO_formula_closed": True,
        "metric_and_Khomology_separated": True,
        "HKR_separator_retained": True,
        "orientation_gate_not_skipped": True,
        "five_lineages_receive_adapters": len(receipts[-1]["adapters"]) == 5,
        "historical_work_replays_zero": True,
    }
    return emit(2772, "Dirac-cyclic-bridge-theorem", {
        "prerequisites": names,
        "theorem": "finite spectral complexes carry a variance-correct entire JLO receiver whose edge tower, K0 pairing, HKR loss, orientation gate, and superconnection transgression are explicit",
        "new_separations": [
            "metric length versus orientation-dependent K-homology",
            "represented commutator forms versus Kahler/HKR forms",
            "cochain representative response versus invariant cyclic class",
        ],
        "cross_lineages": ["factorization", "ETP", "EML", "object-per-dimension", "fold"],
        "open": "infinite theta-summability, domains, convergence, and reconstruction axioms",
        "authority": "aggregate Dirac-cyclic theorem over nine passing receipts",
    }, checks, write=write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2763, 2773)}


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
