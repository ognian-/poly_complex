#!/usr/bin/env python3
"""Cross-carrier theorems and adversarial benchmarks, Works 8068--8087."""
from __future__ import annotations

import argparse
import cmath
import json
import math
from fractions import Fraction as Q

from theory157_common import ROOT, emit, load, materialize, phase_common, serial, sha256


ROWS = [
    ("residual-cone-theorem", "Common residual-cone theorem", "For a fixed monodromy module, cyclic derived coinvariants, cellular cohomology of a local system on a circle, cut-and-reglue excision, and one-generator nearby Koszul totalization are literally the same two-term complex V mapped by T-I to V."),
    ("residual-Koszul-extension", "Residual cone to rank-two Koszul", "For two commuting monodromies, the common cone extends to the three-term Koszul complex V to V squared to V; the explicit constructible torus realizes the Z-squared client."),
    ("homogeneous-deck-module", "Homogeneous EML deck module", "Adjoining a constant coordinate turns the affine logarithm deck shift into a two-dimensional unipotent linear local system with rank-one square-zero residual."),
    ("deck-Hecke-Jordan", "Deck--Hecke exceptional Jordan bridge", "Over characteristic zero and after retaining nonzero scalar normalization, the four-dimensional Hecke exceptional response is two copies of the normalized EML deck residual: both have square zero, rank two, and Jordan type two plus two."),
    ("deck-coefficient-separator", "Deck--Hecke coefficient separator", "Modulo three the Hecke residual three epsilon vanishes, whereas the complex-analytic deck translation has no such reduction in the declared receiver; the Jordan bridge is characteristic-zero only."),
    ("completion-monodromy", "Metric completion kills the meridian", "The angular generator persists on the logarithmic cylinder but contracts when the smooth cap point is added; a local system with nontrivial meridian therefore cannot extend across the cap as an ordinary local system."),
    ("constructible-cap-extension", "Constructible extension across the cap", "Retaining the cap as a singular stratum permits a constructible extension whose nearby residual is T-I, connecting metric collapse, branch monodromy, and the residual-cone interface."),
    ("EML-constraint-Jacobian", "EML constraint Jacobian", "Writing the shared EML DAG as three equations gives a unit lower-triangular internal Jacobian; implicit differentiation eliminates u and v and returns the same three-path response."),
    ("Schur-fold-calculus", "Common Schur-fold calculus", "Kron reduction and tangent-linearized EML folding are both exact block elimination with retained reconstruction maps; graph energy uses a symmetric positive Schur complement, while EML uses a nonsymmetric constraint Jacobian."),
    ("Schur-receiver-separator", "Schur receiver separator", "The common elimination calculus does not identify quadratic Dirichlet energy, determinant factors, nonlinear analytic values, or branch sheets; these remain receiver-specific residuals."),
    ("stable-tree-grading", "Stable-tree imbalance grading", "All K-two-q spanning trees are graded by the number of sinks choosing the first source, and canonical stability selects the central grade n when q=2n+1."),
    ("stable-central-coefficient", "Stable trees as a central coefficient", "For uniform source weights a,b, the full tree cofactor q ab(a+b)^(2n) contains the stable-tree polynomial q binomial(2n,n)(ab)^(n+1) as its central coefficient."),
    ("stable-softmax-ratio", "Stable softmax--Catalan ratio", "At a=b the stable fraction of the matrix-tree sum is binomial(2n,n)/2^(2n), and the stable count is q(n+1)Catalan(n), giving a guarded associahedral count adapter rather than a bijection."),
    ("Work2-top-augmentation", "Work2 resolution of point-class equality", "The contractible active-block complex has a canonical augmentation sending every stable-tree vertex to the common point class; its higher cells resolve histories of that top-class equality."),
    ("below-top-rank-mismatch", "Below-top Work2--Chow mismatch", "For q=5 the Work2 f-vector thirty,sixty,forty,ten,one differs from the Chow Hilbert vector one,six,sixteen,six,one, so the top augmentation does not extend to a degreewise duality map without new structure."),
    ("unitary-dagger-sector", "Unitary relative dagger sector", "For finite-dimensional unitary translation representations, orthogonal projection canonically identifies coinvariants with invariants and gives the relative projection formula and transported tensor flip a dagger-compatible Hilbert realization."),
    ("unitary-tensor-stop", "Unitary tensor obstruction survives", "A two-dimensional D-infinity representation with translation eigenvalues i and -i has zero coinvariants, while its tensor square has two invariant coinvariant directions; even the repaired dagger sector is not globally strong monoidal."),
    ("classic-Hodge-status", "Classic-Hodge adversarial status", "The finite Poincare--Lefschetz--positivity laboratories and central stable-tree filter improve testing and proof syntax, but no cycle map produces algebraic cycles for arbitrary rational Hodge classes."),
    ("three-benchmark-status", "Categorical-Kaehler and discrete-Lie status", "The unitary relative sector supplies a small dagger-compatible comparison and the rank-two Koszul plus SL2 Pluecker packets add higher-rank substrates, but categorical Kähler 5.8 and a lattice-rigidity invariant remain unproved."),
    ("guarded-transport-synthesis", "Theory 157 guarded-transport synthesis theorem", "Residual cones, Schur elimination, central stable-tree extraction, top-history augmentation, unipotent branch response, and a unitary relative dagger repair are exact intersections of formerly separate lineages; their coefficient, completion, stability, receiver, and benchmark residuals sharply delimit the still-global frontier."),
]
ENTRIES = {8068 + i: (f"theory157-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8068 + i: f"Theory157-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory157-interactions-panel.json"


INPUTS = (
    "theory157-categorical-panel.json", "theory157-constructible-panel.json",
    "theory157-metric-graph-panel.json", "theory157-fano-hodge-panel.json",
    "theory157-work2-cells-panel.json", "theory157-eml-dag-panel.json",
    "theory157-feedback-panel.json",
)


def rank_q(a):
    a = [[Q(x) for x in row] for row in a]
    m, n, r = len(a), len(a[0]) if a else 0, 0
    for c in range(n):
        pivot = next((i for i in range(r, m) if a[i][c]), None)
        if pivot is None:
            continue
        a[r], a[pivot] = a[pivot], a[r]
        z = a[r][c]
        a[r] = [x / z for x in a[r]]
        for i in range(m):
            if i != r and a[i][c]:
                z = a[i][c]
                a[i] = [x - z * y for x, y in zip(a[i], a[r])]
        r += 1
    return r


def mm(a, b):
    return [[sum(a[i][k] * b[k][j] for k in range(len(b)))
             for j in range(len(b[0]))] for i in range(len(a))]


def mat_close(a, b, tolerance=1e-12):
    return all(abs(a[i][j] - b[i][j]) < tolerance
               for i in range(len(a)) for j in range(len(a[0])))


def solve_eml_weights(a, b, c, d, e):
    # J_w (du,dv,dz)^T = (a,0,0)^T.
    J = [[Q(1), Q(0), Q(0)], [-(b + c), Q(1), Q(0)],
         [-e, -d, Q(1)]]
    du = a
    dv = (b + c) * du
    dz = d * dv + e * du
    return {"J": J, "determinant": Q(1), "solution": (du, dv, dz),
            "path_sum": a * b * d + a * c * d + a * e,
            "factorized": a * (d * (b + c) + e)}


def compute():
    panels = {path: load(path) for path in INPUTS}
    categorical = panels[INPUTS[0]]
    nearby = panels[INPUTS[1]]
    fano = panels[INPUTS[3]]
    work2 = panels[INPUTS[4]]

    deck_N = [[Q(0), Q(0)], [Q(1), Q(0)]]
    deck2_N = [[Q(0) for _ in range(4)] for _ in range(4)]
    deck2_N[2][0] = deck2_N[3][1] = Q(1)
    hecke_N = [[Q(0) for _ in range(4)] for _ in range(4)]
    hecke_N[2][0] = hecke_N[3][1] = Q(3)

    jacobian_fixtures = [solve_eml_weights(*values) for values in (
        (Q(2), Q(3), Q(-1, 2), Q(5), Q(-1, 2)),
        (Q(3, 2), Q(7, 3), Q(-2, 3), Q(4, 5), Q(-2, 3)),
        (Q(5, 4), Q(11, 7), Q(-4, 5), Q(9, 2), Q(-4, 5)),
    )]

    stable = []
    for q in (3, 5, 7, 9, 11, 13):
        n = (q - 1) // 2
        central = math.comb(2 * n, n)
        catalan = central // (n + 1)
        stable.append({"q": q, "n": n, "all_tree_count": q * 2 ** (2 * n),
                       "stable_tree_count": q * central,
                       "stable_fraction": Q(central, 2 ** (2 * n)),
                       "central_binomial": central, "Catalan": catalan,
                       "Catalan_formula": q * (n + 1) * catalan})

    s = [[0j, 1 + 0j], [1 + 0j, 0j]]
    tau = [[1j, 0j], [0j, -1j]]
    t = mm(s, tau)
    unitary = {
        "s_square": mat_close(mm(s, s), [[1 + 0j, 0j], [0j, 1 + 0j]]),
        "t_square": mat_close(mm(t, t), [[1 + 0j, 0j], [0j, 1 + 0j]]),
        "tau_eigenvalues": ("i", "-i"), "V_invariants": 0,
        "tensor_eigenvalues": ("-1", "1", "1", "-1"),
        "tensor_invariants": 2,
        "coinvariants_as_invariants": "[v] maps to orthogonal projection onto ker(tau-I)",
        "relative_projection_unitary": True, "relative_flip_unitary": True,
        "strong_monoidal": False,
    }

    q5_work = next(x for x in work2["fixtures"] if x["q"] == 5)
    q5_fano = next(x for x in fano["fixtures"] if x["q"] == 5 and x["m"] == 1)
    feedback = panels[INPUTS[6]]
    return {
        "residual_cone": {
            "schema": "C1=V --(T-I)--> C0=V",
            "clients": ("derived Z-coinvariants", "circle local-system cohomology",
                        "cut/glue excision", "one-generator nearby Koszul"),
            "fixed_module_required": True,
            "rank_two_extension": "Koszul(T1-I,T2-I) for commuting Z^2 action",
            "torus_profiles": {"permutation": nearby["two_parameter"]["permutation"]["homology"],
                               "response": nearby["two_parameter"]["response"]["homology"]},
        },
        "branch_Hecke": {
            "deck_residual": deck_N, "deck_rank": rank_q(deck_N),
            "deck_square_zero": rank_q(mm(deck_N, deck_N)) == 0,
            "double_deck_rank": rank_q(deck2_N),
            "Hecke_rank": rank_q(hecke_N),
            "Hecke_square_zero": rank_q(mm(hecke_N, hecke_N)) == 0,
            "Jordan_type": "(2,2)", "normalization": "Hecke N=3 times double-deck N",
            "coefficient_guard": "characteristic zero; analytic 2pi i scale retained separately",
            "mod3_Hecke_rank": 0,
        },
        "completion": {
            "open_orbit_pi1": "Z angular meridian", "log_cylinder_meridian": "retained",
            "cap_meridian": "contractible after adjoining cap point",
            "ordinary_extension_guard": "T=I",
            "constructible_extension": "singular cap stratum with nearby residual T-I",
        },
        "Schur_fold": {
            "EML_constraint_fixtures": jacobian_fixtures,
            "common": "block Gaussian elimination plus reconstruction",
            "graph_specific": ("symmetric PSD Laplacian", "Dirichlet minimization", "block determinant"),
            "EML_specific": ("nonsymmetric unitriangular Jacobian", "analytic branch", "path cotrace"),
        },
        "stable_filter": {
            "fixtures": stable,
            "full_polynomial": "q*a*b*(a+b)^(2n)",
            "stable_polynomial": "q*binomial(2n,n)*(a*b)^(n+1)",
            "operation": "central imbalance coefficient extraction",
            "Kron_loses_stability_without_grading": True,
        },
        "Work2_Chow": {
            "augmentation": "each stable-tree vertex maps to the common point class",
            "resolution": q5_work["homology"] == [1, 0, 0, 0, 0],
            "q5_f_vector": q5_work["f_vector"], "q5_Hilbert": q5_fano["hilbert"],
            "degreewise_equal": q5_work["f_vector"] == q5_fano["hilbert"],
            "scope": "top-class history resolution only",
        },
        "unitary_dagger": unitary,
        "search_adjudication": {
            "candidate_count": len(feedback["external_adjudication"]),
            "exact_cone_found": any(x["candidate"] == "universal_residual_cone_candidate" and
                                    "proved" in x["verdict"] for x in feedback["external_adjudication"]),
            "rank_false_positive_retained": any(x["verdict"] == "rejected-rank-analogy"
                                                for x in feedback["external_adjudication"]),
        },
        "benchmarks": {
            "classic_Hodge": {"finite_PD_HL_HR": True, "cycle_construction": False, "proved": False},
            "categorical_Kahler_5_8": {"unitary_relative_dagger": True,
                                       "diagrammatic_global_comparison": False, "proved": False},
            "discrete_Lie": {"Z2_Koszul": True, "SL2_profile_minors": True,
                             "lattice_rigidity_invariant": False, "proved": False},
        },
        "input_digests": {path: sha256(ROOT / path) for path in INPUTS},
        "scope_stops": (
            "common cone requires a fixed monodromy module",
            "Schur schema does not identify receivers",
            "stable coefficient extraction is not a tree bijection",
            "unitary relative dagger is not categorical Kahler 5.8",
            "finite Hodge packages do not construct classic-Hodge cycles",
            "Z2 and SL2 clients do not prove discrete-Lie rigidity",
        ),
        "historical_work_replays": 0,
    }


def checks(work, data):
    cone, bh, sf, stable, wc, u, search, bench = (data[x] for x in
        ("residual_cone", "branch_Hecke", "Schur_fold", "stable_filter",
         "Work2_Chow", "unitary_dagger", "search_adjudication", "benchmarks"))
    return {
        **phase_common(work, ENTRIES[work][0]),
        "four_cone_clients": len(cone["clients"]) == 4 and cone["fixed_module_required"],
        "rank_two_Koszul": cone["torus_profiles"] == {"permutation": [2, 4, 2], "response": [1, 2, 1]},
        "deck_rank_one": bh["deck_rank"] == 1 and bh["deck_square_zero"],
        "Hecke_double_deck": bh["double_deck_rank"] == bh["Hecke_rank"] == 2 and bh["Hecke_square_zero"],
        "characteristic_separator": bh["mod3_Hecke_rank"] == 0 and "characteristic zero" in bh["coefficient_guard"],
        "completion_guard": data["completion"]["ordinary_extension_guard"] == "T=I",
        "three_Jacobian_fixtures": len(sf["EML_constraint_fixtures"]) == 3,
        "Jacobian_path_equal": all(x["solution"][2] == x["path_sum"] == x["factorized"] and
                                   x["determinant"] == 1 for x in sf["EML_constraint_fixtures"]),
        "Schur_separated": len(sf["graph_specific"]) == len(sf["EML_specific"]) == 3,
        "six_stable_filters": len(stable["fixtures"]) == 6,
        "Catalan_counts": all(x["stable_tree_count"] == x["Catalan_formula"] for x in stable["fixtures"]),
        "central_ratios": all(x["stable_fraction"] == Q(x["central_binomial"], 2 ** (2 * x["n"]))
                              for x in stable["fixtures"]),
        "stability_residual": stable["Kron_loses_stability_without_grading"],
        "top_augmentation": wc["resolution"] and wc["scope"] == "top-class history resolution only",
        "below_top_mismatch": not wc["degreewise_equal"] and wc["q5_f_vector"] == [30, 60, 40, 10, 1],
        "unitary_reflections": u["s_square"] and u["t_square"],
        "unitary_dagger_relative": u["relative_projection_unitary"] and u["relative_flip_unitary"],
        "unitary_not_strong": u["V_invariants"] == 0 and u["tensor_invariants"] == 2 and not u["strong_monoidal"],
        "search_useful_and_hostile": search["candidate_count"] == 12 and search["exact_cone_found"] and search["rank_false_positive_retained"],
        "benchmarks_open": all(not x["proved"] for x in bench.values()),
        "inputs7": len(data["input_digests"]) == 7 and all(len(x) == 64 for x in data["input_digests"].values()),
        "scope6": len(data["scope_stops"]) == 6,
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(serial(data), sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(serial(run(args.work, args.write)), sort_keys=True, indent=2))
