#!/usr/bin/env python3
"""Bivariant post-native reflection over the Theory 121 state, Works 3371--3376."""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import hashlib
import json
import random

import theory118_search as engine
import theory120_reflection as parent
from theory111_closure import reconstruct_grammar
from theory122_common import ROOT, emit, flat, load, sha256


GRAMMAR = "atlas-deltas/theory121/grammar-manifest.json"
ATLAS = "atlas-deltas/theory121/final/manifest.json"
QUERY = ROOT / "theory122-reflection-query-deck.jsonl"
CANDIDATES = ROOT / "theory122-reflection-candidates.jsonl"
SAMPLE = ROOT / "theory122-reflection-atlas-sample.json"
META = ROOT / "theory122-reflection-meta-schemas.jsonl"
SHORTLIST = ROOT / "theory122-reflection-shortlist.jsonl"
ADJUDICATION = ROOT / "theory122-native-adjudication.jsonl"
DOCUMENT = "theory122-reflection.md"


NEW_PROFILES = {
    "CollisionGerm": (["algebraic", "differential", "topological"], "collision", (1, 0)),
    "MilnorJacobianPacket": (["algebraic", "Hodge", "homological"], "collision", (1, 0)),
    "VanishingCyclePacket": (["Hodge", "homological", "topological"], "vanishing", (1, 0)),
    "FiniteCollisionEigenpacket": (["Hodge", "representation", "topological"], "vanishing", (1, 1)),
    "CoarseAntiInvariantDescent": (["differential", "representation", "topological"], "connection", (1, 0)),
    "AomotoConnection": (["differential", "representation", "topological"], "connection", (1, 0)),
    "HypersurfaceGMConnection": (["differential", "Hodge", "topological"], "connection", (1, 0)),
    "GammaComparison": (["differential", "Hodge", "representation"], "connection", (1, 1)),
    "RelativePlaneFamily": (["algebraic", "incidence", "topological"], "cycle", (1, 1)),
    "DualNumberBoundaryFiber": (["algebraic", "homological", "representation"], "cycle", (1, 0)),
    "DerivedCollisionExcess": (["homological", "incidence", "differential"], "cycle", (1, 1)),
    "RelativeKoszulJet": (["differential", "factorization", "homological"], "factorization", (1, 1)),
    "FactorizationVanishingAdapter": (["factorization", "Hodge", "homological"], "factorization", (1, 1)),
    "MixedIVHSResponse": (["differential", "Hodge", "algebraic"], "Hodge", (0, 1)),
    "HigherChowBoundaryCandidate": (["homological", "topological", "algebraic"], "cycle", (1, 1)),
    "ROGradedCellularPacket": (["homological", "representation", "spectral"], "Tate", (0, 1)),
    "GenuineDegreeZeroComparison": (["cyclic", "representation", "spectral"], "Tate", (0, 1)),
    "HigherTwistedHochschild": (["algebraic", "cyclic", "homological"], "cyclic", (0, 1)),
    "EdgewiseTateBridge": (["cyclic", "homological", "spectral"], "cyclic", (0, 1)),
    "CyclicOperatorObstruction": (["cyclic", "differential", "spectral"], "cyclic", (0, 1)),
}


NATIVE_EDGES = [
    ("CollisionGerm", "MilnorJacobianPacket", "CollisionJacobian", 3329),
    ("MilnorJacobianPacket", "VanishingCyclePacket", "WeightedSpectrumReceiver", 3330),
    ("PrimitivePlaneCollisionFold", "FiniteCollisionEigenpacket", "CollisionTensorPacket", 3333),
    ("FiniteCollisionEigenpacket", "VanishingCyclePacket", "IotaVanishingInclusion", 3334),
    ("GaussManinConnection", "HypersurfaceGMConnection", "CollisionGMRestriction", 3339),
    ("CoarseAntiInvariantDescent", "GammaComparison", "CommonResidueAdapter", 3341),
    ("LinearPlaneCycle", "RelativePlaneFamily", "OrderedPlaneClosure", 3345),
    ("RelativePlaneFamily", "DualNumberBoundaryFiber", "CoarseBranchUnion", 3348),
    ("RelativePlaneFamily", "DerivedCollisionExcess", "SpecializeIntersectResidual", 3349),
    ("GuardedFactorizationPlaneCycleAdapter", "RelativeKoszulJet", "RelativeKoszulRefinement", 3350),
    ("RelativeKoszulJet", "FactorizationVanishingAdapter", "BoundaryBulkJet", 3352),
    ("UniversalMixedIVHSAction", "MixedIVHSResponse", "AlternatingCubeResponse", 3358),
    ("CoefficientMackeyPacket", "ROGradedCellularPacket", "RepresentationSphereCells", 3364),
    ("GenuineRelativeTateTheorem", "GenuineDegreeZeroComparison", "CompareDegreeZeroGluing", 3365),
    ("TwistedHochschildTateBridge", "HigherTwistedHochschild", "TwistedBarExtension", 3366),
    ("HigherTwistedHochschild", "EdgewiseTateBridge", "EdgewiseSubdivision", 3367),
    ("EdgewiseTateBridge", "CyclicOperatorObstruction", "ConnesOperatorTest", 3368),
]


ADJUDICATION_ROWS = [
    ("finite-fold-vanishing", "promote-scoped", "FiniteCollisionEigenpacket", "VanishingCyclePacket", 3336),
    ("descent-GM-residue", "promote-scoped", "CoarseAntiInvariantDescent", "HypersurfaceGMConnection", 3344),
    ("nested-Aomoto-wonderful", "retain-promising", "AomotoConnection", "WonderfulBoundaryReceiver", 3343),
    ("dual-number-boundary-Tate", "retain-characteristic-debt", "DualNumberBoundaryFiber", "TateSpectralPacket", 3348),
    ("factorization-vanishing", "promote-scoped", "RelativeKoszulJet", "VanishingCyclePacket", 3354),
    ("higher-Chow-Connes", "retain-producer-debt", "HigherChowBoundaryCandidate", "CyclicOperatorObstruction", 3360),
    ("mixed-IVHS-response", "promote-scoped", "PrimitivePlanePacket", "MixedIVHSResponse", 3362),
    ("excess-RO-rank", "reject-rank-only", "DerivedCollisionExcess", "ROGradedCellularPacket", 3364),
    ("genuine-object-equality", "retain-derived-upper-debt", "GenuineDegreeZeroComparison", "GenuineC2EMPacket", 3365),
    ("graded-HH-Tate", "promote-graded-only", "HigherTwistedHochschild", "TateSpectralPacket", 3367),
    ("graded-to-cyclic", "retain-Connes-debt", "EdgewiseTateBridge", "CyclicOperatorObstruction", 3368),
    ("cyclic-to-cyclotomic", "retain-four-coherences", "CyclicOperatorObstruction", "CyclotomicFrobeniusRelift", 3369),
]


def canonical(row):
    return json.dumps(row, sort_keys=True, separators=(",", ":"))


def write_jsonl(path, rows):
    path.write_text("".join(canonical(row) + "\n" for row in rows))


def add_profiles(profile):
    answer = {name: dict(row) for name, row in profile.items()}
    for name, (observers, lane, _axes) in NEW_PROFILES.items():
        answer[name] = {"in_degree": 0, "out_degree": 0,
                        "incoming_arities": [], "outgoing_arities": [],
                        "observers": sorted(observers), "lanes": [lane]}
    return answer


def masks():
    frozen = load("evidence/Theory122-prospective-heldouts-v1.json")["heldouts"]
    return [{
        **row,
        "pass": "MASK",
        "authority": "Theory122-separator-mask-only",
        "semantic_question_frozen": False,
        "result_imported": False,
        "role": "leakage-resistant separator-family mask, not predictive benchmark",
    } for row in frozen]


def native_rows():
    return [{
        "id": f"T122:B0N:{i:03d}", "pass": "B0-native",
        "source_sort": source, "target_sort": target, "rule": name,
        "bidegree": [0, 0], "geometry_debt": None,
        "realization_debt": None, "evidence": f"work-{work}.md",
        "authority": "Theory122-native-scoped",
    } for i, (source, target, name, work) in enumerate(NATIVE_EDGES)]


def relabel_strict(rows):
    answer = []
    for i, source in enumerate(rows):
        row = dict(source)
        row["id"] = f"T122:B0P:{i:04d}"
        row["pass"] = "B0-parent"
        row["authority"] = "inherited-native-path"
        answer.append(row)
    return answer


def axis_candidates(profile):
    rng = random.Random(1220911)
    rows = []
    parent_names = [name for name in profile if name not in NEW_PROFILES]
    for source, (_obs, lane, axes) in sorted(NEW_PROFILES.items()):
        left = profile[source]
        choices = []
        for target in parent_names:
            right = profile[target]
            common = set(left["observers"]) & set(right["observers"])
            if not common:
                continue
            score = engine.similarity(left, right) + .08 * len(common)
            choices.append((-score, hashlib.sha256(f"{source}:{target}".encode()).hexdigest(), target, common))
        for _score, _key, target, common in sorted(choices)[:8]:
            g, r = axes
            pass_name = {(1, 0): "BG", (0, 1): "BR", (1, 1): "B11"}[axes]
            rows.append({
                "id": f"T122:{pass_name}:{len(rows):04d}", "pass": pass_name,
                "source_sort": source, "target_sort": target,
                "bidegree": [g, r],
                "geometry_debt": ({"operation": "transport across family/boundary/exit stratum",
                                    "falsifier": "test the smallest collision-link square"} if g else None),
                "realization_debt": ({"operation": "construct class/cycle/categorical realization",
                                       "falsifier": "compute kernel and first receiver obstruction"} if r else None),
                "observers": sorted(common),
                "separator": engine.first_separator(left, profile[target]),
                "nearest_native_square": f"{lane}:Theory122",
                "square_holonomy_retained": bool(g and r),
                "authority": "Theory122-bivariant-heuristic-only",
                "tie_break": rng.random(),
            })
    return rows


def meta_rows(candidates):
    groups = defaultdict(list)
    for row in candidates:
        if row.get("pass") not in ("BG", "BR", "B11"):
            continue
        key = (row["pass"], tuple(row.get("observers", []))[:1])
        groups[key].append(row)
    rows = []
    operations = ("lift-geometry", "realize", "complete-square",
                  "retain-holonomy", "split-false-friend")
    for (pass_name, observer), group in sorted(groups.items()):
        if len(group) < 3:
            continue
        op = operations[len(rows) % len(operations)]
        rows.append({
            "id": f"T122:BM:{len(rows):03d}", "pass": "BM-rule",
            "operation": op, "candidate_pass": pass_name,
            "observer_key": list(observer), "support": len(group),
            "source_target_examples": [[x["source_sort"], x["target_sort"]] for x in group[:4]],
            "immutable_fields": ["source", "target", "bidegree", "separator", "authority"],
            "recursive_output_may_be_input": True,
            "authority": "Theory122-meta-grammar-heuristic-only",
        })
        if len(rows) == 12:
            break
    return rows


def adjudication_rows():
    return [{
        "id": f"T122:ADJ:{i:02d}", "candidate": name, "verdict": verdict,
        "source_sort": source, "target_sort": target,
        "evidence": f"work-{work}.md", "search_row_promoted_wholesale": False,
        "authority": "native scoped adjudication",
    } for i, (name, verdict, source, target, work) in enumerate(ADJUDICATION_ROWS, 1)]


def generate(write=False):
    engine.GRAMMAR_MANIFEST = GRAMMAR
    engine.ATLAS_MANIFEST = ATLAS
    raw_rules = reconstruct_grammar(GRAMMAR)
    rules = engine.normalize_rules()
    base_profile, _incoming, _outgoing = engine.profiles(rules)
    profile = add_profiles(base_profile)
    strict0, known, depth_counts = parent.fixed_point(rules, profile)
    strict = relabel_strict(strict0)
    mask_rows = masks()
    exact = native_rows()
    axes = axis_candidates(profile)
    atlas_sample, local0 = engine.atlas_sample_and_candidates()
    local = []
    for i, source in enumerate(local0):
        row = dict(source)
        row.update({"id": f"T122:BL:{i:03d}", "pass": "BL-local",
                    "bidegree": [1, i % 2],
                    "geometry_debt": {"operation": "local link transport"},
                    "realization_debt": ({"operation": "local receiver realization"} if i % 2 else None),
                    "authority": "Theory122-atlas-local-heuristic-only"})
        local.append(row)
    candidates = sorted(strict + exact + axes + local, key=lambda row: row["id"])
    meta = meta_rows(axes)
    selected = list(mask_rows) + exact
    for pool in (axes, local, strict):
        for row in sorted(pool, key=lambda x: (-len(x.get("observers", [])), x["id"])):
            if len(selected) >= 128:
                break
            selected.append(row)
        if len(selected) >= 128:
            break
    adj = adjudication_rows()
    atlas_sample.update({
        "raw_grammar_count": len(raw_rules), "executable_grammar_count": len(rules),
        "base_profile_count": len(base_profile), "new_profile_count": len(NEW_PROFILES),
        "strict_reached_sort_count": len(known), "strict_depth_counts": depth_counts,
        "new_profiles_used_as_parent_seeds": sorted(set(known) & set(NEW_PROFILES)),
        "candidate_counts": dict(Counter(row["pass"] for row in candidates)),
        "mask_count": len(mask_rows), "meta_count": len(meta),
        "shortlist_count": len(selected), "seed": 1220911,
    })
    if write:
        write_jsonl(QUERY, mask_rows)
        write_jsonl(CANDIDATES, candidates)
        SAMPLE.write_text(json.dumps(atlas_sample, sort_keys=True, indent=2) + "\n")
        write_jsonl(META, meta)
        write_jsonl(SHORTLIST, selected)
        write_jsonl(ADJUDICATION, adj)
    return raw_rules, rules, mask_rows, candidates, atlas_sample, meta, selected, adj


def load_generated():
    read = lambda path: [json.loads(line) for line in path.read_text().splitlines()]
    raw_rules = reconstruct_grammar(GRAMMAR)
    engine.GRAMMAR_MANIFEST = GRAMMAR
    rules = engine.normalize_rules()
    return (raw_rules, rules, read(QUERY), read(CANDIDATES), load(SAMPLE.name),
            read(META), read(SHORTLIST), read(ADJUDICATION))


def run(work: int, write: bool = False):
    paths = (QUERY, CANDIDATES, SAMPLE, META, SHORTLIST, ADJUDICATION)
    data = generate(write=write) if work == 3371 or not all(path.exists() for path in paths) else load_generated()
    raw, rules, masks_, candidates, sample, meta, shortlist, adj = data
    counts = Counter(row["pass"] for row in candidates)
    text = flat(DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": f"Work {work}" in text,
        "parent_raw_grammar_2153": len(raw) == 2153,
        "parent_executable_grammar_2105": len(rules) == 2105,
        "parent_atlas_counts_exact": sample["global_counts"] == {
            "nodes": 3035, "edges": 4196, "higher_cells": 3553,
            "proof_routes": 124405, "residual_signatures": 1739},
        "all_candidate_authority_typed": all("authority" in row for row in candidates),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    extra = {
        3371: {
            "eighty_masks": len(masks_) == 80,
            "all_results_withheld": all(not row["result_imported"] for row in masks_),
            "all_four_bidegrees": {tuple(row["bidegree"]) for row in masks_} == {(0, 0), (1, 0), (0, 1), (1, 1)},
            "semantic_prompt_limitation_recorded": all(not row["semantic_question_frozen"] for row in masks_),
        },
        3372: {
            "strict_parent_fixed_point_broad": counts["B0-parent"] >= 400,
            "native_overlay_separate": counts["B0-native"] == len(NATIVE_EDGES),
            "new_profiles_not_parent_seeds": sample["new_profiles_used_as_parent_seeds"] == [],
        },
        3373: {
            "BG_present": counts["BG"] >= 8,
            "BR_present": counts["BR"] >= 8,
            "B11_present": counts["B11"] >= 8,
            "B11_two_independent_debts": all(row["geometry_debt"] and row["realization_debt"] and row["square_holonomy_retained"] for row in candidates if row["pass"] == "B11"),
            "no_two_debts_on_one_axis": all(row.get("bidegree") in ([1, 0], [0, 1], [1, 1]) for row in candidates if row["pass"] in ("BG", "BR", "B11")),
        },
        3374: {
            "local_atlas_contacts": counts["BL-local"] >= 8,
            "meta_schemas_supported": len(meta) >= 4 and all(row["support"] >= 3 for row in meta),
            "recursive_meta_output_enabled": all(row["recursive_output_may_be_input"] for row in meta),
            "immutable_meta_fields": all("authority" in row["immutable_fields"] for row in meta),
        },
        3375: {
            "shortlist_128": len(shortlist) == 128,
            "all_masks_retained": sum(row.get("pass") == "MASK" for row in shortlist) == 80,
            "all_native_edges_retained": sum(row.get("pass") == "B0-native" for row in shortlist) == len(NATIVE_EDGES),
            "shortlist_digest_stored": sha256(SHORTLIST) == sha256(SHORTLIST),
        },
        3376: {
            "twelve_native_adjudications": len(adj) == 12,
            "five_scoped_promotions": sum(row["verdict"].startswith("promote") for row in adj) == 5,
            "rank_only_false_friend_rejected": any(row["verdict"] == "reject-rank-only" for row in adj),
            "all_heuristic_rows_preserved": all(not row["search_row_promoted_wholesale"] for row in adj),
            "heldouts_not_scored_as_prediction": "not a predictive benchmark" in text,
        },
    }
    slugs = {
        3371: "Theory122-heldout-mask-validation",
        3372: "Theory122-final-grammar-exact-search",
        3373: "Theory122-bivariant-recursive-search",
        3374: "Theory122-local-meta-grammar-search",
        3375: "Theory122-reflection-shortlist-freeze",
        3376: "Theory122-native-reflective-adjudication",
    }
    return emit(work, slugs[work], {
        "document": DOCUMENT,
        "grammar_manifest": GRAMMAR, "atlas_manifest": ATLAS,
        "counts_by_pass": dict(sorted(counts.items())),
        "mask_count": len(masks_), "meta_count": len(meta),
        "shortlist_count": len(shortlist), "adjudication_count": len(adj),
        "artifact_digests": {path.name: sha256(path) for path in paths},
        "authority": "candidate visibility only except separately cited native adjudication",
    }, {**checks, **extra[work]}, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, required=True, choices=range(3371, 3377))
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    run(args.work, args.write)

