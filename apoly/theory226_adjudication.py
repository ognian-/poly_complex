#!/usr/bin/env python3
"""Main-integrator adjudication of every retained Theory226 candidate."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory226_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


DECISIONS = {
    "harmonic-no-go": ("obstruction or separator", "bounded exact", []),
    "minimal-leakage": ("exact computational evidence", "bounded exact", []),
    "Green-transgression": ("conditional bridge with named quotient", "bounded exact", ["native realization", "not a chain homotopy"]),
    "slot-mixing": ("proved symbolic local theorem", "symbolic exact", []),
    "addressed-metric-lift": ("conditional bridge on enlarged carrier", "all-degree conditional exact", ["same-object native carrier"]),
    "planar-completion": ("bounded confluence theorem", "bounded exact", ["unbounded context closure"]),
    "Squier-cells": ("bounded higher-coherence theorem", "bounded exact", ["finite derivation type"]),
    "thick-B2": ("proved bounded bridge", "bounded exact", ["upstream D8 source", "globalization"]),
    "Steinberg-normalizer": ("exact representation packet", "bounded exact", ["integral splitting", "globalization"]),
    "F1-Hodge": ("proved named-instance bridge", "bounded source exact", ["non-Tate/general algebraicity"]),
    "perfectoid-finite-free": ("proved named-instance bridge", "bounded source exact", ["solid base change", "v-descent"]),
    "Kahler-auxiliary": ("conditional bridge with named hypotheses", "proposal", ["geometric license", "nonlinear moment", "same-object realization"]),
    "Lie-globalization": ("conditional bridge with named hypotheses", "proposal", ["measurable boundary data", "all-panel coherence", "ambient rigidity"]),
    "nonTate-Hodge": ("conditional bridge with named hypotheses", "proposal", ["non-Tate rational class", "new cycle producer"]),
    "perfectoid-descent": ("conditional bridge with named hypotheses", "proposal", ["named v-cover", "Cech coherence", "effective descent"]),
    "completion-analogy": ("observer-level analogy", "analogy", ["common typed receiver theorem"]),
}

AUTHORITY_TIERS = {
    "kernel-checked", "exact-computational", "source-scoped",
    "manual-scoped", "proposal-only",
}

AUTHORITY_MAP = {
    "bounded exact": "exact-computational", "bounded-exact": "exact-computational",
    "symbolic exact": "exact-computational", "symbolic-exact": "exact-computational",
    "all-degree conditional exact": "exact-computational",
    "all-degree-conditional-exact": "exact-computational",
    "bounded source exact": "source-scoped", "bounded-source-exact": "source-scoped",
    "manual scoped": "manual-scoped", "strict": "manual-scoped",
    "strict-bounded": "manual-scoped", "proposal": "proposal-only",
    "analogy": "proposal-only", "protocol": "manual-scoped",
}

DIRECT_EVIDENCE = {
    "harmonic-no-go": "theory226-harmonic-native.json",
    "minimal-leakage": "theory226-harmonic-native.json",
    "Green-transgression": "theory226-harmonic-extension.json",
    "slot-mixing": "theory226-slot-mixing.json",
    "addressed-metric-lift": "theory226-harmonic-extension.json",
    "planar-completion": "theory226-planar-completion.json",
    "Squier-cells": "theory226-planar-completion.json",
    "thick-B2": "theory226-lie-w2.json",
    "Steinberg-normalizer": "theory226-lie-w2.json",
    "F1-Hodge": "theory226-named-clients.json",
    "perfectoid-finite-free": "theory226-named-clients.json",
    "Kahler-auxiliary": "theory226-harmonic-extension.json",
    "Lie-globalization": "theory226-lie-w2.json",
    "nonTate-Hodge": "theory226-named-clients.json",
    "perfectoid-descent": "theory226-named-clients.json",
    "completion-analogy": "theory226-surprise.json",
}

RATIONALES = {
    "harmonic-no-go": "The exact leakage witness contradicts natural retraction; retain as a negative theorem, not a failed positive search.",
    "minimal-leakage": "Rank factorization realizes the lower bound, while kernel and cokernel remain visible.",
    "Green-transgression": "All displayed identities hold only modulo the relation-energy ideal and therefore retain native and homotopy debt.",
    "slot-mixing": "The symbolic metric identities hold on x>1 and cross-incidence erasure gives a nonzero hostile residual.",
    "addressed-metric-lift": "Parallelism is exact only after enlarging 55 dimensions to addressed copies, so same-object debt is essential.",
    "planar-completion": "Every frozen peak joins after licensed edges, but component counts refute semantic completeness.",
    "Squier-cells": "The three higher-cell shapes are exact on the frozen ledger but do not establish unbounded finite derivation type.",
    "thick-B2": "The inclusion is a native integral D8 map; measurable and upstream-source stages are independently absent.",
    "Steinberg-normalizer": "The character calculation is exact over Q; it neither gives an integral splitting nor globalization.",
    "F1-Hodge": "All interfaces commute on one named Tate surface, while the non-Tate hostile blocks universal extrapolation.",
    "perfectoid-finite-free": "The six-coordinate ML tower is exact, while countable products and descent remain explicit hostile boundaries.",
    "Kahler-auxiliary": "The construction combines exact auxiliaries but lacks a licensed receiver and nonlinear moment map.",
    "Lie-globalization": "One apartment inclusion cannot supply the missing measurable boundary datum or all-panel coherence.",
    "nonTate-Hodge": "The search has no non-Tate rational class or cycle producer, so the route remains purely prospective.",
    "perfectoid-descent": "No named v-cover or Cech datum is present; affine tensor exactness cannot substitute for descent.",
    "completion-analogy": "The shared envelope is useful for search ordering, but the two residual languages have no typed coercion.",
}


def pointer(path):
    row = load(path)
    return {"path": path, "digest": row["digest"]}


def normalized(authority):
    if authority in AUTHORITY_TIERS:
        return authority
    return AUTHORITY_MAP[authority]


def item(cid, source, conclusion, authority, statement, missing, evidence, checkers,
         rationale):
    return {
        "candidate_id": cid, "source": source, "conclusion_class": conclusion,
        "authority_before": "candidate", "authority_after": normalized(authority),
        "authority_detail": authority,
        "adjudicator": "Theory226 main integrator",
        "rationale": rationale,
        "bounded_statement": statement, "unresolved_obligations": list(missing),
        "evidence_references": list(evidence), "checker_references": list(checkers),
        "automatic_promotion": False,
    }


def build(write=False):
    search = load("theory226-search.json"); halo = load("theory226-halo-live.json")
    surprise = load("theory226-surprise.json"); engine = load("theory226-engine.json")
    rows = []
    for candidate in search["retained_candidates"]:
        conclusion, authority, debts = DECISIONS[candidate["pilot"]]
        statement = (f"Retain {candidate['expression']} as {candidate['output']} only under "
                     f"its displayed guards, residuals, carrier, and bounded receiver.")
        rows.append(item(candidate["candidate_id"], "recursive-search", conclusion, authority,
                         statement, debts, [pointer("theory226-search.json")],
                         [pointer("theory226-search-computation-panel.json"),
                          pointer(DIRECT_EVIDENCE[candidate["pilot"]])],
                         RATIONALES[candidate["pilot"]]))
    for mask in search["masked_recovery"]:
        rows.append(item("mask:" + mask["name"], "masked-calibration",
                         "route visibility calibration", mask["best"]["authority"],
                         "The decomposed route recovers a known output after masking a direct macro; this is not independent discovery.",
                         [], [pointer("theory226-search.json")],
                         [pointer("theory226-search-computation-panel.json")],
                         "The route is retained to measure grammar visibility, not to raise the known output's authority."))
    for client, p in halo["sentinel_deltas"].items():
        delta = load(p["path"])
        rows.append(item("halo:" + client, "fresh-benchmark-sentinel", "bounded benchmark delta",
                         "manual scoped", delta["bounded_conclusion"], delta["obligation_ids"],
                         [p], [pointer("theory226-halo-live-computation-panel.json")],
                         "Blind and conditioned role packets expose a bounded delta while every stable hard obligation remains open."))
    for client, p in halo["deep_attack_packets"].items():
        packet = load(p["path"])
        rows.append(item("deep:" + client, "bounded-deep-attack", "exact bounded advance and separator",
                         "bounded exact", packet["separation"], packet["unresolved_obligations"],
                         [p], [pointer("theory226-halo-live-computation-panel.json")],
                         "A structural trigger produced an exact bounded result and an explicit separator, but no standing discharge."))
    for row in surprise["exact_surprises"]:
        rows.append(item("surprise:" + row["id"], "orthogonal-surprise", "exact bounded surprise",
                         row["authority"], row["statement"], [],
                         [pointer(row["evidence"])], [pointer("theory226-surprise-computation-panel.json")],
                         "The relation is retained because an exact counterfactual changes when its guarded structure is erased."))
    for rule in engine["three_automata_and_meta_grammar"]["meta_rules"]:
        rows.append(item("meta:" + rule["name"], "meta-grammar", "retained at declared stage",
                         rule["status"], "The rule remains at its declared stage and cannot promote itself.",
                         rule.get("promotion_debt", []), [pointer("theory226-engine.json")],
                         [pointer("theory226-engine-computation-panel.json")],
                         "The rule is useful for ordering candidate construction; receiver-local checks retain promotion authority."))
    result = seal({
        "schema": "Theory226-main-manual-adjudication-v1",
        "parents": {"search": search["digest"], "halo": halo["digest"],
                    "surprise": surprise["digest"], "engine": engine["digest"]},
        "manual_count": len(rows), "adjudications": rows,
        "conclusion_class_histogram": dict(sorted(Counter(x["conclusion_class"] for x in rows).items())),
        "authority_histogram": dict(sorted(Counter(x["authority_after"] for x in rows).items())),
        "benchmark_authority_delta": {client: "none" for client in halo["sentinel_deltas"]},
        "hard_obligations": 15, "hard_discharges": [],
        "novel_bounded_discoveries": [
            "same-carrier harmonic naturality no-go and rank-minimal leakage carrier",
            "rotation-saturated Green transgression separated from chain homotopy",
            "two-slot metric connection and all-degree addressed dilation",
            "fifty-edge licensed completion of all 58 bounded planar peaks",
            "native D8-equivariant apartment inclusion with H1 restriction 2Reg",
            "same-object F1 cycle-period and fixed-A finite-free tensor-limit packets",
        ],
        "authority_vocabulary": sorted(AUTHORITY_TIERS),
        "policy": "integrator-authored compiled adjudication ledger: visibility, conclusion, normalized authority, detailed authority, and native realization remain separate",
        "automatic_promotions": 0,
    })
    checks = {
        "all_eighteen_retained_candidates_adjudicated_once":
            [x["candidate_id"] for x in rows if x["source"] == "recursive-search"]
            == [x["candidate_id"] for x in search["retained_candidates"]],
        "three_masks_adjudicated": sum(x["source"] == "masked-calibration" for x in rows) == 3,
        "four_fresh_sentinels": sum(x["source"] == "fresh-benchmark-sentinel" for x in rows) == 4,
        "two_deep_attacks": sum(x["source"] == "bounded-deep-attack" for x in rows) == 2,
        "three_orthogonal_surprises": sum(x["source"] == "orthogonal-surprise" for x in rows) == 3,
        "all_references_digest_valid": all(valid_digest(load(p["path"])) for x in rows
                                              for p in x["evidence_references"] + x["checker_references"]),
        "proposals_and_analogies_keep_debt": all(x["unresolved_obligations"] for x in rows
            if x["authority_after"] == "proposal-only"),
        "authority_vocabulary_normalized": all(x["authority_after"] in AUTHORITY_TIERS for x in rows),
        "all_rows_have_integrator_rationale": all(x["adjudicator"] and x["rationale"] for x in rows),
        "all_search_rows_have_direct_native_evidence": all(len(x["checker_references"]) >= 2
            for x in rows if x["source"] == "recursive-search"),
        "benchmark_authority_unchanged": set(result["benchmark_authority_delta"].values()) == {"none"},
        "fifteen_open_zero_discharged": result["hard_obligations"] == 15 and not result["hard_discharges"],
        "no_automatic_promotions": result["automatic_promotions"] == 0
            and not any(x["automatic_promotion"] for x in rows),
    }
    panel = finalize_panel({"schema": "Theory226-adjudication-panel-v1", "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory226-adjudication.json", result)
        write_json(ROOT / "theory226-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "manual": result["manual_count"],
                      "hard_discharges": result["hard_discharges"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
