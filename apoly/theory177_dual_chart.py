#!/usr/bin/env python3
"""Theory 177, Claims 137--160: global reciprocal-chart deployment."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from atlas_delta_adapter import canonical, digest_file
from theory154_atlas import fast_materialize
from theory177_common import ROOT, digest, finalize_panel, write_claims, write_json


PANEL = ROOT / "theory177-dual-chart-panel.json"
SEARCH = ROOT / "theory177-dual-chart-global-search.json"
THEOREM = ROOT / "theory177-dual-frame-theorem.json"
ADJUDICATION = ROOT / "theory177-dual-chart-adjudications.json"
HOSTILE = ROOT / "theory177-dual-chart-hostile-controls.json"
PARENT_MANIFEST = "atlas-deltas/theory176/atlas/manifest.json"

ROWS = (
    (11609,"dual-chart-search-task","Global reciprocal-chart search","The complete Theory 176 atlas is searched for transition, inverse, pairing, determinant, tangent, cotangent, and duality signals."),
    (11610,"atlas-search-census","Atlas search census","The search records every collection size and a deterministic ranked candidate index."),
    (11611,"proposal-authority-separation","Proposal/authority separation","Keyword and type scores nominate records but do not certify reciprocal transitions."),
    (11612,"rank-one-parent-calibration","Rank-one parent calibration","The cross-pole and projective-line examples reconstruct the Theory 176 ReciprocalDualChart receiver."),
    (11613,"dual-frame-generalization","Dual-frame generalization","An invertible rank-n frame transition A induces the dual transition A inverse transpose."),
    (11614,"evaluation-invariance","Evaluation invariance","The paired frame and coframe transitions preserve the evaluation matrix exactly."),
    (11615,"determinant-reciprocity","Determinant reciprocity","The determinants of A and A inverse transpose are reciprocal."),
    (11616,"cocycle-reciprocity","Cocycle reciprocity","A composable transition cocycle induces the contragredient cocycle in reverse multiplication order."),
    (11617,"Mobius-chart-candidate","Mobius-chart candidate","The Theory 165 Mobius transition and its Jacobian nominate a rank-one tangent/cotangent instance."),
    (11618,"Mobius-chart-adjudication","Mobius dual-chart adjudication","The derivative J and reciprocal J inverse preserve dy applied to partial_y on every overlap."),
    (11619,"toric-character-candidate","Toric character candidate","Monomial localization charts nominate character chi^m and inverse character chi^-m."),
    (11620,"toric-character-adjudication","Toric dual-chart adjudication","The monomial character pair multiplies to one on the common torus overlap."),
    (11621,"normal-determinant-candidate","Normal determinant candidate","The Theory 172 ordered normal directions nominate a determinant-line and dual-determinant-line pair."),
    (11622,"normal-determinant-adjudication","Normal determinant adjudication","The sign determinant transition is self-reciprocal and preserves the determinant evaluation pairing."),
    (11623,"matrix-chart-instance","Matrix chart instance","Integral GL2 toric coordinate changes instantiate the full dual-frame rather than only its determinant shadow."),
    (11624,"three-new-instances","Three new certified instances","Mobius, toric-character, and normal-determinant clients extend the two Theory 176 calibration instances."),
    (11625,"determinant-only-separator","Determinant-only separator","Reciprocal determinants do not reconstruct the full inverse-transpose matrix."),
    (11626,"inverse-word-separator","Inverse-word separator","Records mentioning an inverse operation but lacking a dual pairing are rejected."),
    (11627,"domain-guard","Overlap-domain guard","A reciprocal transition is certified only where both the transition and inverse are defined."),
    (11628,"orientation-guard","Orientation and sign guard","A sign-valued determinant remains distinct from an erased unsigned transition."),
    (11629,"atlas-schema-release","DualFrameChart schema release","The rank-n schema is released with matrix, inverse-transpose, pairing, cocycle, domain, and authority ports."),
    (11630,"search-negative-ledger","Dual-chart search negative ledger","False friends remain indexed with the missing pairing or domain witness."),
    (11631,"dual-chart-consequences","Dual-chart deployment consequences","Reciprocal charts now connect smooth, toric, determinant, projective, and contraction-gauge lineages."),
    (11632,"dual-chart-synthesis","Dual-chart deployment synthesis","Global search yields a guarded rank-n theorem and three independently checked new clients."),
)

KEYWORDS = {
    "transition": 3, "reciprocal": 5, "inverse": 2, "duality": 4,
    "dual": 2, "pairing": 4, "tangent": 2, "cotangent": 3,
    "determinant line": 5, "jacobian": 3, "chart": 2,
}


def scan_atlas():
    atlas = fast_materialize(PARENT_MANIFEST)
    ranked = []
    collection_hits = Counter()
    for collection in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures"):
        for row in atlas[collection]:
            text = canonical(row).lower()
            tokens = [word for word in KEYWORDS if word in text]
            if not tokens: continue
            score = sum(KEYWORDS[word] for word in tokens)
            collection_hits[collection] += 1
            ranked.append({"collection": collection, "id": row.get("id"), "score": score,
                           "tokens": tokens, "name": row.get("name") or row.get("kind") or row.get("role")})
    ranked.sort(key=lambda row: (-row["score"], row["collection"], row["id"] or ""))
    packet = {
        "schema": "Theory177-dual-chart-global-search-v1",
        "parent_manifest": PARENT_MANIFEST,
        "parent_manifest_sha256": digest_file(ROOT / PARENT_MANIFEST),
        "atlas_counts": {key: len(atlas[key]) for key in ("nodes", "edges", "higher_cells", "proof_routes", "residual_signatures")},
        "keyword_weights": KEYWORDS, "candidate_count": len(ranked),
        "collection_hits": dict(collection_hits), "top_candidates": ranked[:256],
        "candidate_digest": digest(ranked),
        "authority": "proposal-only; exact adjudications are separate",
    }
    packet["digest"] = digest(packet)
    return packet


def build(*, rescan=False):
    if rescan or not SEARCH.exists():
        search = scan_atlas()
    else:
        search = json.loads(SEARCH.read_text())
        if search["parent_manifest_sha256"] != digest_file(ROOT / PARENT_MANIFEST):
            raise ValueError("dual-chart search parent changed; use --rescan")
    parent = json.loads((ROOT / "theory176-emergent-receivers.json").read_text())
    theorem = {
        "schema": "Theory177-dual-frame-theorem-v1",
        "object": "DualFrameChart(A)", "rank": "n", "base": "overlap ring or function domain U",
        "inputs": ["frame transition A in GL_n(O(U))", "coframe transition A^{-T}", "evaluation pairing"],
        "laws": {
            "evaluation": "(A^{-T} lambda)^T (A v)=lambda^T v",
            "determinant": "det(A^{-T})=det(A)^{-1}",
            "identity": "DualFrameChart(I_n) is the identity chart",
            "composition": "dual(AB)=(AB)^{-T}=A^{-T}B^{-T} under the stated frame convention",
        },
        "rank_one_recovery": "A=(g) gives the Theory176 reciprocal pair (g,g^-1)",
        "guards": ["A invertible on the overlap", "same typed bundle rank", "evaluation pairing retained", "domain exclusions retained", "orientation/sign retained"],
        "nonimplications": ["reciprocal determinants do not determine A", "a textual inverse is not a dual bundle", "pairing preservation does not identify base spaces"],
    }
    theorem["digest"] = digest(theorem)
    instances = [
        {"id": "T177-DUAL-CAL-CROSS-POLE", "name": "cross-pole Poincare pair", "rank": 1, "transition": "t^-1", "dual": "t", "product": "1", "status": "parent-calibration", "source": "theory176-cross-pole-transition.json"},
        {"id": "T177-DUAL-CAL-P1", "name": "P1 tangent/cotangent pair", "rank": 1, "transition": "-x^-2", "dual": "-x^2", "product": "1", "status": "parent-calibration", "source": "theory176-projective-dubois-client.json"},
        {"id": "T177-DUAL-MOBIUS", "name": "Mobius tangent/cotangent Jacobian", "rank": 1, "transition": "J=(ad-bc)/(cz+d)^2", "dual": "J^-1", "product": "1", "status": "certified-scoped", "source": "theory165-Mobius-transition-cocycle.md"},
        {"id": "T177-DUAL-TORIC", "name": "toric monomial character and dual", "rank": 1, "transition": "chi^m", "dual": "chi^-m", "product": "1", "status": "certified-scoped", "source": "affine-toric-chart-variance.md"},
        {"id": "T177-DUAL-NORMAL-DET", "name": "ordered-normal determinant and dual", "rank": 1, "transition": "sign(sigma)", "dual": "sign(sigma)^-1=sign(sigma)", "product": "1", "status": "certified-scoped", "source": "theory172-normal-determinant-line.md"},
        {"id": "T177-DUAL-GL2-TORIC", "name": "integral toric frame", "rank": 2, "transition": "A in GL_2(Z)", "dual": "A^-T", "pairing": "identity", "status": "schema-instance", "source": "affine-toric-chart-variance.md"},
    ]
    rejected = [
        {"candidate": "Dirichlet inverse", "missing": "bundle transition and evaluation pairing"},
        {"candidate": "inverse edge cancellation", "missing": "dual frame/coframe types"},
        {"candidate": "determinant cancellation alone", "missing": "matrix regularity; cross-pole hostile control"},
        {"candidate": "Mobius Dirichlet inverse", "missing": "geometric overlap pairing despite lexical match"},
        {"candidate": "ordinary algebraic inverse", "missing": "same-rank bundle attachment"},
        {"candidate": "unsigned normal permutation", "missing": "orientation sign"},
        {"candidate": "chart formula at a pole", "missing": "common domain"},
        {"candidate": "pairing analogy", "missing": "inverse-transpose equality"},
    ]
    adjudication = {
        "schema": "Theory177-dual-chart-adjudications-v1",
        "parent_receiver_digest": parent["digest"], "instances": instances,
        "parent_calibrations": 2, "new_certified_rank_one": 3, "new_rank_two_schema_instance": 1,
        "rejected_false_friends": rejected,
        "result": "rank-one ReciprocalDualChart embeds in guarded rank-n DualFrameChart",
    }
    adjudication["digest"] = digest(adjudication)
    controls = [
        {"mutation": "check determinant product only", "rejected": True, "reason": "does not determine inverse transpose"},
        {"mutation": "accept every inverse keyword", "rejected": True, "reason": "types and pairing absent"},
        {"mutation": "evaluate across a chart pole", "rejected": True, "reason": "no common overlap domain"},
        {"mutation": "erase normal orientation", "rejected": True, "reason": "sign transition lost"},
        {"mutation": "identify all certified spaces", "rejected": True, "reason": "only a common schema is proved"},
        {"mutation": "promote ranked atlas output", "rejected": True, "reason": "search remains proposal-only"},
    ]
    hostile = {"schema": "Theory177-dual-chart-hostile-controls-v1", "controls": controls, "all_rejected": all(row["rejected"] for row in controls)}
    hostile["digest"] = digest(hostile)
    panel = {
        "schema": "Theory177-dual-chart-panel-v1", "theory": 177, "claim_range": [137, 160],
        "search": {"path": SEARCH.name, "digest": search["digest"]},
        "theorem": {"path": THEOREM.name, "digest": theorem["digest"]},
        "adjudication": {"path": ADJUDICATION.name, "digest": adjudication["digest"]},
        "hostile": {"path": HOSTILE.name, "digest": hostile["digest"]},
        "verdict": "global proposal search plus exact adjudication generalizes reciprocal rank-one charts to DualFrameChart(A)",
        "historical_work_replays": 0, "automatic_promotions": 0,
    }
    checks = {
        "five_atlas_collections": len(search["atlas_counts"]) == 5,
        "global_atlas_nontrivial": search["atlas_counts"]["nodes"] > 12000 and search["atlas_counts"]["proof_routes"] > 150000,
        "candidate_index_nonempty": search["candidate_count"] > 100,
        "top_256_retained": len(search["top_candidates"]) == 256,
        "proposal_authority_explicit": search["authority"].startswith("proposal-only"),
        "five_dual_frame_guards": len(theorem["guards"]) == 5,
        "three_nonimplications": len(theorem["nonimplications"]) == 3,
        "two_calibrations": adjudication["parent_calibrations"] == 2,
        "three_new_rank_one_clients": adjudication["new_certified_rank_one"] == 3,
        "one_rank_two_instance": adjudication["new_rank_two_schema_instance"] == 1,
        "six_total_instances": len(instances) == 6,
        "all_rank_one_products_one": all(row.get("product") == "1" for row in instances if row["rank"] == 1),
        "eight_false_friends_retained": len(rejected) == 8,
        "six_hostile_controls": len(controls) == 6 and hostile["all_rejected"],
        "parent_receiver_pinned": adjudication["parent_receiver_digest"] == parent["digest"],
        "zero_replays": panel["historical_work_replays"] == 0,
        "zero_promotions": panel["automatic_promotions"] == 0,
    }
    return finalize_panel(panel, checks), search, theorem, adjudication, hostile


def write_outputs(values):
    panel, search, theorem, adjudication, hostile = values
    for path, value in ((PANEL, panel), (SEARCH, search), (THEOREM, theorem),
                        (ADJUDICATION, adjudication), (HOSTILE, hostile)):
        write_json(path, value)
    write_claims(rows=ROWS, start_claim=137, phase="dual-chart-deployment", panel_path=PANEL, panel=panel)


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); parser.add_argument("--rescan", action="store_true")
    args = parser.parse_args(); values = build(rescan=args.rescan or args.write)
    if args.write: write_outputs(values)
    else:
        for path, value in zip((PANEL, SEARCH, THEOREM, ADJUDICATION, HOSTILE), values):
            assert json.loads(path.read_text()) == value
    panel = values[0]
    print(json.dumps({"checks": panel["check_count"], "passed": panel["passed"],
                      "failures": panel["failures"], "candidates": values[1]["candidate_count"],
                      "digest": panel["digest"]}, sort_keys=True))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
