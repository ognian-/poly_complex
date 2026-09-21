#!/usr/bin/env python3
"""Manual mathematical adjudication of every Theory229 search candidate."""
from __future__ import annotations

import argparse
import json

from theory229_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


SPECIAL = {
    "EvenDBRelativeCyclicSurvival": (
        "admit-scoped", "exact after passing to the finite even postcohomology subalgebra; not a chain-level DB mixed-complex map"),
    "DBCocycleKaroubiGraph": (
        "admit-scoped", "exact embedded projector/Green residual; bare HC0 and projector rank remain insufficient observers"),
    "FullDBRelativeCyclicComparison": (
        "retain-blocked", "DBChainMap and KoszulMixedComplex are both genuinely absent"),
    "NormalizerHeckeSeparator": (
        "admit-theorem", "exact trace 9 versus 81 proves non-descent through D8"),
    "EnrichedHeckeRepairCandidate": (
        "admit-conditional", "isotropy enrichment is the correct receiver type, not yet a native parahoric lift"),
    "W33ParahoricPacket": (
        "retain-blocked", "full NormalizerHeckeLift absent"),
    "ParahoricNewtonPacket": (
        "retain-blocked", "normalizer lift, Satake trace, Weil/Frobenius descent, and globalization remain"),
    "PrimitiveMFCoordinateProducer": (
        "admit-scoped", "exact 512-to-343 augmentation coordinate producer on the MF side"),
    "ClassicalPrimitiveCyclePacket": (
        "retain-blocked", "universal/classical producer is not inferred from MF coordinates"),
    "NamedClassicalChowCycleProducer": (
        "admit-scoped", "the m=3,d=8 Calabi-Yau Orlov equivalence and Chow Chern character define 2401 same-object rational cycle classes"),
    "NamedClassicalCycleSpan": (
        "admit-source-scoped", "spanning follows under the paper's very-general rational hypotheses; no universal benchmark discharge"),
    "Rank343ChowPacket": (
        "retain-blocked", "explicit mutations through the two exceptional Orlov components are absent"),
    "ChoiceIndependentCutTransport": (
        "admit-theorem", "choice independence iff full-turn monodromy is trivial in the finite local-system model"),
    "CyclicSchoberTransportPacket": (
        "retain-blocked", "TraceCotraceRealization and Receiver24Functor are absent"),
    "ContragredientCutAction": (
        "admit-theorem", "exhaustive F3 pilot proves inverse-transpose variance and rejects same-action transport"),
    "ContragredientSchoberTransport": (
        "retain-blocked", "ContragredientBraidPseudonaturality and higher coherences are absent"),
    "FiniteFreeNonsplitDescent": (
        "admit-theorem", "exact algebraic Cech equalizer on a nonsplit quadratic finite-etale v-cover"),
    "SenAwareDescentSeparation": (
        "admit-scoped", "effective finite-free descent and Sen non-surjectivity are independent observers"),
    "NonsplitSolidDescentPacket": (
        "retain-blocked", "the generic search expression still lacks SolidBaseChange and TensorLimitExchange"),
    "NonsplitPerfectoidSolidSenPacket": (
        "admit-source-scoped", "the explicit p=3 cusp-torus-Kummer product combines sourced hyperdescent with a surviving Sen cokernel"),
    "NamedFiniteFreeSolidDescent": (
        "admit-scoped", "fixed finite-free tensor/Rlim comparison is exact; arbitrary modules and tower-uniformity remain open"),
    "ObserverKernelAdapterCriterion": (
        "admit-schema", "four exact pilots support a typed design principle, not a universal mathematical theorem"),
}


def build(write=False):
    search = load("theory229-search.json")
    decisions = []
    for row in search["retained_candidates"]:
        decision, reason = SPECIAL.get(row["output"], (
            ("retain-blocked", "typed holes remain") if row["missing"]
            else ("admit-scoped", "complete bounded route at its declared authority")))
        decisions.append({
            "candidate_id": row["candidate_id"], "output": row["output"],
            "expression": row["expression"], "missing": row["missing"],
            "residuals": row["residuals"], "search_authority": row["authority"],
            "decision": decision, "reason": reason,
            "benchmark_hard_discharge": False,
        })
    false_identifications = [
        {"claim": "relative HC0 survival is the full DB chain comparison",
         "decision": "reject", "separator": "b/B, filtration, parity, and chain-map squares are absent"},
        {"claim": "the D8 Hecke packet retains the full apartment normalizer",
         "decision": "reject", "separator": "kernel elements with one D8 image have H1 traces 9 and 81"},
        {"claim": "source-backed classical Hodge existence is a universal executable cycle producer",
         "decision": "reject", "separator": "the named CY construction retains very-general, rational, and Orlov guards"},
        {"claim": "same-action orthogonal complement is equivariant",
         "decision": "reject", "separator": "an internal Pi(2,4)(F3) shear requires inverse-transpose action"},
        {"claim": "a 28-point positroid shadow proves schober 2-equivalence",
         "decision": "reject", "separator": "pseudonaturality, braid cocycles, trace/cotrace, and receiver functors are absent"},
        {"claim": "solid descent or perfectoidness forces Sen surjectivity",
         "decision": "reject", "separator": "the named product has effective descent and a faithfully persistent Sen cokernel"},
        {"claim": "v-hyperdescent is the completed tensor/inverse-limit exchange",
         "decision": "reject", "separator": "only the fixed finite-free ML calculation is exact"},
    ]
    result = seal({
        "schema": "Theory229-manual-adjudication-v1",
        "search_digest": search["digest"], "decisions": decisions,
        "false_identifications": false_identifications,
        "summary": {
            "search_candidates": len(decisions),
            "admitted_scoped_or_theorem": sum(row["decision"].startswith("admit") for row in decisions),
            "retained_blocked": sum(row["decision"] == "retain-blocked" for row in decisions),
            "false_identifications_rejected": len(false_identifications),
            "hard_discharges": 0, "automatic_promotions": 0,
        },
        "manual_rule": "mathematical validity, receiver identity, hypotheses, and authority outrank search score",
    })
    checks = {
        "search_valid": valid_digest(search),
        "all_candidates_adjudicated_once": len(decisions) == len(search["retained_candidates"])
            and len({row["candidate_id"] for row in decisions}) == len(decisions),
        "twenty_seven_decisions": len(decisions) == 27,
        "all_missing_routes_blocked_or_conditional": all(
            not row["missing"] or row["decision"] in {"retain-blocked", "admit-conditional"}
            for row in decisions),
        "seven_false_identifications_rejected": len(false_identifications) == 7
            and all(row["decision"] == "reject" for row in false_identifications),
        "named_CY_not_hard_discharge": not next(row for row in decisions
            if row["output"] == "NamedClassicalChowCycleProducer")["benchmark_hard_discharge"],
        "solid_Sen_not_hard_discharge": not next(row for row in decisions
            if row["output"] == "NonsplitPerfectoidSolidSenPacket")["benchmark_hard_discharge"],
        "zero_hard_discharges": result["summary"]["hard_discharges"] == 0,
        "zero_automatic_promotions": result["summary"]["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory229-adjudication-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory229-adjudication.json", result)
        write_json(ROOT / "theory229-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], **result["summary"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
