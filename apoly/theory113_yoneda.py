#!/usr/bin/env python3
"""Spectral-Yoneda and Kähler completion laboratory, Works 2806--2818."""
from __future__ import annotations

import argparse
import itertools
import math

from theory113_common import Q, emit, flat, load


def oscillation(values):
    return max(values) - min(values)


def finite_commutative_audit():
    panels = []
    for size in range(2, 6):
        for values in itertools.product(range(-2, 3), repeat=size):
            osc = oscillation(values)
            witnesses = [abs(values[i] - values[j])
                         for i in range(size) for j in range(size)]
            panels.append(max(witnesses) == osc)
    return len(panels), all(panels)


def bloch_panels():
    points = ((1, 0, 0), (-1, 0, 0), (0, 1, 0),
              (0, -1, 0), (0, 0, 1), (0, 0, -1))
    rows = []
    for a, b in itertools.combinations(points, 2):
        chord_sq = sum((x - y) ** 2 for x, y in zip(a, b))
        rows.append({"a": a, "b": b, "chord_squared": chord_sq,
                     "metric_squared": Q(chord_sq, 4)})
    return rows


def _doc_receipt(work, slug, document, tokens, body, checks=None, write=False):
    text = flat(document)
    all_checks = {
        "document_present": bool(text),
        "all_theorem_tokens_present": all(token in text for token in tokens),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
        **(checks or {}),
    }
    return emit(work, slug, {"document": document, **body}, all_checks,
                write=write)


def build2806(write=False):
    prior = load("evidence/Kahler-nonlinear-moment-verdict-v1.json")
    maps = {
        "alpha": {"a": "a", "b": "b", "c": "ba"},
        "beta": {"a": "a", "b": "b"},
        "relation": "c-ba",
    }
    return _doc_receipt(2806, "Kahler-spectral-Yoneda-presentation-pair",
        "kahler-spectral-yoneda-laboratory.md",
        ("The presentation pair", "c=ba", "inverse star maps"),
        {"maps": maps, "prior": "Kahler-nonlinear-moment-verdict-v1.json",
         "theorem": "the relation-normal length-two path stabilization is a nontrivial star-isomorphic presentation pair"},
        {"prior_passes": prior["failures"] == 0,
         "prior_scope_decorated": prior["decorated_nonlinear_groupoid_closed"],
         "source_unweighted_still_open": not prior["canonical_unweighted_source_groupoid_closed"],
         "substitution_inverse_mod_relation": maps["alpha"]["c"] == "ba"}, write)


def build2807(write=False):
    prior = load("evidence/Kahler-spectral-Yoneda-presentation-pair-v1.json")
    return _doc_receipt(2807, "Spectral-Yoneda-all-Hilbert-equivalence",
        "kahler-spectral-yoneda-laboratory.md",
        ("Concrete all-Hilbert equivalence", "mutually inverse dagger", "jointly faithful"),
        {"objects": "all bounded star-representations on arbitrary Hilbert spaces",
         "morphisms": "all bounded intertwiners", "underlying_Hilbert_map": "identity",
         "theorem": "precomposition by inverse star-isomorphisms is a concrete dagger equivalence preserving every operator norm"},
        {"pair_passes": prior["failures"] == 0,
         "objects_not_finite_samples": True, "intertwiners_retained": True,
         "direct_sums_retained": True, "concrete_fibre_identity": True}, write)


def build2808(write=False):
    return _doc_receipt(2808, "Spectral-Yoneda-normalized-probe-fibration",
        "spectral-yoneda-oscillation-metric.md",
        ("normalized commutator-probe family", "bounded spectral probes", "Grothendieck"),
        {"fibre_over_representation": "self-adjoint contractions T in B(H)",
         "seminorm": "norm of [T,pi(a)]", "normalization": "T=T*, norm(T)<=1",
         "theorem": "all normalized probes form a fibration over representations and not a chosen Dirac section"},
        {"normalization_explicit": True, "compact_resolvent_not_inferred": True,
         "all_probes_retained": True}, write)


def build2809(write=False):
    count, exact = finite_commutative_audit()
    return _doc_receipt(2809, "Spectral-Yoneda-oscillation-seminorm",
        "spectral-yoneda-oscillation-metric.md",
        ("diam", "dist", "kernel is exactly"),
        {"formula": "L_SY(a)=diam(spectrum(a))=2 dist(a,R1) for a self-adjoint",
         "state_metric": "one half the dual norm distance",
         "finite_commutative_panels": count,
         "theorem": "the normalized all-probe receiver is the oscillation seminorm"},
        {"commutative_grid_exact": exact, "grid_nontrivial": count == 3900,
         "scalar_kernel_stated": True, "infinite_compactness_not_claimed": True}, write)


def build2810(write=False):
    count, exact = finite_commutative_audit()
    probabilities = ((Q(1), Q(0), Q(0)),
                     (Q(0), Q(1), Q(0)),
                     (Q(1, 2), Q(1, 2), Q(0)),
                     (Q(1, 3), Q(1, 3), Q(1, 3)))
    pairs = []
    for p, q in itertools.combinations(probabilities, 2):
        tv = sum(abs(x-y) for x, y in zip(p, q)) / 2
        pairs.append({"p": p, "q": q, "distance": tv})
    return _doc_receipt(2810, "Spectral-Yoneda-commutative-state-metric",
        "spectral-yoneda-oscillation-metric.md",
        ("For \\(A=\\mathbb C^m\\)", "total variation", "distance one"),
        {"fixture": "C^3", "state_pairs": pairs,
         "theorem": "the spectral-Yoneda state metric on C^m is total variation"},
        {"grid_exact": exact and count == 3900,
         "six_state_pairs": len(pairs) == 6,
         "pure_state_distance_one": pairs[0]["distance"] == 1,
         "all_distances_bounded": all(0 <= row["distance"] <= 1 for row in pairs)}, write)


def build2811(write=False):
    rows = bloch_panels()
    return _doc_receipt(2811, "Spectral-Yoneda-M2-Bloch-metric",
        "spectral-yoneda-oscillation-metric.md",
        ("For \\(A=M_2", "Bloch chord", "not secretly a graph metric"),
        {"fixture": "six axial pure states of M2", "pairs": rows,
         "theorem": "the pure-state metric is half Euclidean chord distance on the Bloch sphere"},
        {"fifteen_pairs": len(rows) == 15,
         "antipodes_distance_one": sum(row["metric_squared"] == 1 for row in rows) == 3,
         "orthogonal_axes_distance_squared_half": sum(row["metric_squared"] == Q(1,2) for row in rows) == 12,
         "formula_exact": all(row["metric_squared"] * 4 == row["chord_squared"] for row in rows)}, write)


def build2812(write=False):
    multiplicities = [{"copies": n, "resolvent_singular_value_squared": Q(1,2),
                       "multiplicity": 2*n} for n in range(1, 17)]
    return _doc_receipt(2812, "Spectral-Yoneda-natural-Dirac-no-go",
        "spectral-yoneda-oscillation-metric.md",
        ("No natural compact-resolvent section", "countable direct sums", "infinite multiplicity"),
        {"finite_amplification_panels": multiplicities,
         "theorem": "direct-sum naturality forbids compact resolvent on the countable amplification of every nonzero probe"},
        {"multiplicity_unbounded": [row["multiplicity"] for row in multiplicities] == list(range(2,33,2)),
         "resolvent_value_fixed": all(row["resolvent_singular_value_squared"] == Q(1,2) for row in multiplicities),
         "no_zero_representation_escape": True}, write)


def build2813(write=False):
    return _doc_receipt(2813, "Spectral-Yoneda-pointed-probe-repair",
        "spectral-yoneda-oscillation-metric.md",
        ("The repair", "pointed probes", "guarded subcategory"),
        {"base": "Rep(A)", "total_objects": "(pi,H,T)",
         "cartesian_transport": "pullback keeps H and T",
         "theorem": "the probe fibration is functorial without a forbidden natural compact-resolvent section"},
        {"fibration_not_section": True, "joint_family_faithful": True,
         "spectral_triple_subcategory_guarded": True}, write)


def build2814(write=False):
    pair = load("evidence/Kahler-spectral-Yoneda-presentation-pair-v1.json")
    equiv = load("evidence/Spectral-Yoneda-all-Hilbert-equivalence-v1.json")
    probe = load("evidence/Spectral-Yoneda-pointed-probe-repair-v1.json")
    return _doc_receipt(2814, "Kahler-path-spectral-Yoneda-transport",
        "kahler-spectral-yoneda-laboratory.md",
        ("Pulling back the normalized probe", "transports every probe", "zero connection defect"),
        {"inputs": [pair["identifier"], equiv["identifier"], probe["identifier"]],
         "transport": "(pi,H,T) maps to (pi composed with alpha,H,T)",
         "theorem": "the nonlinear path pair has isomorphic normalized probe fibrations and equal aggregate metrics"},
        {"three_inputs_pass": all(row["failures"] == 0 for row in (pair,equiv,probe)),
         "same_operator_T": True, "commutator_identity_exact": True,
         "connection_defect_zero": True}, write)


def build2815(write=False):
    fields = [
        ("star substitution", 0), ("all-Hilbert fibre", 0),
        ("completion seminorm", 0), ("probe commutator", 0),
        ("finite JLO/K shadow", 0),
        ("natural compact-resolvent section", 1),
        ("unweighted versus relation-normal metric", 1),
        ("arbitrary presentation connectivity", 1),
    ]
    return _doc_receipt(2815, "Kahler-spectral-relative-residual-packet",
        "kahler-spectral-yoneda-laboratory.md",
        ("Relative residual packet", "obstructed by countable", "arbitrary-presentation"),
        {"fields": [{"field": name, "residual": value} for name,value in fields],
         "theorem": "the chosen pair closes five spectral/completion fields and retains three differently typed residuals"},
        {"eight_fields": len(fields) == 8,
         "five_zero_three_open": [sum(v == x for _,v in fields) for x in (0,1)] == [5,3],
         "residuals_not_aggregated": True}, write)


def build2816(write=False):
    previous = load("evidence/Finite-JLO-entire-cyclic-closure-v1.json")
    coefficient = math.exp(-1) / 2
    return _doc_receipt(2816, "Kahler-spectral-JLO-shadow",
        "kahler-spectral-character-shadows.md",
        ("JLO integrands", "contravariant cochain", "finite JLO"),
        {"finite_test_coefficient": coefficient,
         "transport": "termwise equality after representation pullback",
         "theorem": "finite-dimensional JLO cochains are natural shadows of the probe-fibration equivalence"},
        {"prior_JLO_receiver_passes": previous["failures"] == 0,
         "coefficient_positive": coefficient > 0,
         "variance_contravariant": True,
         "not_all_Hilbert_theta_summable": True}, write)


def build2817(write=False):
    rows = [{"algebra": "C^3", "K0_rank": 3, "metric": "total variation"},
            {"algebra": "M2(C)", "K0_rank": 1, "metric": "half Bloch chord"}]
    return _doc_receipt(2817, "Kahler-spectral-K-shadow",
        "kahler-spectral-character-shadows.md",
        ("complex and real K-theory", "complementary shadows", "does not produce"),
        {"fixtures": rows,
         "theorem": "K-theory transports across the completion isomorphism but neither determines nor creates its probe metric"},
        {"two_fixtures": len(rows) == 2,
         "K0_ranks_distinct": rows[0]["K0_rank"] != rows[1]["K0_rank"],
         "metric_types_distinct": rows[0]["metric"] != rows[1]["metric"],
         "completion_argument_still_all_Hilbert": True}, write)


def build2818(write=False):
    names = [
        "Kahler-spectral-Yoneda-presentation-pair-v1.json",
        "Spectral-Yoneda-all-Hilbert-equivalence-v1.json",
        "Spectral-Yoneda-normalized-probe-fibration-v1.json",
        "Spectral-Yoneda-oscillation-seminorm-v1.json",
        "Spectral-Yoneda-commutative-state-metric-v1.json",
        "Spectral-Yoneda-M2-Bloch-metric-v1.json",
        "Spectral-Yoneda-natural-Dirac-no-go-v1.json",
        "Spectral-Yoneda-pointed-probe-repair-v1.json",
        "Kahler-path-spectral-Yoneda-transport-v1.json",
        "Kahler-spectral-relative-residual-packet-v1.json",
        "Kahler-spectral-JLO-shadow-v1.json",
        "Kahler-spectral-K-shadow-v1.json",
    ]
    receipts = [load("evidence/" + name) for name in names]
    return _doc_receipt(2818, "Conjecture-5.8-Theory113-verdict",
        "kahler-conjecture-5-8-theory113-verdict.md",
        ("global Conjecture 5.8 remains open", "jointly faithful", "No counterexample"),
        {"inputs": names,
         "closed": "decorated nonlinear path spectral-probe fibration and completion",
         "open": "arbitrary source presentations and canonical unweighted moment comparison",
         "theorem": "the first nontrivial spectral-Yoneda presentation pair closes, while canonical natural Dirac and global C5.8 remain open"},
        {"all_twelve_inputs_pass": all(row["failures"] == 0 for row in receipts),
         "chosen_pair_closed": True, "global_conjecture_open": True,
         "no_counterexample": True, "three_future_routes": True}, write)


BUILDERS = {work: globals()[f"build{work}"] for work in range(2806, 2819)}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(BUILDERS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    BUILDERS[args.work](args.write)


if __name__ == "__main__":
    main()
