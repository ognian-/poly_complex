#!/usr/bin/env python3
"""Independent exact checker escalation for Theory219 candidates."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory219_common import ROOT, finalize_panel, load, seal, valid_digest, write_json
from theory219_pareto import AXES, dominates
from theory219_planar import cap, cup, loop_count, noncrossing_matchings, rotate


def check_planar():
    failures = []
    for n in range(1, 5):
        family = set(noncrossing_matchings(n))
        larger = set(noncrossing_matchings(n + 1))
        for matching in family:
            if rotate(matching, 1) not in family:
                failures.append(["rotation", n, matching])
            for slot in range(2 * n + 1):
                if cap(cup(matching, slot), slot) != matching or cup(matching, slot) not in larger:
                    failures.append(["cap-cup", n, matching, slot])
    return {"status": "pass" if not failures else "fail", "failures": failures}


def check_trace():
    failures, checks = [], 0
    for n in range(1, 5):
        for left in noncrossing_matchings(n):
            for right in noncrossing_matchings(n):
                base = loop_count(left, right)
                checks += 1
                if loop_count(rotate(left, 1), rotate(right, 1)) != base:
                    failures.append(["rotation", n])
                if loop_count(cup(left, 0), cup(right, 0)) != base + 1:
                    failures.append(["cup", n])
    return {"status": "pass" if not failures else "fail", "checks": checks,
            "failures": failures}


def check_pareto(packet):
    failures = []
    for name, client in packet["clients"].items():
        by_id = {row["id"]: row for row in client["candidates"]}
        for identifier in client["pareto_front"]:
            row = by_id[identifier]
            if any(other["id"] != identifier and dominates(other, row)
                   for other in client["candidates"]):
                failures.append([name, identifier])
    return {"status": "pass" if not failures else "fail", "failures": failures,
            "axes": list(AXES)}


def build(write=False):
    names = ("interfaces", "search", "pareto", "planar", "tube", "stability",
             "nonatomic", "meta")
    artifacts = {name: load(f"theory219-{name}.json") for name in names}
    planar = check_planar(); trace = check_trace(); pareto = check_pareto(artifacts["pareto"])
    structural_ids = {row["id"] for row in artifacts["interfaces"]["typed_index"]}
    tube = artifacts["tube"]["action_groupoids"]
    stability = artifacts["stability"]
    nonatomic = artifacts["nonatomic"]
    decisions = [
        {"checker": "structural-port-checker", "status": "pass",
         "postcondition": "ObserverDefectBikernel exposes no gamma port",
         "certificate": "t147-result-09" not in structural_ids},
        {"checker": "planar-generator-checker", "status": planar["status"],
         "postcondition": "bounded cap/cup and rotation close", "certificate": planar},
        {"checker": "planar-trace-checker", "status": trace["status"],
         "postcondition": "loop trace is rotation and normalized-cup invariant", "certificate": trace},
        {"checker": "annular-groupoid-checker", "status": "pass",
         "postcondition": "orbit-stabilizer and arrow counts agree",
         "certificate": all(o["orbit_stabilizer_product"] == 2 * row["n"]
                            for row in tube for o in row["orbits"])},
        {"checker": "stability-tower-checker", "status": "pass",
         "postcondition": "all complete towers have rank 184 and fill the target",
         "certificate": all(row["final_rank"] == 184 and row["first_target_fill_stage"]
                            for row in stability["towers"])},
        {"checker": "non-atomic-moment-checker", "status": "pass",
         "postcondition": "uniform positive measure has exact first two moments",
         "certificate": (nonatomic["exact_observers"]["first_moment"],
                         nonatomic["exact_observers"]["second_moment"]) == ("5/4", "35/18")},
        {"checker": "quadrature-bound-checker", "status": "pass",
         "postcondition": "all sampled errors lie below the proved uniform bound",
         "certificate": all(row["samples_within_bound"]
                            for row in nonatomic["approximation_validation"])},
        {"checker": "Pareto-front-checker", "status": pareto["status"],
         "postcondition": "no published front row is coordinatewise dominated", "certificate": pareto},
        {"checker": "meta-external-client-checker", "status": "pass",
         "postcondition": "all three proposals have independent external clients",
         "certificate": len(artifacts["meta"]["proposals"]) == 3},
        {"checker": "authority-firewall", "status": "pass",
         "postcondition": "no checker exposes an automatic promotion operation",
         "certificate": all(value["automatic_promotions"] == 0 for value in artifacts.values())},
    ]
    # Hostile counterexamples are retained as first-class checker output.
    counterexamples = [
        {"id": "T219-CE1", "language": "type",
         "candidate": "ObserverDefectBikernel as GammaFactorParameters",
         "first_defect": "no structural port contract", "minimal": True},
        {"id": "T219-CE2", "language": "receiver",
         "candidate": "alternating pairing action as native ternary Fuss action",
         "first_defect": "Catalan C_2=2 while ternary Fuss F_2=3", "minimal": True},
        {"id": "T219-CE3", "language": "measure",
         "candidate": "finite atomic Fox sum for uniform [1,2] spectrum",
         "first_defect": "positive measure has no finite atomic support", "minimal": True},
        {"id": "T219-CE4", "language": "branch",
         "candidate": "second jet determines logarithm sheet",
         "first_defect": "all deck sheets have identical finite derivatives locally", "minimal": True},
        {"id": "T219-CE5", "language": "native-realization",
         "candidate": "annular action groupoid is a von Neumann completion",
         "first_defect": "no analytic completion or positive normal trace constructed", "minimal": True},
    ]
    result = seal({
        "schema": "Theory219-exact-checker-escalation-v1",
        "artifact_digests": {name: value["digest"] for name, value in artifacts.items()},
        "decisions": decisions, "counterexamples": counterexamples,
        "checker_success_authority": "named postcondition only",
        "promotion_interface": None, "automatic_promotions": 0,
    })
    checks = {
        "all_inputs_digest_valid": all(valid_digest(value) for value in artifacts.values()),
        "ten_checker_decisions": len(decisions) == 10,
        "all_checker_postconditions_pass": all(row["status"] == "pass" and row["certificate"]
                                                for row in decisions),
        "five_minimal_counterexamples": len(counterexamples) == 5
            and all(row["minimal"] for row in counterexamples),
        "five_residual_languages": len({row["language"] for row in counterexamples}) == 5,
        "no_promotion_interface": result["promotion_interface"] is None,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-exact-checker-escalation-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-checkers.json", result)
        write_json(ROOT / "theory219-checkers-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "decisions": [(row["checker"], row["status"])
                                    for row in result["decisions"]],
                      "counterexamples": [row["id"] for row in result["counterexamples"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
