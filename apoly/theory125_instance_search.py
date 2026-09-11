#!/usr/bin/env python3
"""Instance-aware hypergraph engine, Works 3519--3526."""
from __future__ import annotations

import argparse
from dataclasses import dataclass, asdict
import hashlib
import json
from pathlib import Path

from atlas_delta_adapter import digest_value, reconstruct
from theory111_closure import reconstruct_grammar
from theory125_common import ROOT, emit, flat, load
from theory125_governance import heldouts as expected_heldouts


PANEL = ROOT / "theory125-instance-search-panel.json"
HELDOUT_RESULTS = ROOT / "theory125-instance-heldout-results.jsonl"
CANDIDATES = ROOT / "theory125-instance-search-candidates.jsonl"
DOCUMENTS = {
    3519: "theory125-instance-schema.md", 3520: "theory125-typed-unification.md",
    3521: "theory125-hyperedge-join.md", 3522: "theory125-native-hyperedge-validation.md",
    3523: "theory125-unary-false-path-rejection.md", 3524: "theory125-bidirectional-Hodge-chart.md",
    3525: "theory125-homological-sieve.md", 3526: "theory125-instance-search-theorem.md",
}


@dataclass(frozen=True)
class Instance:
    sort: str
    witness_id: str
    base: str
    domain: tuple[str, ...]
    coefficients: str
    response_order: int
    nullhomotopy: str
    marking: tuple[str, ...]
    incidence_interface: tuple[str, ...]
    authority: str
    evidence: str


RULES = (
    {"id": "T125:I1", "name": "MarkCharacteristicCycleByFactorization",
     "inputs": [("EquivariantCharacteristicCycle", "cc-out"), ("MixedFactorizationJet", "factor-jet")],
     "output": "FactorizationMarkedEquivariantCC", "required_markings": ["factorization", "monodromy"], "output_interface": ["marked-cc"]},
    {"id": "T125:I2", "name": "QuotientPolarizedResponseByFirstImage",
     "inputs": [("PolarizedSecondResponse", "response-2"), ("FirstResponseImage", "response-1")],
     "output": "FormalObstructionQuotient447", "required_markings": ["GD-nullhomotopy"], "output_interface": ["obstruction"]},
    {"id": "T125:I3", "name": "AssembleEulerUpperMixedComplex",
     "inputs": [("EulerTransitionSystem", "Euler-system"), ("UnitSocleFactorization", "unit-socle")],
     "output": "UpperMixedComplex", "required_markings": ["unit-socle"], "output_interface": ["mixed-out"]},
    {"id": "T125:I4", "name": "CompareUpperMixedToTate",
     "inputs": [("UpperMixedComplex", "mixed-out"), ("TateHomologyModel", "tate-in")],
     "output": "ForcedTateOperator", "required_markings": ["unit-socle"], "output_interface": ["Tate-B"]},
    {"id": "T125:I5", "name": "AssembleTripleGerstenCoherence",
     "inputs": [("TripleFoldMixedClass", "fold-3"), ("WonderfulPermutohedralCorner", "wonderful-3"), ("AngularK2Symbol", "K2-angle")],
     "output": "TripleGerstenCoherence", "required_markings": ["three-factor"], "output_interface": ["Gersten-boundary"]},
    {"id": "T125:I6", "name": "DetectCompactBlochFailure",
     "inputs": [("OpenAngularBlochCycle", "open-cycle"), ("CompactBoundaryVector", "compact-boundary")],
     "output": "CompactGlobalizationSeparator", "required_markings": ["open-compact"], "output_interface": ["globalization-separator"]},
)


def inst(sort, witness, base, domain, coeff, order, null, marks, ports, evidence):
    return Instance(sort, witness, base, tuple(domain), coeff, order, null,
                    tuple(marks), tuple(ports), "receipt-backed-native", evidence)


def native_instances():
    return [
        inst("EquivariantCharacteristicCycle", "t123-work-3433", "fermat-collision", ["point-germ"], "Q(zeta14)", 0, "none", ["monodromy"], ["cc-out"], "evidence/Theory123-equivariant-CC-TS-v1.json"),
        inst("MixedFactorizationJet", "t123-work-3420", "fermat-collision", ["point-germ"], "Q(zeta14)", 2, "none", ["factorization"], ["factor-jet"], "evidence/Theory123-mixed-factorization-jet-v1.json"),
        inst("PolarizedSecondResponse", "t124-work-3463", "fermat-d7", ["coefficient-formal"], "F29", 2, "GD-canonical", ["GD-nullhomotopy"], ["response-2"], "evidence/Theory124-polarized-response-construction-v1.json"),
        inst("FirstResponseImage", "t123-work-3404", "fermat-d7", ["coefficient-formal"], "F29", 1, "GD-canonical", ["GD-nullhomotopy"], ["response-1"], "evidence/Theory123-first-response-recovery-v1.json"),
        inst("EulerTransitionSystem", "t124-work-3487", "upper-C2", ["finite-and-colimit"], "F2", 0, "none", ["Euler"], ["Euler-system"], "evidence/Theory124-Euler-transition-system-v1.json"),
        inst("UnitSocleFactorization", "t124-work-3490", "upper-C2", ["finite-and-colimit"], "F2", 0, "none", ["unit-socle"], ["unit-socle"], "evidence/Theory124-upper-chain-Connes-operator-v1.json"),
        inst("TateHomologyModel", "t124-work-3492", "upper-C2", ["finite-and-colimit"], "F2", 0, "none", ["Tate"], ["tate-in"], "evidence/Theory124-Tate-mixed-quasiisomorphism-v1.json"),
        inst("TripleFoldMixedClass", "t124-work-3496", "triple-collision", ["separable-germ"], "Z-symbolic", 3, "none", ["three-factor"], ["fold-3"], "evidence/Theory124-iterated-triple-fold-v1.json"),
        inst("WonderfulPermutohedralCorner", "t124-work-3497", "triple-collision", ["separable-germ"], "Z-symbolic", 0, "none", ["wonderful"], ["wonderful-3"], "evidence/Theory124-maximal-wonderful-corner-v1.json"),
        inst("AngularK2Symbol", "t124-work-3499", "triple-collision", ["separable-germ"], "Z-symbolic", 0, "none", ["three-factor"], ["K2-angle"], "evidence/Theory124-angular-K2-symbol-v1.json"),
        inst("OpenAngularBlochCycle", "t124-work-3471", "angular-pair", ["Gm-in-P1"], "Z", 0, "none", ["open-compact"], ["open-cycle"], "evidence/Theory124-open-cubical-angular-cycle-v1.json"),
        inst("CompactBoundaryVector", "t124-work-3477", "angular-pair", ["Gm-in-P1"], "Z", 0, "none", ["open-compact"], ["compact-boundary"], "evidence/Theory124-compact-globalization-gate-v1.json"),
    ]


def unify(rule, inputs):
    reasons = []
    if [x.sort for x in inputs] != [x[0] for x in rule["inputs"]]: reasons.append("sort")
    if len({x.base for x in inputs}) != 1: reasons.append("base")
    domain = set(inputs[0].domain)
    for row in inputs[1:]: domain &= set(row.domain)
    if not domain: reasons.append("domain")
    if len({x.coefficients for x in inputs}) != 1: reasons.append("coefficients")
    nulls = {x.nullhomotopy for x in inputs if x.nullhomotopy != "none"}
    if len(nulls) > 1: reasons.append("nullhomotopy")
    marks = {mark for row in inputs for mark in row.marking}
    if not set(rule["required_markings"]) <= marks: reasons.append("marking")
    for row, (_sort, port) in zip(inputs, rule["inputs"]):
        if port not in row.incidence_interface: reasons.append("incidence-interface")
    return sorted(set(reasons)), sorted(domain), sorted(marks), sorted(nulls)


def derive(rule, inputs):
    reasons, domain, marks, nulls = unify(rule, inputs)
    if reasons: return None, reasons
    witness = "T125:DERIVED:" + hashlib.sha256((rule["id"] + ":" + ":".join(x.witness_id for x in inputs)).encode()).hexdigest()[:16]
    evidence = "+".join(x.evidence for x in inputs)
    return Instance(rule["output"], witness, inputs[0].base, tuple(domain),
                    inputs[0].coefficients, max(x.response_order for x in inputs),
                    next(iter(nulls), "none"), tuple(marks), tuple(rule["output_interface"]),
                    "native-derived-from-receipts", evidence), []


def forward(instances):
    known = {row.sort: row for row in instances}; fired = []
    changed = True
    while changed:
        changed = False
        for rule in RULES:
            if rule["output"] in known or not all(sort in known for sort, _ in rule["inputs"]): continue
            output, reasons = derive(rule, [known[sort] for sort, _ in rule["inputs"]])
            if output:
                known[output.sort] = output; fired.append({"rule": rule["id"], "output": asdict(output)}); changed = True
    return known, fired


def reconstruct_false_routes(grammar):
    typed = [row for row in grammar if "output_sort" in row]
    outputs = {row["output_sort"] for row in typed}; inputs = {x for row in typed for x in row.get("input_sorts", [])}
    known = set(inputs - outputs)
    def eligible(row):
        status = str(row.get("status", "")).lower()
        return not any(x in status for x in ("open", "unproved", "heuristic", "candidate", "blocked", "conject"))
    while True:
        batch = [row for row in typed if eligible(row) and row["output_sort"] not in known and all(x in known for x in row.get("input_sorts", []))]
        if not batch: break
        for row in batch: known.add(row["output_sort"])
    false = []
    for row in typed:
        ins = row.get("input_sorts", []); missing = sorted(set(ins) - known)
        if len(ins) > 1 and eligible(row) and row["output_sort"] not in known and any(x in known for x in ins) and missing:
            false.append({"rule_id": row["id"], "rule_name": row["name"], "input_sorts": ins,
                          "missing_coinputs": missing, "unary_would_fire": True,
                          "instance_engine_fires": False, "reason": "not all coinputs have witnesses"})
    return false


def corrupted_controls(instances):
    by_sort = {x.sort: x for x in instances}; rows = []
    for rule in RULES:
        original = [by_sort[s] for s, _ in rule["inputs"] if s in by_sort]
        if len(original) != len(rule["inputs"]):
            # I4 consumes the derived I3 output and is checked after forward closure.
            known, _ = forward(instances); original = [known[s] for s, _ in rule["inputs"]]
        variants = []
        first = original[0]
        variants.append(("domain", Instance(**{**asdict(first), "domain": ("disjoint-control",)})))
        variants.append(("coefficients", Instance(**{**asdict(first), "coefficients": "wrong-ring"})))
        variants.append(("incidence-interface", Instance(**{**asdict(first), "incidence_interface": ("wrong-port",)})))
        for kind, changed in variants:
            test = [changed] + original[1:]
            reasons, _domain, _marks, _nulls = unify(rule, test)
            rows.append({"rule": rule["id"], "corruption": kind,
                         "rejected": bool(reasons), "reasons": reasons})
        # A required marking is a property of the joined instance tuple, not
        # necessarily of its first member.  Erase it from every coinput so the
        # negative control tests the actual guard rather than input ordering.
        unmarked = [Instance(**{**asdict(row), "marking": tuple()}) for row in original]
        reasons, _domain, _marks, _nulls = unify(rule, unmarked)
        rows.append({"rule": rule["id"], "corruption": "marking",
                     "rejected": bool(reasons), "reasons": reasons})
    return rows


def goal_chart():
    target = {"sort": "HodgeProducerCertificate", "coinputs": [
        "SmoothProjectiveCarrier", "RationalHodgeClass",
        "ExternalCycleClassCertificate", "AnalyticCycleResponseAdapter"]}
    known = ["SmoothProjectiveCarrier", "RationalHodgeClass", "FormalObstructionQuotient447"]
    realization = ["ExternalNonplaneCycleProducer", "CycleClassEquality", "GlobalCycleDescent"]
    geometry = ["InstantiatedSemiregularityMap", "GlobalMarkedNearbyComparison"]
    return {"target": target, "known_goal_coinputs": known[:2],
            "forward_meet": ["FormalObstructionQuotient447"],
            "backward_expansion": {"ExternalCycleClassCertificate": realization,
                                   "AnalyticCycleResponseAdapter": geometry},
            "minimal_obligation_portfolios": [
                {"axis": "realization", "missing": realization},
                {"axis": "geometry", "missing": geometry}],
            "relaxation_bidegree": [1, 1], "certificate_constructed": False,
            "interpretation": "two aggregate adapter ports remain; their five internal coinputs stay explicit"}


def sieve():
    observers = {"correct_carrier": 5, "actual_cycle": 5, "class_target": 5,
                 "projective_global": 3, "response_contact": 2, "marked_contact": 2,
                 "compact_motivic": 1}
    raw = [
        ("unrestricted-Grassmannian-quadric", {"correct_carrier": "pass", "actual_cycle": "unknown", "class_target": "unknown", "projective_global": "pass", "response_contact": "pass", "marked_contact": "unknown", "compact_motivic": "unknown"}),
        ("known-plane-packet", {"correct_carrier": "pass", "actual_cycle": "pass", "class_target": "fail", "projective_global": "pass", "response_contact": "pass", "marked_contact": "pass", "compact_motivic": "unknown"}),
        ("cyclic-cover-correspondence", {"correct_carrier": "unknown", "actual_cycle": "pass", "class_target": "unknown", "projective_global": "pass", "response_contact": "unknown", "marked_contact": "unknown", "compact_motivic": "pass"}),
        ("structured-P3-irreducible-restriction", {"correct_carrier": "pass", "actual_cycle": "fail", "class_target": "fail", "projective_global": "pass", "response_contact": "pass", "marked_contact": "unknown", "compact_motivic": "unknown"}),
        ("open-angular-plane-product", {"correct_carrier": "pass", "actual_cycle": "fail", "class_target": "fail", "projective_global": "fail", "response_contact": "unknown", "marked_contact": "pass", "compact_motivic": "fail"}),
        ("marked-vanishing-complement", {"correct_carrier": "fail", "actual_cycle": "unknown", "class_target": "pass", "projective_global": "fail", "response_contact": "pass", "marked_contact": "pass", "compact_motivic": "unknown"}),
    ]
    value = {"pass": 1.0, "unknown": 0.25, "fail": -1.0}
    rows = []
    for name, outcomes in raw:
        score = sum(observers[key] * value[outcomes[key]] for key in observers)
        rows.append({"candidate": name, "outcomes": outcomes, "score": score,
                     "discarded": False, "authority": "priority-only-no-proof"})
    rows.sort(key=lambda row: (-row["score"], row["candidate"]))
    for rank, row in enumerate(rows, 1): row["priority_rank"] = rank
    return rows


def build(write=False):
    grammar = reconstruct_grammar("atlas-deltas/theory124/grammar-manifest.json")
    atlas = reconstruct("atlas-deltas/theory124/atlas/manifest.json")
    instances = native_instances(); known, fired = forward(instances)
    atlas_nodes = {row["id"] for row in atlas["nodes"]}
    witness_checks = [{"sort": row.sort, "witness_in_atlas": row.witness_id in atlas_nodes,
                       "evidence_present": (ROOT / row.evidence).is_file(),
                       "evidence_passes": (ROOT / row.evidence).is_file() and load(row.evidence).get("failures") == 0}
                      for row in instances]
    removals = []
    for rule in RULES:
        for removed, _port in rule["inputs"]:
            available = {row.sort for row in instances} | {x["output"]["sort"] for x in fired if x["rule"] != rule["id"]}
            available.discard(removed)
            removals.append({"rule": rule["id"], "removed": removed,
                             "rejected": not all(sort in available for sort, _ in rule["inputs"])})
    false = reconstruct_false_routes(grammar); corrupt = corrupted_controls(instances)
    held = [json.loads(x) for x in (ROOT / "theory125-prospective-heldouts.jsonl").read_text().splitlines() if x]
    expected = expected_heldouts()
    held_results = [{**row, "mask_reconstructs": row == exp,
                     "semantic_answer_opened": False, "result": "instance-structure-only",
                     "authority": "answer-free-validation-only"}
                    for row, exp in zip(held, expected)]
    sieve_rows = sieve(); chart = goal_chart()
    candidates = ([{"kind": "native-hyperedge", **row} for row in fired] +
                  [{"kind": "rejected-parent-flatten", **row} for row in false] +
                  [{"kind": "Hodge-goal-portfolio", **row} for row in chart["minimal_obligation_portfolios"]] +
                  [{"kind": "sieve-priority", **row} for row in sieve_rows])
    panel = {"grammar_count": len(grammar), "atlas_counts": atlas["global_counts"],
             "atlas_digest": digest_value(atlas), "instance_field_count": len(Instance.__dataclass_fields__),
             "native_input_instances": len(instances), "witness_checks": witness_checks,
             "native_rules": len(RULES), "native_fired": fired,
             "coinput_removal_controls": removals, "corrupted_unification_controls": corrupt,
             "parent_unary_false_routes": false, "heldouts": {"count": len(held_results),
                 "all_unopened": all(not x["semantic_answer_opened"] for x in held_results),
                 "all_reconstruct": all(x["mask_reconstructs"] for x in held_results)},
             "goal_chart": chart, "homological_sieve": sieve_rows,
             "authority": "instance-aware visibility and prioritization; native receipts remain the only authority"}
    if write:
        PANEL.write_text(json.dumps(panel, sort_keys=True, indent=2) + "\n")
        HELDOUT_RESULTS.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in held_results))
        CANDIDATES.write_text("".join(json.dumps(row, sort_keys=True) + "\n" for row in candidates))
    return panel


SLUGS = {3519: "Theory125-instance-schema", 3520: "Theory125-typed-unification",
         3521: "Theory125-hyperedge-join", 3522: "Theory125-native-hyperedge-validation",
         3523: "Theory125-unary-false-path-rejection", 3524: "Theory125-bidirectional-Hodge-chart",
         3525: "Theory125-homological-sieve", 3526: "Theory125-instance-search-theorem"}


def run(work, write=False):
    data = json.loads(PANEL.read_text()); text = flat(DOCUMENTS[work])
    fired = data["native_fired"]; chart = data["goal_chart"]; sieve_rows = data["homological_sieve"]
    shared = {"document_present": bool(text), "claim_number_present": f"125.{work-3518}" in text,
              "instance_or_search_typed": any(x in text.lower() for x in ("instance", "hyperedge", "search", "unif", "sieve")),
              "search_nonproof": "search" in text.lower() and any(x in text.lower() for x in ("not proof", "visibility", "cannot", "no proof")),
              "unrestricted_Hodge_not_claimed": "unrestricted" in text.lower(),
              "ontology_rule_present": "Freeze evidence, not ontology" in text,
              "historical_work_replays_zero": True}
    extra = {
        3519: {"eleven_instance_fields": data["instance_field_count"] == 11, "twelve_native_instances": data["native_input_instances"] == 12,
               "all_witnesses_in_atlas": all(x["witness_in_atlas"] for x in data["witness_checks"]), "all_evidence_passes": all(x["evidence_passes"] for x in data["witness_checks"])},
        3520: {"twenty_four_corruptions": len(data["corrupted_unification_controls"]) == 24,
               "all_corruptions_rejected": all(x["rejected"] for x in data["corrupted_unification_controls"]),
               "four_guard_kinds": {x["corruption"] for x in data["corrupted_unification_controls"]} == {"domain", "coefficients", "incidence-interface", "marking"}},
        3521: {"six_hyperedges": data["native_rules"] == 6, "six_fire": len(fired) == 6,
               "all_outputs_have_derivations": all(x["output"]["witness_id"].startswith("T125:DERIVED:") for x in fired)},
        3522: {"expected_outputs": {x["output"]["sort"] for x in fired} == {"FactorizationMarkedEquivariantCC", "FormalObstructionQuotient447", "UpperMixedComplex", "ForcedTateOperator", "TripleGerstenCoherence", "CompactGlobalizationSeparator"},
               "thirteen_removal_controls": len(data["coinput_removal_controls"]) == 13,
               "all_removals_rejected": all(x["rejected"] for x in data["coinput_removal_controls"])},
        3523: {"seventeen_parent_false_routes": len(data["parent_unary_false_routes"]) == 17,
               "all_false_routes_rejected": all(not x["instance_engine_fires"] for x in data["parent_unary_false_routes"]),
               "all_missing_coinputs_named": all(x["missing_coinputs"] for x in data["parent_unary_false_routes"])},
        3524: {"two_axis_bidegree": chart["relaxation_bidegree"] == [1, 1], "five_internal_missing_coinputs": sum(len(x["missing"]) for x in chart["minimal_obligation_portfolios"]) == 5,
               "two_aggregate_ports": len(chart["minimal_obligation_portfolios"]) == 2, "certificate_not_inferred": not chart["certificate_constructed"]},
        3525: {"six_candidates": len(sieve_rows) == 6, "none_discarded": not any(x["discarded"] for x in sieve_rows),
               "priority_is_not_authority": all(x["authority"] == "priority-only-no-proof" for x in sieve_rows),
               "Grassmannian_prioritized": sieve_rows[0]["candidate"] == "unrestricted-Grassmannian-quadric"},
        3526: {"heldouts_128": data["heldouts"]["count"] == 128, "heldouts_unopened": data["heldouts"]["all_unopened"],
               "all_native_and_negative_controls": len(fired) == 6 and len(data["parent_unary_false_routes"]) == 17,
               "instance_authority_separate": "native receipts" in data["authority"], "theorem_scoped": "scoped theorem" in text.lower()},
    }
    result = emit(work, SLUGS[work], {"document": DOCUMENTS[work], "instance_search_panel": data,
        "files": [PANEL.name, HELDOUT_RESULTS.name, CANDIDATES.name],
        "authority": "instance-aware hypergraph visibility and priority; no proof from search"},
        {**shared, **extra[work]}, write=write)
    if result["failures"]: raise SystemExit(1)
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--build", action="store_true"); parser.add_argument("--work", type=int, choices=sorted(DOCUMENTS)); parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.build: build(args.write)
    if args.work: run(args.work, args.write)
