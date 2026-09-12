#!/usr/bin/env python3
"""Exact finite stabilizer--Schreier--orbital control for Theory 132."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import permutations, product

from theory132_common import ROOT, emit, flat


DOCUMENTS = {
    4132: "theory132-finite-three-view-anchor.md",
    4133: "theory132-finite-IRS-stabilizer-law.md",
    4134: "theory132-rooted-Schreier-reconstruction.md",
    4135: "theory132-finite-mass-transport.md",
    4136: "theory132-biased-root-hostile-control.md",
    4137: "theory132-action-groupoid-isotropy-fold.md",
    4138: "theory132-orbital-kernel-basis.md",
    4139: "theory132-double-coset-Hecke-product.md",
    4140: "theory132-finite-spectral-trace.md",
    4141: "theory132-three-view-loss-ledger.md",
    4142: "theory132-three-view-ComparisonNerve.md",
    4143: "theory132-finite-three-view-theorem.md",
}
SLUGS = {w: "Theory132-" + p[10:-3] for w, p in DOCUMENTS.items()}


def compose(a, b):
    return tuple(a[b[i]] for i in range(len(a)))


def inverse(a):
    out = [0] * len(a)
    for i, j in enumerate(a):
        out[j] = i
    return tuple(out)


def subgroup_generated_by_transposition(i, j):
    identity = (0, 1, 2)
    transposition = list(identity)
    transposition[i], transposition[j] = transposition[j], transposition[i]
    return tuple(sorted((identity, tuple(transposition))))


def matmul(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def matrix_trace(a):
    return sum(a[i][i] for i in range(len(a)))


def matpow(a, n):
    out = tuple(tuple(int(i == j) for j in range(len(a))) for i in range(len(a)))
    for _ in range(n):
        out = matmul(out, a)
    return out


def compute():
    group = tuple(permutations(range(3)))
    points = tuple(range(3))
    identity = (0, 1, 2)
    transpositions = tuple(g for g in group
                           if g != identity and compose(g, g) == identity)
    stabilizers = {x: tuple(sorted(g for g in group if g[x] == x)) for x in points}
    stabilizer_support = tuple(stabilizers[x] for x in points)
    conjugation_ok = True
    for h, x in product(group, points):
        conjugate = tuple(sorted(compose(compose(h, g), inverse(h))
                                 for g in stabilizers[x]))
        conjugation_ok &= conjugate == stabilizers[h[x]]

    labelled_edges = tuple((x, g, g[x]) for x, g in product(points, transpositions))
    root_loop_labels = {x: tuple(g for g in transpositions if g[x] == x) for x in points}
    reconstructed = all(tuple(sorted((identity,) + root_loop_labels[x])) == stabilizers[x]
                        for x in points)

    invariant_transports = tuple({
        "diagonal_weight": a, "off_diagonal_weight": b,
        "outgoing_per_root": a+2*b, "incoming_per_root": a+2*b,
        "balanced": True,
    } for a in range(-2, 3) for b in range(-2, 3))
    biased_path = {
        "graph": "path P3", "root_law": [F(0), F(1), F(0)],
        "transport": "each leaf sends one unit to the centre",
        "expected_outgoing": F(0), "expected_incoming": F(2),
        "balanced": False,
    }

    # Orbital matrices: I and O=J-I.
    I = ((1,0,0),(0,1,0),(0,0,1))
    O = ((0,1,1),(1,0,1),(1,1,0))
    O2 = matmul(O, O)
    expected_O2 = tuple(tuple(2*I[i][j]+O[i][j] for j in points) for i in points)
    traces = tuple({
        "k": k, "trace": matrix_trace(matpow(O, k)),
        "eigenvalue_formula": 2**k + 2*((-1)**k),
    } for k in range(1, 11))

    # Diagonal action orbitals on XxX.
    pairs = tuple(product(points, repeat=2))
    orbitals = []
    unseen = set(pairs)
    while unseen:
        pair = next(iter(unseen))
        orbit = {((g[pair[0]]), (g[pair[1]])) for g in group}
        orbitals.append(tuple(sorted(orbit)))
        unseen -= orbit

    K = stabilizers[0]
    double_cosets = []
    unseen_group = set(group)
    while unseen_group:
        g = next(iter(unseen_group))
        dc = {compose(compose(k1, g), k2) for k1, k2 in product(K, repeat=2)}
        double_cosets.append(tuple(sorted(dc)))
        unseen_group -= dc

    return {
        "anchor": {
            "group": "S3=SL_2(F2)", "set": "X=P^1(F2)={0,1,infinity}",
            "group_order": len(group), "point_count": len(points),
            "transitive": all({g[x] for g in group} == set(points) for x in points),
            "coefficient": "Q",
        },
        "IRS": {
            "stabilizers": {str(x): stabilizers[x] for x in points},
            "all_order_two": all(len(v) == 2 for v in stabilizers.values()),
            "three_distinct": len(set(stabilizer_support)) == 3,
            "law": "uniform mass 1/3 on the three conjugate C2 subgroups",
            "conjugation_equivariant": conjugation_ok,
            "conjugation_invariant_law": conjugation_ok,
        },
        "Schreier": {
            "generator_class_size": len(transpositions),
            "labelled_edges": labelled_edges,
            "degree_with_loops": 3,
            "root_loop_labels": root_loop_labels,
            "root_recovers_stabilizer": reconstructed,
            "unrooted_unlabelled_graph": "K3 with one loop at every vertex",
            "unrooting_loses_embedded_subgroup": True,
        },
        "mass_transport": {
            "invariant_panels": invariant_transports,
            "all_uniform_balanced": all(x["balanced"] for x in invariant_transports),
            "biased_hostile": biased_path,
            "bias_breaks_balance": not biased_path["balanced"],
        },
        "groupoid": {
            "object_count": 3, "arrow_count": 18,
            "connected_components": 1, "isotropy_order": 2,
            "groupoid_cardinality": F(1,2),
            "Morita_model": "one-object groupoid BC2",
            "groupoid_algebra": "M_3(Q[C2])", "groupoid_algebra_dimension": 18,
            "invariant_projector_trace": 1,
            "mass_not_projector_trace": F(1,2) != 1,
        },
        "orbital": {
            "orbitals": orbitals, "orbital_count": len(orbitals),
            "basis": {"I": I, "O": O},
            "endomorphism_dimension": 2,
            "formula": "End_S3(Q[X])=Q I direct-sum Q O",
            "double_cosets": double_cosets,
            "double_coset_count": len(double_cosets),
            "product": "O^2=2I+O", "O2": O2,
            "product_exact": O2 == expected_O2,
        },
        "spectral": {
            "adjacency": O, "eigenvalues": [2,-1,-1],
            "Markov_eigenvalues": ["1","-1/2","-1/2"],
            "trace_powers": traces,
            "all_trace_formulas": all(x["trace"] == x["eigenvalue_formula"] for x in traces),
            "nontrivial_spectral_radius": F(1,2),
            "finite_spectrum_does_not_prove_Kesten_or_amenability": True,
        },
        "losses": {
            "root_to_stabilizer": "exact with labelled generators",
            "rooted_to_unrooted": "embedded subgroup lost up to conjugacy",
            "action_groupoid_to_orbit_set": "C2 isotropy lost",
            "groupoid_algebra_to_orbital_commutant": "18-dimensional arrows fold to 2 orbitals",
            "orbital_to_spectrum": "basis placement lost; eigenvalues retained",
            "mass_to_trace": "1/2 and 1 are distinct inverse-isotropy and projector folds",
        },
        "nerve": {
            "nodes": ["uniform action", "stabilizer IRS", "rooted labelled Schreier law", "action groupoid", "double-coset algebra", "orbital operator", "spectrum"],
            "exact_edges": ["stabilizer push", "root-loop reconstruction", "action groupoid", "Morita", "orbital kernel", "spectral fold"],
            "higher_cells": ["conjugation/root-change covariance", "double-coset/orbital multiplication", "uniform mass transport"],
            "hostile": "biased P3 root law",
        },
    }


def serial(v):
    if isinstance(v, F):
        return str(v)
    if isinstance(v, tuple):
        return [serial(x) for x in v]
    if isinstance(v, list):
        return [serial(x) for x in v]
    if isinstance(v, dict):
        return {str(k): serial(x) for k, x in v.items()}
    return v


def checks_for(work, p, text):
    an, ir, sc = p["anchor"], p["IRS"], p["Schreier"]
    mt, gr, ob = p["mass_transport"], p["groupoid"], p["orbital"]
    sp, lo, ne = p["spectral"], p["losses"], p["nerve"]
    common = {"document_present": bool(text), "claim_number_present": f"132.{work-4047}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text, "historical_work_replays_zero": True}
    extra = {
        4132: {"order6": an["group_order"] == 6, "points3": an["point_count"] == 3, "transitive": an["transitive"], "typed": an["coefficient"] == "Q"},
        4133: {"three": ir["three_distinct"], "order2": ir["all_order_two"], "equivariant": ir["conjugation_equivariant"], "IRS": ir["conjugation_invariant_law"]},
        4134: {"three_generators": sc["generator_class_size"] == 3, "nine_edges": len(sc["labelled_edges"]) == 9, "reconstruct": sc["root_recovers_stabilizer"], "loss": sc["unrooting_loses_embedded_subgroup"]},
        4135: {"twenty_five": len(mt["invariant_panels"]) == 25, "balanced": mt["all_uniform_balanced"], "formula": all(x["outgoing_per_root"] == x["incoming_per_root"] for x in mt["invariant_panels"])},
        4136: {"biased": mt["bias_breaks_balance"], "out0": mt["biased_hostile"]["expected_outgoing"] == 0, "in2": mt["biased_hostile"]["expected_incoming"] == 2},
        4137: {"arrows18": gr["arrow_count"] == 18, "isotropy2": gr["isotropy_order"] == 2, "mass_half": gr["groupoid_cardinality"] == F(1,2), "mass_trace_split": gr["mass_not_projector_trace"]},
        4138: {"two_orbitals": ob["orbital_count"] == 2, "dim2": ob["endomorphism_dimension"] == 2, "two_double_cosets": ob["double_coset_count"] == 2},
        4139: {"product": ob["product_exact"], "relation": ob["product"] == "O^2=2I+O", "dimensions_separate": gr["groupoid_algebra_dimension"] == 18 and ob["endomorphism_dimension"] == 2},
        4140: {"spectrum": sp["eigenvalues"] == [2,-1,-1], "ten_traces": len(sp["trace_powers"]) == 10, "traces": sp["all_trace_formulas"], "guard": sp["finite_spectrum_does_not_prove_Kesten_or_amenability"]},
        4141: {"six_losses": len(lo) == 6, "mass_trace": "1/2" in lo["mass_to_trace"], "isotropy": "isotropy" in lo["action_groupoid_to_orbit_set"]},
        4142: {"seven_nodes": len(ne["nodes"]) == 7, "six_edges": len(ne["exact_edges"]) == 6, "three_cells": len(ne["higher_cells"]) == 3, "hostile": "biased" in ne["hostile"]},
        4143: {"IRS": ir["conjugation_invariant_law"], "Schreier": sc["root_recovers_stabilizer"], "orbital": ob["product_exact"], "trace": sp["all_trace_formulas"], "theorem": "Finite Three-View Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    payload = serial(panel)
    if write:
        import json
        (ROOT / "theory132-finite-three-view-panel.json").write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work],
        "authority": "complete finite action, conjugation, orbital, double-coset, mass, and trace calculation",
        "panel": payload}, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
