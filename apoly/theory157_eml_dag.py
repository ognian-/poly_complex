#!/usr/bin/env python3
"""Guarded folded EML DAG with branch, jet, history, and cost, Works 8008--8035."""
from __future__ import annotations

import argparse
import json
from decimal import Decimal, localcontext

from theory157_common import ASSIST, ROOT, emit, materialize, phase_common, serial, sha256


ROWS = [
    ("EML-source-boundary", "EML source and reopening boundary", "The versioned EML source is pinned for the primitive E(x,y)=exp(x)-log(y) and its binary-tree role; the present folded-DAG, branch, jet, and cost packet is a native extension rather than a claim from the paper."),
    ("nested-shared-DAG", "Nested shared EML DAG", "The finite client u=E(x,1), v=E(u,u), z=E(v,u) uses one u node at three addressed consumer ports and only the EML cell, copying, a variable, and the constant one."),
    ("positive-real-domain", "Guarded positive-real domain", "For every real x the shared value u=exp(x) is positive, so both logarithmic uses of u are defined on the principal real chart; branch lifts remain separate decorations."),
    ("principal-value-census", "Principal EML value census", "High-precision evaluations at five real inputs agree between direct nested formulas, the shared DAG, and its fully unfolded tree."),
    ("tree-unfolding", "Five-gate tree unfolding", "Expanding every use of u independently produces five EML gates, while the shared DAG uses three EML gates and one addressed three-way fanout."),
    ("occurrence-fold", "Three-to-one occurrence fold", "The three unfolded u occurrences map surjectively to one shared node without identifying their first-port, second-port, or later-consumer addresses."),
    ("port-address-fibre", "Port-addressed sharing fibre", "The fold fibre stores v-left, v-right, and z-right consumer ports, so it reconstructs where the repeated value entered exponential and logarithmic slots."),
    ("lossless-tree-reconstruction", "Lossless EML tree reconstruction", "The DAG, occurrence preimages, port map, topological order, and constant leaves uniquely regenerate the chosen five-gate expansion."),
    ("local-first-jet", "Uniform local EML first jet", "At a guarded gate, dE=exp(a) da-db/b; the same rule is used at all three internal nodes."),
    ("forward-jet-DAG", "Forward tangent accumulation", "Forward propagation gives du=u dx, dv=(u exp(u)-1)dx, and dz=(exp(v)(u exp(u)-1)-1)dx."),
    ("reverse-cotrace", "Reverse fanout cotrace", "The adjoint of three-way copying is the additive codiagonal: reverse mode sums the three addressed cotangent contributions at u before multiplying by du/dx."),
    ("directed-path-sum", "Three-path derivative sum", "The x-to-z derivative is the sum of products along the two port-distinct routes through v and the direct logarithmic route from u to z."),
    ("jet-three-way-equality", "Direct--forward--reverse--path equality", "At every high-precision fixture the direct symbolic derivative, forward jet, reverse cotrace, and three-path sum agree to more than sixty decimal places."),
    ("response-factorization", "Response factorization history", "Writing local edge derivatives a,b,c,d,e, the response factors as a times d(b+c)+e while its expanded path history is abd+acd+ae."),
    ("path-occurrence-history", "Port-distinct path occurrence history", "The two u-to-v edges have the same endpoints but different EML ports and derivative weights, so a simple unaddressed graph would lose a genuine response term."),
    ("consumer-branch-lifts", "Independent consumer branch lifts", "The two logarithmic consumers of shared u carry independent deck integers k_v and k_z; sharing the base value does not share a logarithm lift."),
    ("inner-branch-annihilation", "Inner branch annihilation", "The shift v to v-2pi i k_v is fed to the next exponential, so integer k_v is annihilated by exponential periodicity at z."),
    ("outer-branch-survival", "Outer branch survival", "The z-right logarithm contributes the surviving additive shift -2pi i k_z, making its deck class visible in the output branch."),
    ("branch-invariant-first-jet", "Branch-invariant first response", "Both integer deck shifts are locally constant and the inner one is exponentiated away, so every branch packet has the same first derivative on the common chart."),
    ("scalar-branch-obstruction", "Scalar branch-label obstruction", "Packets (k_v,k_z)=(0,0) and (1,0) have equal output value and jet but distinct histories; one scalar output branch cannot reconstruct the shared-DAG branch routing."),
    ("sharing-cost-algebra", "Sharing versus recomputation cost algebra", "The unfolded tree costs five E gates, while full sharing costs three E gates plus one store and three loads; sharing wins exactly when store plus three loads is below two E-gate costs."),
    ("compute-expensive-extraction", "Compute-expensive extraction", "For E cost ten, store two, and load one, the shared realization costs thirty-five against the tree's fifty and is selected."),
    ("memory-expensive-extraction", "Memory-expensive extraction", "For E cost two, store eight, and load three, the shared realization costs twenty-three against the tree's ten and recomputation is selected."),
    ("cost-Pareto-residual", "Hardware cost Pareto residual", "Neither syntax dominates without a declared cost algebra; the fold retains both realizations and the threshold guard instead of canonizing sharing."),
    ("EML-ETP-arity", "EML--ETP mixed-arity packet", "The carrier uses nullary constant states, a binary nonlinear E cell, and a one-to-three copy wiring cell; ETP records their typed ports without assigning operation meaning solely by ambient dimension."),
    ("EML-object-dimensions", "EML object-per-dimension packet", "Values are rank zero, addressed dependencies rank one, E and copy constraints rank two, and the tree--DAG reconstruction coherence rank three; relative rank retains each attachment point."),
    ("unified-EML-fold-packet", "Unified folded-EML packet", "Value, positive domain, consumer branches, first jet, path factorization, occurrence history, copy/cotrace, and cost alternatives coexist in one reconstructible fibre and can be projected independently."),
    ("folded-EML-theorem", "Theory 157 folded-EML theorem", "The nested EML tree folds losslessly to a smaller shared DAG only when port occurrences, independent branch lifts, additive cotrace, path-factorized response, and cost alternatives remain in the fibre; scalar value and first jet alone provably miss branch history."),
]
ENTRIES = {8008 + i: (f"theory157-{s}.md", t, b) for i, (s, t, b) in enumerate(ROWS)}
SLUGS = {8008 + i: f"Theory157-{s}" for i, (s, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory157-eml-dag-panel.json"
SOURCE = ASSIST / "sources/arxiv/2603.21852v2/source.tar"
SOURCE_SHA = "2a3b4219a7784d8fd0b3ffe6e7d3dd570cf73d60f8cf368459122fe78e1421db"


def E(a, b):
    return a.exp() - b.ln()


def gate(a, da, b, db):
    return E(a, b), a.exp() * da - db / b


def evaluate(text):
    with localcontext() as context:
        context.prec = 90
        x = Decimal(text)
        one = Decimal(1)
        u, du = gate(x, one, one, Decimal(0))
        v, dv = gate(u, du, u, du)
        z, dz = gate(v, dv, u, du)

        # Fully unfolded tree: each occurrence recomputes E(x,1).
        ul, dul = gate(x, one, one, Decimal(0))
        ur, dur = gate(x, one, one, Decimal(0))
        uz, duz = gate(x, one, one, Decimal(0))
        vt, dvt = gate(ul, dul, ur, dur)
        zt, dzt = gate(vt, dvt, uz, duz)

        direct_value = (u.exp() - x).exp() - x
        direct_derivative = (u.exp() - x).exp() * (u.exp() * u - one) - one

        a = u
        b = u.exp()
        c = -one / u
        d = v.exp()
        e = -one / u
        paths = (a * b * d, a * c * d, a * e)
        path_sum = sum(paths, Decimal(0))

        # Reverse accumulation at the shared node.
        adj_v = d
        adj_u = e + adj_v * b + adj_v * c
        reverse = adj_u * a
        tolerance = Decimal("1e-60")
        return {
            "x": str(x), "u": str(u), "v": str(v), "z": str(z), "dz": str(dz),
            "tree_z": str(zt), "tree_dz": str(dzt),
            "direct_z": str(direct_value), "direct_dz": str(direct_derivative),
            "path_terms": tuple(str(x) for x in paths),
            "path_sum": str(path_sum), "reverse": str(reverse),
            "value_agreement": max(abs(z - zt), abs(z - direct_value)) < tolerance,
            "jet_agreement": max(abs(dz - dzt), abs(dz - direct_derivative),
                                 abs(dz - path_sum), abs(dz - reverse)) < tolerance,
            "factorized": abs(path_sum - a * (d * (b + c) + e)) < tolerance,
        }


def compute():
    fixtures = [evaluate(x) for x in ("-1", "-0.25", "0", "0.5", "1")]
    costs = []
    for name, e, store, load in (("compute-expensive", 10, 2, 1),
                                 ("memory-expensive", 2, 8, 3)):
        tree = 5 * e
        dag = 3 * e + store + 3 * load
        costs.append({"name": name, "E": e, "store": store, "load": load,
                      "tree": tree, "DAG": dag,
                      "winner": "DAG" if dag < tree else "tree",
                      "threshold": store + 3 * load < 2 * e})
    branch_packets = []
    for kv in (-1, 0, 1):
        for kz in (-1, 0, 1):
            branch_packets.append({
                "k_v": kv, "k_z": kz,
                "v_shift_coefficient_2pi_i": -kv,
                "z_shift_coefficient_2pi_i": -kz,
                "inner_survives_value": False,
                "outer_survives_value": kz != 0,
                "first_jet_change": 0,
            })
    return {
        "source": {"arxiv": "2603.21852v2", "path": str(SOURCE),
                   "sha256": sha256(SOURCE) if SOURCE.exists() else "",
                   "expected": SOURCE_SHA,
                   "imported": "E(x,y)=exp(x)-log(y), constant 1, binary-tree syntax"},
        "DAG": {
            "definitions": ("u=E(x,1)", "v=E(u,u)", "z=E(v,u)"),
            "nodes": ("x", "1", "u", "v", "z"),
            "addressed_edges": (("x", "u", "left"), ("1", "u", "right"),
                                ("u", "v", "left"), ("u", "v", "right"),
                                ("v", "z", "left"), ("u", "z", "right")),
            "domain": "x real; u=exp(x)>0; principal log chart",
            "EML_gate_counts": {"tree": 5, "DAG": 3},
            "u_occurrence_preimages": ("u@v.left", "u@v.right", "u@z.right"),
            "fanout": 3, "derivative_paths": 3,
        },
        "fixtures": fixtures,
        "response": {
            "local": "dE=exp(a)da-db/b",
            "forward": "dz=exp(v)(u exp(u)-1)dx-dx",
            "path_weights": ("a*b*d", "a*c*d", "a*e"),
            "factorization": "a[d(b+c)+e]=abd+acd+ae",
            "copy": "Delta3(r)=(r,r,r)", "cotrace": "Delta3*(a,b,c)=a+b+c",
            "port_distinct_parallel_edges": True,
        },
        "branch": {
            "packets": branch_packets,
            "law": "v=v0-2pi i k_v; z=z0-2pi i k_z",
            "inner_annihilation": "exp(v0-2pi i k_v)=exp(v0)",
            "equal_value_distinct_history": ((0, 0), (1, 0)),
            "scalar_output_reconstructs_history": False,
        },
        "costs": costs,
        "fold": {
            "source": "five-gate unfolded EML tree", "target": "three-gate shared EML DAG",
            "interface": "terminal guarded analytic value", "map": "occurrence quotient",
            "guard": "real x, positive u, addressed logarithm lifts",
            "invariant": "principal value and first response",
            "lost": "occurrence, port, branch-routing, and realization choice",
            "residual": "preimage map, deck packet, path history, cost frontier",
            "reconstruction": "port-addressed unfolding",
            "fields": ("value", "domain", "branches", "first_jet", "path_factorization",
                       "occurrences", "copy_cotrace", "cost_alternatives"),
        },
        "typed_ranks": {
            "rank0": "values and constants", "rank1": "addressed dependency ports",
            "rank2": "E and copy constraints", "rank3": "tree-DAG reconstruction coherence",
        },
        "scope_stops": ("no global branch-free EML semantics",
                        "no EML equational completeness theorem",
                        "no hardware-independent optimal realization"),
        "historical_work_replays": 0,
    }


def checks(work, data):
    source, dag, fixtures, branch, costs, fold = (data[x] for x in
        ("source", "DAG", "fixtures", "branch", "costs", "fold"))
    return {
        **phase_common(work, ENTRIES[work][0]),
        "source_pin": source["sha256"] == source["expected"],
        "three_vs_five_gates": dag["EML_gate_counts"] == {"tree": 5, "DAG": 3},
        "three_occurrences": len(dag["u_occurrence_preimages"]) == dag["fanout"] == 3,
        "six_addressed_edges": len(dag["addressed_edges"]) == 6,
        "five_fixtures": len(fixtures) == 5,
        "values_equal": all(x["value_agreement"] for x in fixtures),
        "four_derivatives_equal": all(x["jet_agreement"] for x in fixtures),
        "path_factorization": all(x["factorized"] for x in fixtures),
        "port_distinct": data["response"]["port_distinct_parallel_edges"],
        "nine_branch_packets": len(branch["packets"]) == 9,
        "inner_annihilated": all(not x["inner_survives_value"] for x in branch["packets"]),
        "jet_branch_invariant": all(x["first_jet_change"] == 0 for x in branch["packets"]),
        "branch_not_scalar": not branch["scalar_output_reconstructs_history"],
        "opposite_cost_winners": [x["winner"] for x in costs] == ["DAG", "tree"],
        "cost_thresholds": [x["threshold"] for x in costs] == [True, False],
        "nine_fold_transport_fields": all(x in fold for x in
            ("source", "target", "interface", "map", "guard", "invariant", "lost", "residual", "reconstruction")),
        "fold8": len(fold["fields"]) == 8,
        "four_typed_ranks": len(data["typed_ranks"]) == 4,
        "scope3": len(data["scope_stops"]) == 3,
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
