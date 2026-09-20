#!/usr/bin/env python3
"""Exhaustive Theory219 portfolio audit plus stratified Theory220 adjudication."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory220_common import ROOT, canonical, finalize_panel, load, seal, write_json


OUTCOMES = ("validated-bridge", "conditional-bridge", "observer-analogy-only",
            "certified-separator", "scope-correction")


def decision(row, mode):
    rule = row.get("rule", row.get("rules", ["unknown"])[-1])
    actual = set(row.get("actual_sorts", ()))
    if mode in {"old-strict", "new-strict"}:
        if rule in {"CompleteAlternatingPairingAction", "ConstructResidualCompleteFussFold",
                    "CompleteFiniteAnnularVonNeumann", "TraceSpectrumDeterminant",
                    "BarcodeRegistryObstruction"}:
            return ("validated-bridge", "exact-client-checker",
                    "The candidate has an exact scoped realization in a named Theory219/220 client.", ())
        if rule == "CompletePlanarTangleAction":
            return ("scope-correction", "receiver-scope-checker",
                    "Only the alternating-pairing receiver is complete; a general planar receiver is not.", ())
        if rule in {"RouteOccurrenceBranches", "ChooseEMLBranch"}:
            return ("conditional-bridge", "branch-descent-checker",
                    "The typed local construction is meaningful but occurrencewise descent is still required.",
                    ("DAG-kernel-pair descent", "sheet compatibility"))
        if rule in {"AssembleFoxParameters", "MellinGammaContourSynthesis"}:
            return ("conditional-bridge", "Fox-parameter-checker",
                    "The construction needs a shared parameter base, chamber, and convergence sector.",
                    ("parameter-family map", "pole-separation chamber", "convergence sector"))
        return ("conditional-bridge", "native-authority-firewall",
                "Strict composability exposes a construction, not its native realization.",
                tuple(row.get("missing_inputs", ())) or ("receiver-specific realization theorem",))
    if mode in {"old-relaxed", "new-one-axis"}:
        if "FoxParameterPacket" in actual:
            return ("conditional-bridge", "explicit-projection-checker",
                    "A guarded projection may recover the expected gamma packet.",
                    ("explicit gamma-factor projection", "multiplicity preservation"))
        if "ExactJetSignature" in actual:
            return ("observer-analogy-only", "jet-branch-hostile",
                    "Derivative data can agree without selecting a logarithm sheet.", ())
        if actual == {"BranchChoice"}:
            return ("certified-separator", "sort-arity-checker",
                    "Two branch choices do not supply an EML term or occurrence registry.", ())
        return ("observer-analogy-only", "one-axis-hostile-checker",
                "One representation-family substitution exposes adjacency but not a typed adapter.", ())
    if mode == "new-two-axis":
        return ("certified-separator", "two-axis-hostile-checker",
                "The candidate changes both representation sort and receiver without an adapter.", ())
    rules = row.get("rules", ())
    if any(a == b for a, b in zip(rules, rules[1:])):
        return ("scope-correction", "recursive-cycle-checker",
                "Repeated production is a derivation loop, not added mathematical evidence.", ())
    if any(name in rules for name in ("BuildSymmetricEnvelope", "AssembleL2Torsion",
                                      "GlobalizeKahlerComparison", "GlobalizeBuildingFiller")):
        return ("conditional-bridge", "deep-native-debt-checker",
                "The multi-hop shape is informative but its native terminal theorem is missing.",
                ("terminal native realization theorem",))
    return ("observer-analogy-only", "deep-route-composition-checker",
            "The route is a compatible construction sketch without a checked composite semantics.", ())


def finding(index, row, mode, aliases=()):
    outcome, checker, consequence, missing = decision(row, mode)
    identifier = row.get("id", f"{mode}-route-{index}")
    return {
        "id": f"T220-A{index:03d}", "source_mode": mode,
        "candidate": identifier, "source_aliases": list(aliases),
        "rule_or_route": row.get("rule", row.get("rules")),
        "outcome": outcome, "checker": checker, "consequence": consequence,
        "missing": list(missing),
        "authority": "manual mathematical decision table; named exact checker required for promotion",
    }


def canonical_candidate(row):
    return canonical({key: value for key, value in row.items()
                      if key not in {"id", "score", "status"}})


def deduplicate(rows):
    groups = {}
    for row in rows:
        key = canonical_candidate(row)
        groups.setdefault(key, []).append(row)
    return [(values[0], [row["id"] for row in values])
            for _key, values in sorted(groups.items(), key=lambda item: item[1][0]["id"])]


def diverse_deep(routes, depths=(4, 5), per_depth=12):
    selected = []
    for depth in depths:
        seen = set()
        for row in [x for x in routes if x["depth"] == depth]:
            signature = (tuple(row["rules"]), row["output_sort"], row.get("origin"))
            if signature in seen: continue
            seen.add(signature); selected.append(row)
            if sum(x["depth"] == depth for x in selected) == per_depth: break
    return selected


def build(write=False):
    old = load("theory219-search.json"); new = load("theory220-search.json")
    old_rows = [(row, "old-strict") for row in old["strict_portfolio"]] + \
               [(row, "old-relaxed") for row in old["relaxed_portfolio"]]
    old_groups = deduplicate([row for row, _ in old_rows])
    mode_by_id = {row["id"]: mode for row, mode in old_rows}
    findings = []; index = 1
    for row, aliases in old_groups:
        findings.append(finding(index, row, mode_by_id[row["id"]], aliases)); index += 1
    deep_old = diverse_deep(old["recursive_routes"])
    for row in deep_old:
        findings.append(finding(index, row, "old-recursive")); index += 1
    new_sample = (new["strict_portfolio"][:8] + new["one_axis_portfolio"][:8]
                  + new["two_axis_portfolio"][:8]
                  + [row for row in new["recursive_routes"] if row["depth"] == new["recursive_depth"]][:8])
    modes = (["new-strict"]*8 + ["new-one-axis"]*8 + ["new-two-axis"]*8
             + ["new-recursive"]*(len(new_sample)-24))
    for row, mode in zip(new_sample, modes):
        findings.append(finding(index, row, mode)); index += 1
    counts = Counter(row["outcome"] for row in findings)
    covered = {alias for row in findings if row["source_mode"].startswith("old-")
               for alias in row["source_aliases"]}
    old_ids = {row["id"] for row, _mode in old_rows}
    result = seal({
        "schema": "Theory220-exhaustive-portfolio-and-deep-route-adjudication-v1",
        "parents": {"Theory219-search": old["digest"], "Theory220-search": new["digest"]},
        "Theory219_source_counts": {"strict": len(old["strict_portfolio"]),
                                    "relaxed": len(old["relaxed_portfolio"]),
                                    "union": len(old_ids)},
        "Theory219_deduplicated_representatives": len(old_groups),
        "Theory219_all_source_ids_covered": covered == old_ids,
        "deep_Theory219_routes_reviewed": len(deep_old),
        "new_Theory220_candidates_reviewed": len(new_sample),
        "findings": findings, "outcome_counts": dict(sorted(counts.items())),
        "selection_guard": (
            "All Theory219 curated direct candidates are covered after exact-content deduplication; "
            "deep routes are stratified at depths four and five; Theory220 adds balanced mode samples."),
        "manual_source_of_truth": True, "automatic_promotions": 0,
    })
    checks = {
        "all_81_old_candidates_present": len(old_ids) == 81,
        "all_old_candidate_ids_covered": covered == old_ids,
        "deduplication_does_not_invent_rows": len(old_groups) <= 81,
        "twenty_four_deep_routes": len(deep_old) == 24,
        "thirty_two_new_candidates": len(new_sample) == 32,
        "all_five_outcomes_present": set(counts) == set(OUTCOMES),
        "every_finding_has_checker": all(row["checker"] for row in findings),
        "conditionals_name_missing_input": all(row["missing"] for row in findings
                                               if row["outcome"] == "conditional-bridge"),
        "manual_firewall": result["manual_source_of_truth"] and result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory220-exhaustive-adjudication-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory220-adjudication.json", result)
        write_json(ROOT / "theory220-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "old": result["Theory219_source_counts"],
                      "representatives": result["Theory219_deduplicated_representatives"],
                      "deep": result["deep_Theory219_routes_reviewed"],
                      "new": result["new_Theory220_candidates_reviewed"],
                      "outcomes": result["outcome_counts"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k:v for k,v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__": main()
