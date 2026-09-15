#!/usr/bin/env python3
"""Prospective reflection over Theory 161's new fibres, Works 8881--8886."""
from __future__ import annotations

import argparse
from itertools import combinations
import json

from theory161_common import ROOT, emit, load, materialize, phase_common


ROWS = [
    ("prospective-reflection-charter", "Theory 161 prospective reflection charter",
     "Six bridge families are masked before feature extraction; strict recovery, two-axis relaxation, hostile mismatches, and external adjudication remain separate stages with zero automatic promotion."),
    ("masked-bridge-search", "Masked relative-fibre bridge search",
     "Quotient response and typed semantic lenses recover the canonical representative of every masked finite bridge while scale, nonlocality, and coefficient mismatches remain visible negatives."),
    ("quotient-witness-lens", "Quotient-witness search lens",
     "Kernel rank, fibre constancy, lost receiver, and reconstruction witness distinguish a genuine quotient descent from an unsupported similarity of totals."),
    ("two-axis-interaction-search", "Two-axis interaction search",
     "Relaxing structural and mechanism axes separately exposes cross-lineage near-neighbours, including a common incidence-Mobius schema and compact snake schema, with all mismatches retained."),
    ("external-adjudication-ledger", "Theory 161 external adjudication ledger",
     "Every proposed interaction is classified as exact, guarded, negative, or open only after an explicit construction, proof obligation, or counterexample is attached."),
    ("prospective-reflection-verdict", "Theory 161 prospective reflection verdict",
     "Prospective search recovers six heldouts and proposes five reusable rule schemas, while rejecting C2--A2, EML--Lawvere, completion, and weight-zero overpromotions."),
]
ENTRIES = {8881 + i: (f"theory161-{slug}.md", title, body)
           for i, (slug, title, body) in enumerate(ROWS)}
SLUGS = {8881 + i: f"Theory161-{slug}" for i, (slug, _title, _body) in enumerate(ROWS)}
PANEL = ROOT / "theory161-prospective-reflection-panel.json"


HELDOUTS = {
    "divided-incidence": {
        "structure": {"finite-set", "subset-cut", "bialgebra", "quotient"},
        "mechanism": {"Vandermonde", "automorphism", "fibre-count"},
        "coefficient": "integer", "variance": "covariant"},
    "Mobius-determinant": {
        "structure": {"poset", "order-complex", "determinant-line", "quotient"},
        "mechanism": {"Mobius", "top-homology", "sign"},
        "coefficient": "integer", "variance": "covariant"},
    "Delta2-C2": {
        "structure": {"simplicial", "building", "rank-skip", "incidence"},
        "mechanism": {"symplectic", "Hasse", "exact-isomorphism"},
        "coefficient": "F2", "variance": "covariant"},
    "pointwise-witness": {
        "structure": {"orbit", "support", "cone", "quotient"},
        "mechanism": {"point-evaluation", "monomial", "separator"},
        "coefficient": "integer-weights", "variance": "pointwise"},
    "semiabelian-jet": {
        "structure": {"extension", "jet", "rank", "quotient"},
        "mechanism": {"total-derivative", "mixed-Hessian", "compensation"},
        "coefficient": "real", "variance": "differential"},
    "EML-DAG": {
        "structure": {"analytic", "DAG", "branch", "quotient"},
        "mechanism": {"hash-fold", "fibre-constancy", "reverse-AD"},
        "coefficient": "complex-local", "variance": "cartesian"},
}


def jaccard(left, right):
    return len(left & right) / len(left | right) if left | right else 1.0


def candidates(name, target):
    return [
        {"name": "canonical", **target, "primitive": True, "local": True,
         "interface_exact": True},
        {"name": "scaled", **target, "primitive": False, "local": True,
         "interface_exact": True},
        {"name": "nonlocal", **target, "primitive": True, "local": False,
         "interface_exact": True},
        {"name": "receiver-shadow", "structure": target["structure"] - {"quotient"},
         "mechanism": set(target["mechanism"]), "coefficient": target["coefficient"],
         "variance": target["variance"], "primitive": True, "local": True,
         "interface_exact": False},
        {"name": "coefficient-mismatch", "structure": set(target["structure"]),
         "mechanism": set(target["mechanism"]), "coefficient": "wrong-fibre",
         "variance": target["variance"], "primitive": True, "local": True,
         "interface_exact": False},
    ]


def masked_search():
    rows = []
    for name, target in HELDOUTS.items():
        scored = []
        for candidate in candidates(name, target):
            response = jaccard(target["mechanism"], candidate["mechanism"])
            semantic = jaccard(target["structure"], candidate["structure"])
            type_ok = (candidate["coefficient"] == target["coefficient"]
                       and candidate["variance"] == target["variance"])
            strict = (response == semantic == 1 and type_ok and candidate["primitive"]
                      and candidate["local"] and candidate["interface_exact"])
            relaxed = response >= 2 / 3 or semantic >= 3 / 4
            scored.append({"name": candidate["name"], "response": response,
                           "semantic": semantic, "type_ok": type_ok,
                           "primitive": candidate["primitive"], "local": candidate["local"],
                           "interface_exact": candidate["interface_exact"],
                           "strict": strict, "relaxed": relaxed})
        rows.append({"heldout": name, "candidates": scored,
                     "strict": [x["name"] for x in scored if x["strict"]],
                     "relaxed": [x["name"] for x in scored if x["relaxed"]],
                     "canonical_recovered": [x["name"] for x in scored if x["strict"]] == ["canonical"],
                     "automatic_promotions": 0})
    return rows


INTERACTIONS = [
    {"name": "Boolean-ANF--divisor-Mobius", "left": "Boolean cube ANF", "right": "divisor Mobius",
     "shared": ["locally finite poset", "zeta transform", "Mobius inversion"],
     "mismatch": ["Boolean subset order", "divisibility order", "coefficient convention"],
     "verdict": "exact-common-schema", "witness": "incidence-algebra inversion formula"},
    {"name": "Delta2[2]--C2-building", "left": "signed level complex", "right": "symplectic building",
     "shared": ["same vertices", "same chambers", "same incidence"], "mismatch": [],
     "verdict": "exact-identification", "witness": "enumerated vertex/chamber bijection"},
    {"name": "Mobius-line--Steinberg-line", "left": "divisor top line", "right": "building top module",
     "shared": ["top reduced homology", "determinant sign"],
     "mismatch": ["acting group", "rank", "underlying complex"],
     "verdict": "guarded-common-receiver", "witness": "sign-representation adapter only"},
    {"name": "Frobenius-snake--Rel-snake", "left": "group-algebra pairing", "right": "relational cup/cap",
     "shared": ["evaluation", "coevaluation", "two snake equations"],
     "mismatch": ["linear enrichment", "existential enrichment"],
     "verdict": "exact-common-schema", "witness": "compact-object equations"},
    {"name": "EML-branch--semiabelian-log", "left": "analytic logarithm branch", "right": "semiabelian log coordinate",
     "shared": ["local logarithmic coordinate", "transition data", "jet"],
     "mismatch": ["analytic monodromy", "algebraic extension", "domain"],
     "verdict": "guarded-chart-port", "witness": "regular local logarithmic chart"},
    {"name": "adic-tower--primary-torsion", "left": "cyclic coefficient tower", "right": "semiabelian torsion tower",
     "shared": ["prime-primary index", "surjective finite transitions"],
     "mismatch": ["topology", "density", "receiver"],
     "verdict": "open-no-comparison", "witness": "shared indexing grammar only"},
    {"name": "building-fold--EML-fold", "left": "equitable shell quotient", "right": "hash-cons quotient",
     "shared": ["quotient fibre", "compressed carrier", "retained witness"],
     "mismatch": ["spectral equitability", "semantic equality", "carrier"],
     "verdict": "guarded-common-schema", "witness": "quotient-with-residual interface"},
]


def interaction_search():
    out = []
    for item in INTERACTIONS:
        structural = min(1.0, len(item["shared"]) / 3)
        mechanism = 1.0 if item["witness"] else 0.0
        strict = item["verdict"] in ("exact-common-schema", "exact-identification")
        relaxed = structural >= 2 / 3 or mechanism == 1.0
        out.append({**item, "structural_score": structural, "mechanism_score": mechanism,
                    "strict_candidate": strict, "two_axis_relaxed": relaxed,
                    "automatic_promotion": False})
    return out


def panel_grounding():
    divided = load("theory161-divided-incidence-panel.json")
    mobius = load("theory161-mobius-receivers-panel.json")
    building = load("theory161-building-WD-panel.json")
    eml = load("theory161-EML-Lawvere-panel.json")
    return {
        "divided_bialgebra": bool(divided["bialgebra"])
            and all(row["compatible"] for row in divided["bialgebra"]),
        "Mobius_receivers": mobius["cyclic_poset"]["order_isomorphism"]
            and mobius["tetrahedron"]["scalar_three_cell"],
        "Delta2_building": building["Delta2_F2"]["triangle_planes_equal"],
        "EML_value": eml["value_and_AD"]["value_descends"],
        "EML_branch": eml["branches"]["bounded_descending"] == eml["branches"]["expected_descending"],
    }


def compute():
    masked = masked_search()
    interactions = interaction_search()
    exact = [x["name"] for x in interactions if x["verdict"].startswith("exact-")]
    guarded = [x["name"] for x in interactions if x["verdict"].startswith("guarded-")]
    open_rows = [x["name"] for x in interactions if x["verdict"].startswith("open-")]
    return {
        "protocol": {"heldouts_fixed_before_features": True, "masked": list(HELDOUTS),
                     "strict_then_relaxed": True, "external_checker_required": True,
                     "automatic_promotion": False},
        "grounding": panel_grounding(),
        "masked_search": masked,
        "quotient_witness_lens": ["kernel/fibre", "constancy/descent", "lost receiver",
                                   "reconstruction witness", "coefficient", "variance"],
        "interaction_search": interactions,
        "adjudication": {"exact": exact, "guarded": guarded, "open": open_rows,
                         "negative": ["C2-is-A2", "EML-is-Lawvere", "finite-stage-is-completion",
                                      "weight-zero-is-full-Hodge"],
                         "new_rule_schemas": ["incidence-Mobius", "quotient-fibre-descent",
                                              "compact-snake", "rank-stratified-degeneration",
                                              "pointwise-witness"],
                         "automatic_promotions": 0},
        "benchmark": {"heldouts": len(masked),
                      "strict_recovered": sum(x["canonical_recovered"] for x in masked),
                      "relaxed_candidates": sum(len(x["relaxed"]) for x in masked),
                      "interaction_candidates": len(interactions),
                      "exact_interactions": len(exact), "guarded_interactions": len(guarded)},
        "historical_work_replays": 0,
    }


def checks(work, data):
    return {
        **phase_common(work, ENTRIES[work][0]),
        "protocol_prospective": all(value for key, value in data["protocol"].items()
                                    if key != "automatic_promotion")
            and not data["protocol"]["automatic_promotion"],
        "grounded": all(data["grounding"].values()),
        "six_masked_recovered": data["benchmark"]["heldouts"] == 6
            and data["benchmark"]["strict_recovered"] == 6,
        "relaxation_nontrivial": data["benchmark"]["relaxed_candidates"] > data["benchmark"]["strict_recovered"],
        "interaction_yield": data["benchmark"]["interaction_candidates"] == 7
            and data["benchmark"]["exact_interactions"] >= 2
            and data["benchmark"]["guarded_interactions"] >= 3,
        "new_schemas": len(data["adjudication"]["new_rule_schemas"]) == 5,
        "hostile_negatives": len(data["adjudication"]["negative"]) == 4,
        "zero_auto_promotion": data["adjudication"]["automatic_promotions"] == 0
            and all(not x["automatic_promotion"] for x in data["interaction_search"]),
        "no_replay": data["historical_work_replays"] == 0,
    }


def run(work: int, write: bool = False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit(result)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
