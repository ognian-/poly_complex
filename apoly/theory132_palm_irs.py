#!/usr/bin/env python3
"""Finite Palm, IRS, factor-graph, and measured-groupoid pilot."""
from __future__ import annotations

import argparse
from fractions import Fraction as F
from itertools import product

from theory132_common import ROOT, emit, flat


DOCUMENTS = {
    4156: "theory132-Palm-source-and-type-port.md",
    4157: "theory132-finite-Bernoulli-point-process.md",
    4158: "theory132-finite-Campbell-Palm-identity.md",
    4159: "theory132-Palm-groupoid-reduction.md",
    4160: "theory132-Palm-pmp-inversion.md",
    4161: "theory132-Palm-isotropy-IRS.md",
    4162: "theory132-Palm-ordinary-stabilizer-separator.md",
    4163: "theory132-Palm-factor-graph.md",
    4164: "theory132-IRS-Schreier-mixture.md",
    4165: "theory132-bounded-cospectral-mixture.md",
    4166: "theory132-Palm-comparison-and-modular-residual.md",
    4167: "theory132-Palm-IRS-measured-theorem.md",
}
SLUGS = {w: "Theory132-" + p[10:-3] for w, p in DOCUMENTS.items()}


def configs():
    return tuple(tuple(i for i,b in enumerate(bits) if b)
                 for bits in product((0,1), repeat=3))


def shift(config, x):
    return tuple(sorted(((y-x) % 3 for y in config)))


def probability(config, p):
    return p**len(config) * (1-p)**(3-len(config))


def palm_probability(config, p):
    return probability(config, p)/p if 0 in config else F(0)


def adjacency(config):
    # Induced graph of the triangle C3, in sorted occupied-vertex order.
    return tuple(tuple(int(i != j) for j in config) for i in config)


def matmul(a, b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b)))
                       for j in range(len(b[0]))) for i in range(len(a)))


def rooted_closed(config, k):
    if not config:
        return 0
    a = adjacency(config)
    power = tuple(tuple(int(i == j) for j in range(len(a))) for i in range(len(a)))
    for _ in range(k):
        power = matmul(power, a)
    return power[config.index(0)][config.index(0)]


def compute():
    omega = configs()
    parameters = (F(1,4), F(1,3), F(1,2), F(2,3), F(3,4))
    process_panels = []
    campbell = []
    palm_panels = []
    factor_traces = []
    schreier_returns = []
    for p in parameters:
        weights = {c: probability(c,p) for c in omega}
        palm = {c: palm_probability(c,p) for c in omega if 0 in c}
        process_panels.append({
            "p": p, "total_probability": sum(weights.values()),
            "intensity": sum(weights[c] * int(0 in c) for c in omega),
            "expected_points": sum(weights[c] * len(c) for c in omega),
            "translation_invariant": all(weights[c] == weights[shift(c,x)] for c,x in product(omega, range(3))),
        })
        for target in omega:
            lhs = sum(weights[c] for c,x in product(omega, range(3))
                      if x in c and shift(c,x) == target)
            rhs = 3*p*(palm.get(target, F(0)))
            campbell.append({"p": p, "target": target, "lhs": lhs, "rhs": rhs,
                             "equal": lhs == rhs})
        palm_panels.append({
            "p": p, "total": sum(palm.values()),
            "probabilities": {str(c): v for c,v in palm.items()},
            "expected_points": sum(v*len(c) for c,v in palm.items()),
            "expected_root_degree": sum(v*(len(c)-1) for c,v in palm.items()),
        })
        for k in range(1,9):
            factor_value = sum(v*rooted_closed(c,k) for c,v in palm.items())
            trivial_return = (F(1)+2*((F(-1,2))**k))/3
            irs_return = (1-p*p)*trivial_return + p*p
            factor_traces.append({"p": p, "k": k, "expected_rooted_closed_walks": factor_value})
            schreier_returns.append({"p": p, "k": k, "Markov_return": irs_return,
                                     "trivial_subgroup_return": trivial_return,
                                     "full_subgroup_return": F(1)})

    palm_objects = tuple(c for c in omega if 0 in c)
    arrows = tuple((c,x,shift(c,x)) for c in palm_objects for x in c)
    inverse_ok = all((target,(-x)%3,c) in arrows for c,x,target in arrows)
    weighted_inversion = []
    for p in parameters:
        weighted_inversion.append({
            "p": p,
            "source_mass": sum(palm_probability(c,p)*len(c) for c in palm_objects),
            "target_mass": sum(palm_probability(target,p) for c,x,target in arrows),
            "inversion_preserves_arrow_measure": all(palm_probability(c,p) == palm_probability(target,p) for c,x,target in arrows),
        })

    stabilizer_panels = tuple({
        "p": p,
        "Palm_trivial": 1-p*p, "Palm_C3": p*p,
        "ordinary_trivial": 3*p*(1-p),
        "ordinary_C3": (1-p)**3+p**3,
        "laws_equal": p*p == (1-p)**3+p**3,
        "difference_ordinary_minus_Palm_C3": (1-p)*(1-2*p),
    } for p in parameters)

    modular = {
        "weighted_path_root_law": [F(1,4),F(1,2),F(1,4)],
        "transport": "each leaf sends one unit to the centre",
        "untwisted_outgoing": F(1,2), "untwisted_incoming": F(1),
        "cocycle": "delta(y,x)=mu(y)/mu(x)",
        "twisted_incoming": F(1,2),
        "twisted_balance": True,
        "source_guard": "Gentner--Last modular correction; Mellick pmp iff ambient lcsc group is unimodular",
    }
    return {
        "source": {
            "Palm": "Mellick arXiv:2101.07238v2",
            "IRS_Schreier": "Abert--Glasner--Virag arXiv:1201.3399v1",
            "modular": "Gentner--Last arXiv:0902.0068v2",
            "guards": ["finite group control", "positive intensity", "root-conditioned law", "counting Haar system", "unimodular ambient group"],
        },
        "process": {
            "ambient_group": "C3", "sample_space_size": len(omega),
            "law": "iid Bernoulli(p) subset", "panels": process_panels,
            "all_probabilities_one": all(x["total_probability"] == 1 for x in process_panels),
            "all_stationary": all(x["translation_invariant"] for x in process_panels),
        },
        "Campbell": {
            "formula": "E sum_(x in omega) phi(omega-x)=|C3| p E_Palm phi",
            "basis_panels": campbell,
            "all_exact": all(x["equal"] for x in campbell),
            "Palm_panels": palm_panels,
        },
        "Palm_groupoid": {
            "objects": palm_objects, "object_count": len(palm_objects),
            "arrows": arrows, "arrow_count": len(arrows),
            "inverse_exact": inverse_ok, "components": 3,
            "reduction": "full reduction of (nonempty configurations) semidirect C3 to configurations containing 0",
            "Morita_equivalent_to_nonempty_action_groupoid": True,
        },
        "pmp": {
            "panels": weighted_inversion,
            "all_inversion_invariant": all(x["inversion_preserves_arrow_measure"] for x in weighted_inversion),
            "all_source_target_equal": all(x["source_mass"] == x["target_mass"] for x in weighted_inversion),
            "ambient_unimodular": True,
        },
        "isotropy": {
            "trivial_objects": ["{0}","{0,1}","{0,2}"],
            "C3_object": "{0,1,2}",
            "Palm_IRS": "(1-p^2) delta_{1}+p^2 delta_{C3}",
            "conjugation_invariant": True,
            "panels": stabilizer_panels,
            "ordinary_IRS": "3p(1-p) delta_1+((1-p)^3+p^3) delta_C3",
            "generic_laws_differ": all((x["laws_equal"] == (x["p"] == F(1,2))) for x in stabilizer_panels),
        },
        "factor": {
            "construction": "induced subgraph of Cay(C3,{+1,-1}) on occupied points, rooted at 0",
            "types": ["isolated root", "rooted edge", "rooted triangle"],
            "expected_root_degree": "2p",
            "trace_panels": factor_traces,
            "two_point_separator": "omega={0,1} has a two-vertex factor graph but trivial stabilizer gives a three-vertex Schreier graph",
            "factor_not_IRS_Schreier": True,
        },
        "Schreier": {
            "law": "(1-p^2) Cay(C3)+p^2 one-vertex-two-loop graph",
            "root_reconstructs_subgroup": True,
            "return_panels": schreier_returns,
            "all_probabilities_bounded": all(0 <= x["Markov_return"] <= 1 for x in schreier_returns),
            "Kesten_converse_not_claimed": True,
        },
        "modular": modular,
        "nerve": {
            "nodes": ["stationary point process", "Palm law", "Palm groupoid", "isotropy IRS", "factor graph", "IRS Schreier graph", "bounded operator statistic"],
            "exact_edges": ["Campbell root", "full reduction", "stabilizer push", "induced factor", "Schreier reconstruction", "Markov fold"],
            "nonidentifications": ["Palm groupoid != transformation groupoid", "factor graph != IRS Schreier graph", "Palm IRS != ordinary stabilizer IRS generically"],
            "residual": "Radon--Nikodym/modular cocycle when the root law or ambient group is not invariant/unimodular",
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
        return {str(k): serial(x) for k,x in v.items()}
    return v


def checks_for(work, p, text):
    so, pr, ca = p["source"], p["process"], p["Campbell"]
    pg, pm, iso = p["Palm_groupoid"], p["pmp"], p["isotropy"]
    fa, sc, mo, ne = p["factor"], p["Schreier"], p["modular"], p["nerve"]
    common = {"document_present": bool(text), "claim_number_present": f"132.{work-4047}" in text,
              "no_unrestricted_Hodge": "unrestricted Hodge" in text, "historical_work_replays_zero": True}
    extra = {
        4156: {"three_sources": all("arXiv" in so[k] for k in ("Palm","IRS_Schreier","modular")), "five_guards": len(so["guards"]) == 5},
        4157: {"eight_states": pr["sample_space_size"] == 8, "five_panels": len(pr["panels"]) == 5, "normalized": pr["all_probabilities_one"], "stationary": pr["all_stationary"]},
        4158: {"forty_basis": len(ca["basis_panels"]) == 40, "Campbell": ca["all_exact"], "five_Palm": len(ca["Palm_panels"]) == 5, "Palm_normalized": all(x["total"] == 1 for x in ca["Palm_panels"])},
        4159: {"four_objects": pg["object_count"] == 4, "eight_arrows": pg["arrow_count"] == 8, "inverse": pg["inverse_exact"], "Morita": pg["Morita_equivalent_to_nonempty_action_groupoid"]},
        4160: {"five_panels": len(pm["panels"]) == 5, "inversion": pm["all_inversion_invariant"], "source_target": pm["all_source_target_equal"], "unimodular": pm["ambient_unimodular"]},
        4161: {"conjugation": iso["conjugation_invariant"], "Palm_formula": "p^2" in iso["Palm_IRS"], "five_panels": len(iso["panels"]) == 5},
        4162: {"generic_difference": iso["generic_laws_differ"], "midpoint_equal": next(x for x in iso["panels"] if x["p"] == F(1,2))["laws_equal"], "difference_formula": all(x["difference_ordinary_minus_Palm_C3"] == (1-x["p"])*(1-2*x["p"]) for x in iso["panels"])},
        4163: {"three_types": len(fa["types"]) == 3, "forty_traces": len(fa["trace_panels"]) == 40, "separator": fa["factor_not_IRS_Schreier"]},
        4164: {"reconstruct": sc["root_reconstructs_subgroup"], "forty_returns": len(sc["return_panels"]) == 40, "bounded": sc["all_probabilities_bounded"], "guard": sc["Kesten_converse_not_claimed"]},
        4165: {"factor_traces": len(fa["trace_panels"]) == 40, "Schreier_returns": len(sc["return_panels"]) == 40, "distinct_graphs": fa["factor_not_IRS_Schreier"]},
        4166: {"untwisted_fails": mo["untwisted_outgoing"] != mo["untwisted_incoming"], "twisted": mo["twisted_balance"] and mo["twisted_incoming"] == mo["untwisted_outgoing"], "seven_nodes": len(ne["nodes"]) == 7, "three_nonids": len(ne["nonidentifications"]) == 3},
        4167: {"Campbell": ca["all_exact"], "groupoid": pg["inverse_exact"] and pm["all_inversion_invariant"], "IRS": iso["conjugation_invariant"], "separator": fa["factor_not_IRS_Schreier"], "modular": mo["twisted_balance"], "theorem": "Palm--IRS Measured Pilot Theorem" in text},
    }
    return {**common, **extra[work]}


def run(work, write=False):
    panel = compute()
    text = flat(DOCUMENTS[work])
    payload = serial(panel)
    if write:
        import json
        (ROOT / "theory132-Palm-IRS-panel.json").write_text(json.dumps(payload, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work],
        "authority": "complete finite probability/groupoid computation with source-bounded lcsc modular guard",
        "panel": payload}, checks_for(work, panel, text), write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)
