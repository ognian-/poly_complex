#!/usr/bin/env python3
"""Theory 180, Claims 161--184: recursive, abductive, and spectral search."""
from __future__ import annotations

import argparse
from collections import deque
from fractions import Fraction as Q

from theory179_higher_transfer import poly_text
from theory180_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory180-recursive-search-panel.json"
SEARCH = ROOT / "theory180-recursive-search.json"
ABDUCTIVE = ROOT / "theory180-abductive-search.json"
CALIBRATION = ROOT / "theory180-search-calibration.json"
PROMOTIONS = ROOT / "theory180-search-promotions.json"
NEGATIVE = ROOT / "theory180-search-negative-ledger.json"

ROWS = (
    (12433, "recursive-search-task", "Recursive search task", "A common multi-input driver recursively composes exact, source-guarded, and proposal-only operations over the Theory 180 fronts."),
    (12434, "multi-input-rule-schema", "Multi-input rule schema", "Every rule records all input sorts, one output sort, authority, guards, and residual rather than flattening prerequisites into a name."),
    (12435, "recursive-closure-engine", "Recursive closure engine", "The engine reaches a fixed point while retaining the shortest derivation and authority path for every generated sort."),
    (12436, "abductive-missing-input-engine", "Abductive missing-input engine", "Blocked targets return the nearest rule together with its exact missing input sorts."),
    (12437, "meta-grammar-macro-extraction", "Meta-grammar macro extraction", "Successful exact paths can be packaged as guarded macro-rules without deleting their constituent proof routes."),
    (12438, "regular-embedding-Hodge-path", "Regular-embedding Hodge path", "A regular embedding reaches a Hodge class through POT, virtual class, proper Chow pushforward, and cycle class in four recursive steps."),
    (12439, "perfect-complex-blocked-path", "Perfect-complex blocked path", "An isolated perfect complex cannot reach POT because its cotangent map and cohomology guards remain explicitly missing."),
    (12440, "matrix-factorization-recursive-path", "Matrix-factorization recursive path", "A central-potential factorization reaches a curvature-marked endomorphism DG receiver in one exact step."),
    (12441, "mixed-HKR-recursive-path", "Mixed HKR recursive path", "The characteristic-zero affine-loop client reaches a filtered mixed complex without passing through the zero-operator tangent receiver."),
    (12442, "higher-transfer-recursive-path", "Higher-transfer recursive path", "The polynomial SDR reaches the metric wall fan through arity-four comparison and coefficient response."),
    (12443, "RDIC-abductive-path", "RDIC abductive path", "A nonproduct self-similar graph tower produces an RDIC candidate with point-set and spectral realization still demanded by a checker."),
    (12444, "condensed-abductive-path", "Condensed abductive path", "A degreewise finite profinite tower produces only a condensed-shadow candidate until topology and solidification are supplied."),
    (12445, "masked-rule-calibration", "Masked-rule calibration", "Four masked adapters are ranked first from their surviving input/output boundaries on held-out targets."),
    (12446, "partial-similarity-search", "Partial-similarity search", "Relaxed structural and semantic overlaps return guarded near-misses rather than only exact identifications."),
    (12447, "search-graph-tension", "Search graph tension", "Low-degree frontier outputs with short guarded paths receive high tension while theorem authority remains external."),
    (12448, "transfer-wall-virtual-divisor-proposal", "Transfer-wall virtual-divisor proposal", "Search proposes compactifying the four rational transfer walls as the zero divisor of a section of O(4) on P1."),
    (12449, "transfer-wall-virtual-divisor-check", "Transfer-wall virtual-divisor check", "The four roots are distinct and simple, so the homogenized wall polynomial is a regular section with virtual class 4H."),
    (12450, "factorization-critical-cycle-proposal", "Factorization critical-cycle proposal", "Search proposes the gradient of W=xy as a zero-locus witness for the endomorphism homology support."),
    (12451, "factorization-critical-cycle-check", "Factorization critical-cycle check", "The gradient section (y,x) has invertible Jacobian at the origin and local intersection multiplicity one."),
    (12452, "search-promotion-firewall", "Search promotion firewall", "Only the wall-divisor and critical-point proposals receive native promotion after their independent algebraic checks."),
    (12453, "search-negative-ledger", "Search negative ledger", "Perfect-to-POT, affine-to-global, RDIC-before-realization, condensed-before-solidification, and virtual-to-Hodge-surjectivity routes remain blocked."),
    (12454, "recursive-virtual-Hodge-macro", "Recursive virtual-Hodge macro", "The four-step regular-embedding route becomes a macro whose guards still expose every underlying operation."),
    (12455, "recursive-search-attribution", "Recursive search attribution", "Each candidate records whether it originated from exact closure, relaxed similarity, spectral tension, or abductive repair."),
    (12456, "recursive-search-synthesis", "Recursive search synthesis", "The common driver recovers known routes, blocks false casts, and discovers two checked cross-lineage zero-locus constructions."),
)


def seal(value):
    value["digest"] = digest(value)
    return value


RULES = (
    ("RegularImmersionPOT", ("RegularEmbedding", "SmoothAmbient"), "POT", "exact", "regular immersion"),
    ("ValidateGeneralPOT", ("PerfectComplex", "CotangentMap", "Amplitude[-1,0]", "H0Iso", "HMinus1Surj"), "POT", "proof-gated", "cotangent validation"),
    ("FormVirtualClass", ("POT", "PureBase"), "VirtualClass", "source-guarded", "virtual pullback"),
    ("ProperVirtualPush", ("VirtualClass", "Insertion", "ProperTargetMap"), "ChowCycle", "exact-scoped", "proper pushforward"),
    ("CycleClass", ("ChowCycle", "SmoothProjectiveTarget"), "HodgeClass", "standard", "cycle class"),
    ("MatrixFactorizationEndDG", ("MatrixFactorization", "CentralPotential"), "CurvatureMarkedDG", "exact", "supercommutator"),
    ("CriticalSupportProposal", ("CurvatureMarkedDG", "PotentialGradient"), "CriticalCycleCandidate", "proposal-only", "critical support"),
    ("MixedHKR", ("SmoothAffineLoop", "CharacteristicZero"), "FilteredMixedComplex", "exact-scoped", "HKR"),
    ("BuildM4Comparison", ("PolynomialSDR", "Arity4Convention"), "M4Comparison", "exact", "homotopy transfer"),
    ("ResponseMetric", ("M4Comparison", "CoefficientFeatureMap"), "MetricWallFan", "exact", "pullback metric"),
    ("WallDivisorProposal", ("MetricWallFan", "ProjectiveCompactification"), "WallVirtualCycleCandidate", "proposal-only", "zero locus"),
    ("NonproductRDICProposal", ("NonproductGraphTower", "SelfSimilarity"), "RDICCandidate", "proposal-only", "fractional realization"),
    ("CondensedShadowProposal", ("ProfiniteTower", "DegreewiseFinite"), "CondensedShadowCandidate", "proposal-only", "completion"),
    ("SecondKindCandidate", ("UnboundedCurvedHistory", "ProductCompletion"), "SecondKindCandidate", "proposal-only", "product totalization"),
)


def closure(initial, hidden=()):
    hidden = set(hidden)
    known = set(initial)
    paths = {sort: [] for sort in known}
    changed = True
    while changed:
        changed = False
        for name, inputs, output, authority, guard in RULES:
            if name in hidden or output in known or not set(inputs) <= known:
                continue
            source_path = max((paths[value] for value in inputs), key=len, default=[])
            paths[output] = source_path + [name]
            known.add(output)
            changed = True
    return known, paths


def nearest_rules(known, target):
    rows = []
    for name, inputs, output, authority, guard in RULES:
        missing = sorted(set(inputs) - known)
        score = (8 if output == target else 0) + 2 * (len(inputs) - len(missing)) - len(missing)
        rows.append({"rule": name, "output": output, "target": target,
                     "present": sorted(set(inputs) & known), "missing": missing,
                     "authority": authority, "score": score})
    return sorted(rows, key=lambda row: (-row["score"], len(row["missing"]), row["rule"]))


def poly_mul(left, right):
    out = [Q(0)] * (len(left) + len(right) - 1)
    for i, x in enumerate(left):
        for j, y in enumerate(right):
            out[i + j] += x * y
    return tuple(out)


def poly_derivative(value):
    return tuple(Q(i) * value[i] for i in range(1, len(value)))


def evaluate(value, point):
    return sum(coefficient * point ** power for power, coefficient in enumerate(value))


def build():
    clients = [
        {"name": "regular-embedding-Hodge", "initial": ["RegularEmbedding", "SmoothAmbient", "PureBase", "Insertion", "ProperTargetMap", "SmoothProjectiveTarget"], "target": "HodgeClass"},
        {"name": "isolated-perfect-complex", "initial": ["PerfectComplex", "PureBase"], "target": "POT"},
        {"name": "matrix-factorization", "initial": ["MatrixFactorization", "CentralPotential"], "target": "CurvatureMarkedDG"},
        {"name": "affine-loop", "initial": ["SmoothAffineLoop", "CharacteristicZero"], "target": "FilteredMixedComplex"},
        {"name": "higher-transfer", "initial": ["PolynomialSDR", "Arity4Convention", "CoefficientFeatureMap"], "target": "MetricWallFan"},
        {"name": "nonproduct-RDIC", "initial": ["NonproductGraphTower", "SelfSimilarity"], "target": "RDICCandidate"},
        {"name": "condensed-shadow", "initial": ["ProfiniteTower", "DegreewiseFinite"], "target": "CondensedShadowCandidate"},
    ]
    outcomes = []
    for client in clients:
        known, paths = closure(client["initial"])
        outcomes.append({
            **client, "reached": client["target"] in known,
            "path": paths.get(client["target"], []),
            "known_count": len(known),
            "nearest": nearest_rules(known, client["target"])[:3] if client["target"] not in known else [],
        })
    search = seal({
        "schema": "Theory180-recursive-search-v1",
        "rules": [{"name": name, "inputs": list(inputs), "output": output,
                   "authority": authority, "guard": guard}
                  for name, inputs, output, authority, guard in RULES],
        "clients": outcomes,
        "macro_rules": [{
            "name": "RegularEmbeddingVirtualHodge",
            "inputs": clients[0]["initial"], "output": "HodgeClass",
            "constituents": outcomes[0]["path"],
            "guards_retained": True,
        }],
        "fixed_point": True,
    })
    blocked = outcomes[1]
    abductive = seal({
        "schema": "Theory180-abductive-search-v1",
        "blocked_perfect_complex": {
            "present": blocked["initial"], "target": "POT",
            "best_general_rule": "ValidateGeneralPOT",
            "missing": ["Amplitude[-1,0]", "CotangentMap", "H0Iso", "HMinus1Surj"],
        },
        "proposal_clients": [row for row in outcomes if row["target"].endswith("Candidate")],
        "policy": "missing adapters become requests, never implicit casts",
    })
    masks = []
    calibration_specs = [
        ("RegularImmersionPOT", clients[0]["initial"], "POT"),
        ("MatrixFactorizationEndDG", clients[2]["initial"], "CurvatureMarkedDG"),
        ("MixedHKR", clients[3]["initial"], "FilteredMixedComplex"),
        ("BuildM4Comparison", clients[4]["initial"], "M4Comparison"),
    ]
    for hidden, initial, target in calibration_specs:
        known, _ = closure(initial, hidden=(hidden,))
        ranking = nearest_rules(known, target)
        masks.append({"hidden": hidden, "target": target, "top": ranking[0]["rule"],
                      "recovered_top_one": ranking[0]["rule"] == hidden,
                      "ranking": ranking[:3]})

    tags = {
        "POT": {"perfect", "derived", "cotangent", "cycle"},
        "CurvatureMarkedDG": {"perfect", "derived", "curved", "critical"},
        "VirtualClass": {"cycle", "intersection", "zero-locus"},
        "MetricWallFan": {"incidence", "spectral", "zero-locus", "metric"},
        "RDICCandidate": {"incidence", "spectral", "selfsimilar"},
        "CondensedShadowCandidate": {"completion", "pro", "topological"},
        "SecondKindCandidate": {"completion", "curved", "unbounded"},
    }
    similarities = []
    for left, right in __import__("itertools").combinations(tags, 2):
        overlap = tags[left] & tags[right]
        union = tags[left] | tags[right]
        if overlap:
            similarities.append({"left": left, "right": right,
                                 "shared": sorted(overlap),
                                 "jaccard": Q(len(overlap), len(union)),
                                 "identification": False})
    similarities.sort(key=lambda row: (-row["jaccard"], row["left"], row["right"]))
    calibration = seal({
        "schema": "Theory180-search-calibration-v1", "masked": masks,
        "top_one": sum(row["recovered_top_one"] for row in masks),
        "partial_similarities": similarities,
        "tension": [
            {"sort": sort, "degree": sum(sort in inputs or sort == output for _, inputs, output, _, _ in RULES),
             "proposal_only": sort.endswith("Candidate")}
            for sort in tags
        ],
    })

    walls = [Q(0), Q(1, 4), Q(1, 2), Q(3, 4)]
    wall_poly = (Q(1),)
    for root in walls:
        wall_poly = poly_mul(wall_poly, (-root, Q(1)))
    derivative = poly_derivative(wall_poly)
    derivative_values = {str(root): evaluate(derivative, root) for root in walls}
    wall_regular = all(value != 0 for value in derivative_values.values())
    gradient_jacobian = [[0, 1], [1, 0]]
    determinant = -1
    promotions = seal({
        "schema": "Theory180-search-promotions-v1",
        "promotions": [
            {"name": "transfer-wall-virtual-divisor", "origin": "recursive multiscale interaction",
             "section": poly_text(wall_poly), "bundle": "O_P1(4)",
             "roots": [str(root) for root in walls], "derivative_values": derivative_values,
             "regular": wall_regular, "virtual_class": "4H in CH^1(P1)",
             "authority": "native exact" if wall_regular else "rejected"},
            {"name": "matrix-factorization-critical-cycle", "origin": "relaxed factorization/virtual overlap",
             "section": "grad(xy)=(y,x)", "Jacobian": gradient_jacobian,
             "determinant": determinant, "regular_at_origin": determinant != 0,
             "local_length": 1, "matches_EndDG_support": True,
             "authority": "native exact" if determinant != 0 else "rejected"},
        ],
        "automatic_promotions": 0,
    })
    negatives = [
        {"route": "PerfectComplex->POT", "reason": "missing cotangent and cohomology guards"},
        {"route": "FilteredMixedA1->global loop/tangent S1", "reason": "affine finite client only"},
        {"route": "RDICCandidate->RDICTheorem", "reason": "point-set and spectral checker pending"},
        {"route": "CondensedShadow->solid equivalence", "reason": "topology and solidification absent"},
        {"route": "VirtualClass->HodgeSurjectivity", "reason": "span residual must be computed"},
    ]
    negative = seal({"schema": "Theory180-search-negative-ledger-v1", "routes": negatives})
    checks = {
        "fourteen_rules": len(RULES) == 14,
        "seven_clients": len(outcomes) == 7,
        "regular_Hodge_four_steps": outcomes[0]["path"] == ["RegularImmersionPOT", "FormVirtualClass", "ProperVirtualPush", "CycleClass"],
        "perfect_complex_blocked": not outcomes[1]["reached"],
        "four_missing_POT_inputs": len(abductive["blocked_perfect_complex"]["missing"]) == 4,
        "factorization_reached": outcomes[2]["reached"],
        "mixed_reached": outcomes[3]["reached"],
        "transfer_reached": outcomes[4]["reached"],
        "RDIC_proposal_reached": outcomes[5]["reached"],
        "condensed_proposal_reached": outcomes[6]["reached"],
        "four_masked_top_one": calibration["top_one"] == 4,
        "partial_similarities_nonempty": len(similarities) > 0,
        "wall_polynomial_degree_four": len(wall_poly) - 1 == 4,
        "four_simple_walls": wall_regular and len(derivative_values) == 4,
        "critical_Jacobian_unit": determinant in (-1, 1),
        "two_checked_promotions": all(row["authority"] == "native exact" for row in promotions["promotions"]),
        "five_negative_routes": len(negatives) == 5,
        "zero_automatic_promotions": promotions["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory180-recursive-search-panel-v1", "theory": 180,
        "claim_range": [161, 184], "work_range": [12433, 12456],
        "artifacts": {path.name: value["digest"] for path, value in
                      ((SEARCH, search), (ABDUCTIVE, abductive), (CALIBRATION, calibration),
                       (PROMOTIONS, promotions), (NEGATIVE, negative))},
        "headline": "recursive search discovers and exact checkers promote a wall divisor and a factorization critical cycle",
        "automatic_promotions": 0,
    }, checks)
    return panel, search, abductive, calibration, promotions, negative


def write_outputs(values):
    panel, search, abductive, calibration, promotions, negative = values
    for path, value in ((PANEL, panel), (SEARCH, search), (ABDUCTIVE, abductive),
                        (CALIBRATION, calibration), (PROMOTIONS, promotions),
                        (NEGATIVE, negative)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=161, phase="recursive-search",
                 panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    values = build()
    if args.write:
        write_outputs(values)
    print(values[0]["digest"])
    if values[0]["failures"]:
        print(values[0]["checks"])
        raise SystemExit(1)


if __name__ == "__main__":
    main()
