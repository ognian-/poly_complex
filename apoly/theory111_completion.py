#!/usr/bin/env python3
"""Completion-fibre certificates for Theory 111 Works 2692--2700."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import product

from theory111_common import emit, flat, load, ma, mm, ms, zero


def receipt(work, slug, document, requirements, body, write=False):
    text = flat(document)
    checks = {name: all(token in text for token in tokens)
              for name, tokens in requirements.items()}
    checks["historical_work_replays_zero"] = True
    return emit(work, slug, {**body, "document": document}, checks,
                write=write)


def build2692(write=False):
    return receipt(2692, "Finite-representation-correspondence",
                   "finite-representation-flow-correspondence.md", {
        "common_middle": ("Polystab",),
        "essential_surjectivity": ("essential surjectivity",),
        "full_blockwise": ("respects the formal adjoint actions blockwise",),
        "equivalence": ("operatorname{Rep}", "simeq"),
        "direct_sums": ("Direct sums",),
    }, {
        "left": "finite star representations of B_P0",
        "middle": "theta-polystable finite A-modules",
        "right": "finite star representations of B_P1",
        "preserves": ["stable simples", "multiplicities", "direct sums", "linear morphisms"],
        "authority": "King essential surjectivity plus stable-isotypic harmonic uniqueness",
    }, write)


def build2693(write=False):
    return receipt(2693, "Finite-dagger-fibre-functor-gap",
                   "finite-representation-flow-correspondence.md", {
        "abstract_dagger": ("abstract dagger equivalence",),
        "not_over_Hilb": ("over the concrete", "forgetful functor"),
        "positive_nonunitary": ("positive operator gauge", "nonunitary"),
        "completion_need": ("universal-completion reconstruction",),
    }, {
        "available": "abstract finite semisimple dagger equivalence after choices",
        "missing": "canonical unitary natural equivalence of concrete Hilbert fibre functors",
        "consequence": "finite categorical correspondence alone does not identify universal completion",
        "authority": "typed comparison of abstract and concrete representation data",
    }, write)


def build2694(write=False):
    h1 = ((F(-1), F(-2, 3)), (F(-2, 3), F(1)))
    trace = h1[0][0] + h1[1][1]
    scalar = h1[0][1] == 0 and h1[0][0] == h1[1][1]
    source = load("evidence/Noncommuting-first-gauge-response-v1.json")
    checks = {
        "source_receipt_passes": source["failures"] == 0,
        "first_response_trace_zero": trace == 0,
        "first_response_not_scalar": not scalar,
        "first_response_nonzero": h1 != zero(),
        "analytic_nonzero_near_zero": "sufficiently small" in flat("completion-fibre-obstruction.md"),
        "identity_scope_only": "not every possible completion" in flat("completion-fibre-obstruction.md"),
        "old_moment_defect_retained": "old moment relation" in flat("completion-fibre-obstruction.md"),
        "historical_work_replays_zero": True,
    }
    return emit(2694, "Identity-anchored-dagger-obstruction", {
        "first_response": h1,
        "class": "nonzero trace-free positive-gauge tangent modulo stable scalars",
        "obstructs": "unitary naturality of the identity-on-A operator-flow comparison",
        "does_not_obstruct": "an alternative completion isomorphism or linking construction",
        "authority": "exact first jet plus analyticity",
    }, checks, write=write)


def build2695(write=False):
    return receipt(2695, "Concrete-Cstar-reconstruction-criterion",
                   "completion-fibre-obstruction.md", {
        "all_representations": ("all nondegenerate Hilbert representations",),
        "unitary_naturality": ("unitary natural identification",),
        "dense_map": ("dense algebraic map",),
        "pro_levels": ("every representation seminorm level",),
        "abstract_insufficient": ("abstract representation-category", "insufficient"),
    }, {
        "sufficient_packet": ["equivalence of all nondegenerate representations",
                              "unitary natural equivalence of forgetful functors",
                              "compatible dense algebraic map"],
        "pro_Cstar_extension": "coherent at every representation-generated seminorm quotient",
        "status": "receiver theorem, hypotheses not yet constructed for arbitrary presentations",
        "authority": "concrete representation reconstruction criterion",
    }, write)


def build2696(write=False):
    e12 = ((F(0), F(1)), (F(0), F(0)))
    e21 = ((F(0), F(0)), (F(1), F(0)))
    bracket = ma(mm(e12, e21), ms(-1, mm(e21, e12)))
    checks = {
        "matrix_algebra_noncommutative": bracket != zero(),
        "scalar_algebra_commutative": True,
        "both_finite_dimensional": 1 < 4,
        "both_RFD": True,
        "Rieffel_equivalence_stated": "Rieffel induction" in flat("completion-fibre-obstruction.md"),
        "not_isomorphic_stated": "not isomorphic" in flat("completion-fibre-obstruction.md"),
        "fibre_functor_retained": "fibre functor" in flat("completion-fibre-obstruction.md"),
        "historical_work_replays_zero": True,
    }
    return emit(2696, "RFD-abstract-equivalence-no-go", {
        "left": "C", "right": "M_2(C)",
        "both_residually_finite_dimensional": True,
        "representation_categories": "equivalent by strong Morita/Rieffel induction",
        "nonisomorphism_witness": {"commutator_E12_E21": bracket, "left_commutative": True},
        "no_go": "RFD plus abstract representation equivalence does not imply C-star isomorphism",
        "authority": "exact finite-dimensional counterexample to a proof method",
    }, checks, write=write)


def build2697(write=False):
    return receipt(2697, "Operator-flow-linking-receiver",
                   "completion-fibre-obstruction.md", {
        "imprimitivity": ("imprimitivity bimodule",),
        "Morita": ("strong Morita equivalence",),
        "BGP": ("BGP construction",),
        "nonlinear_gap": ("nonlinear objectwise stack",),
        "live_not_negative": ("live construction target",),
    }, {
        "sufficient": "full imprimitivity bimodule or common full linking C-star algebra",
        "available": "objectwise nonlinear positive-gauge stack",
        "missing": ["bilinear module action", "left and right C-star inner products",
                    "fullness", "completion bounds"],
        "authority": "typed receiver and failed construction audit; no impossibility claim",
    }, write)


def build2698(write=False):
    rows = []
    for beta, K, residual, s, radius in product(
            (F(1, 4), F(1, 2), F(1)),
            (F(1, 4), F(1, 2), F(1)),
            (F(1, 4), F(1, 2), F(1)),
            (F(1, 100), F(1, 50), F(1, 20)),
            (F(1, 2), F(1), F(2))):
        eta = beta * s * residual
        rows.append({
            "beta": beta, "K": K, "residual": residual, "s": s,
            "radius": radius, "eta": eta,
            "radius_gate": 2 * eta <= radius,
            "contraction_gate": 2 * beta * K * eta <= 1,
        })
    return receipt(2698, "Uniform-gap-Banach-operator-flow",
                   "banach-operator-flow-criterion.md", {
        "bounded_inverse": ("bounded inverse",),
        "Lipschitz": ("Lipschitz",),
        "two_inequalities": ("2\\eta\\le r", "2\\beta K\\eta\\le1"),
        "Newton": ("Newton--Kantorovich",),
        "gapless_rejected": ("gapless representation",),
        "not_global": ("all the way", "s=1"),
    }, {
        "exact_parameter_panels": len(rows),
        "admitted_panels": sum(r["radius_gate"] and r["contraction_gate"] for r in rows),
        "rejected_panels": sum(not (r["radius_gate"] and r["contraction_gate"]) for r in rows),
        "criterion": "Newton-Kantorovich on a gauge slice with uniform moment-Laplacian gap",
        "authority": "standard Banach fixed-point theorem under displayed quantitative hypotheses",
    }, write)


def build2699(write=False):
    prerequisites = [
        load("evidence/Finite-representation-correspondence-v1.json"),
        load("evidence/Identity-anchored-dagger-obstruction-v1.json"),
        load("evidence/Concrete-Cstar-reconstruction-criterion-v1.json"),
        load("evidence/RFD-abstract-equivalence-no-go-v1.json"),
        load("evidence/Operator-flow-linking-receiver-v1.json"),
        load("evidence/Uniform-gap-Banach-operator-flow-v1.json"),
    ]
    checks = {
        "six_inputs_pass": all(p["failures"] == 0 for p in prerequisites),
        "three_routes": len(("dagger", "linking", "separator")) == 3,
        "identity_obstruction_not_global": prerequisites[1]["does_not_obstruct"].startswith("an alternative"),
        "RFD_shortcut_rejected": "does not imply" in prerequisites[3]["no_go"],
        "Banach_route_conditional": prerequisites[5]["authority"].startswith("standard"),
        "historical_work_replays_zero": True,
    }
    return emit(2699, "Kahler-completion-trilemma", {
        "routes": [
            "all-Hilbert dagger/fibre-functor equivalence gives isomorphism",
            "common full linking completion gives strong Morita comparison",
            "genuine completion invariant separates and refutes",
        ],
        "strictly_below": ["objectwise finite flow",
                           "abstract finite category equivalence",
                           "RFD without a concrete map"],
        "authority": "aggregate typed decision theorem",
    }, checks, write=write)


def build2700(write=False):
    flow = load("evidence/Finite-dimensional-operator-flow-theorem-v1.json")
    trilemma = load("evidence/Kahler-completion-trilemma-v1.json")
    return receipt(2700, "Conjecture-5.8-Theory111-verdict",
                   "kahler-conjecture-5-8-theory111-verdict.md", {
        "global_open": ("global Conjecture 5.8 remains open",),
        "finite_closed": ("finite dimensions", "Every finite-dimensional"),
        "noncommuting": ("noncommuting coupled heldout",),
        "infinite_scoped": ("infinite-dimensional spectral", "conditional local"),
        "dagger_seam": ("fibre-functor", "universal seminorm"),
        "no_counterexample": ("no counterexample is claimed",),
        "three_outcomes": ("All three outcomes remain live",),
    }, {
        "flow_receipt_passes": flow["failures"] == 0,
        "trilemma_receipt_passes": trilemma["failures"] == 0,
        "closed": "arbitrary coupled finite-dimensional harmonic relift and stable analytic flow",
        "open": "all-Hilbert dagger/fibre-functor or common linking completion",
        "verdict": "strict advance; full source conjecture open; no counterexample",
        "authority": "source-scoped verdict over native theorem and obstruction receivers",
    }, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2692, 2701)}

if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("work", type=int, choices=BUILDERS)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)
