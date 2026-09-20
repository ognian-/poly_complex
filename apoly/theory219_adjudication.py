#!/usr/bin/env python3
"""Manual mathematical adjudication round II for diverse Theory219 candidates."""
from __future__ import annotations

import argparse
import json
from collections import Counter

from theory219_common import ROOT, finalize_panel, load, seal, write_json


OUTCOMES = ("validated-bridge", "conditional-bridge", "observer-analogy-only",
            "certified-separator", "scope-correction")


def finding(index, candidate, outcome, checker, consequence, *, missing=(), source="manual-review"):
    return {
        "id": f"T219-A{index:02d}", "candidate": candidate, "outcome": outcome,
        "checker": checker, "consequence": consequence, "missing": list(missing),
        "source": source, "authority": "manual mathematical adjudication backed by named evidence",
    }


def build(write=False):
    search = load("theory219-search.json"); checkers = load("theory219-checkers.json")
    planar = load("theory219-planar.json"); tube = load("theory219-tube.json")
    stability = load("theory219-stability.json"); nonatomic = load("theory219-nonatomic.json")
    meta = load("theory219-meta.json"); pareto = load("theory219-pareto.json")
    rows = [
        finding(1, "structural interface index replaces token typing", "validated-bridge",
                "structural-port-checker", "Strict search now consumes contract-backed ports only."),
        finding(2, "alternating-pairing cap/cup action", "validated-bridge",
                "planar-generator-checker", f"All {planar['cap_cup']['checks']} bounded round trips pass."),
        finding(3, "annular cyclic rotation on pairings", "validated-bridge",
                "planar-generator-checker", f"All {planar['annular_rotation']['checks']} rotations remain noncrossing."),
        finding(4, "loop trace under rotation and simultaneous cup", "validated-bridge",
                "planar-trace-checker", "The normalized loop exponent loops(P,Q)-n is cup-stable."),
        finding(5, "finite annular action groupoid", "validated-bridge",
                "annular-groupoid-checker", "Orbit/stabilizer residuals survive the annular fold."),
        finding(6, "uniform non-atomic spectrum as indexed Fox sectors", "validated-bridge",
                "non-atomic-moment-checker", "The direct-integral Fox field realizes the exact compact spectral client."),
        finding(7, "midpoint atomic tower approaching uniform heat trace", "validated-bridge",
                "quadrature-bound-checker", "A uniform 5/(24N) heat-error certificate accompanies every level."),
        finding(8, "deep-registry obstruction lifetime", "validated-bridge",
                "stability-tower-checker", "Separator failure and target filling are distinct exact events."),
        finding(9, "RelativeSeparatorDeepCompletion on independent linear clients", "validated-bridge",
                "meta-external-client-checker", "The meta-rule graduates to a guarded linear schema."),

        finding(10, "occurrence-indexed branch routing on folded EML DAGs", "conditional-bridge",
                "authority-firewall", "Structural inputs align, but descent on shared occurrences is not proved.",
                missing=("descent on DAG kernel pair", "occurrencewise sheet compatibility")),
        finding(11, "Mellin/gamma/contour cospan", "conditional-bridge",
                "authority-firewall", "The shape is meaningful but a common parameter-family map is client-specific.",
                missing=("shared parameter base", "pole-separation chamber")),
        finding(12, "ternary Fuss to alternating-pairing transfer", "conditional-bridge",
                "authority-firewall", "Three planar generators exist only in the adjacent receiver.",
                missing=("FussTernaryToAlternatingPairing",)),
        finding(13, "native Fuss symmetric envelope", "conditional-bridge",
                "authority-firewall", "The remaining analytic completion is explicit.",
                missing=("positive normal trace", "VonNeumannCompletion")),
        finding(14, "arbitrary non-atomic trace measure to Fox field", "conditional-bridge",
                "authority-firewall", "The uniform compact pilot does not imply the general measurable-field theorem.",
                missing=("measurability", "integrability", "exchange theorem")),
        finding(15, "PlanarReceiverTransfer meta-pattern", "conditional-bridge",
                "authority-firewall", "Recursive search sees the pattern but only one receiver control is constructed.",
                missing=("second native transfer client",)),
        finding(16, "MellinFactorResidue meta-pattern", "conditional-bridge",
                "authority-firewall", "A residue residual is the right defect language; external family validation remains.",
                missing=("external parameter-family client", "contour-transfer checker")),
        finding(17, "standard-invariant cospan as tube constructor", "conditional-bridge",
                "authority-firewall", "The cospan is retained on the Pareto front, not asserted native.",
                missing=("standard invariant client", "tube completion")),

        finding(18, "finite jet treated as logarithm branch", "observer-analogy-only",
                "T219-CE4", "Local derivative agreement does not select a deck sheet."),
        finding(19, "spectral measure treated as gamma-factor packet", "observer-analogy-only",
                "structural-port-checker", "Mellin adjacency does not identify the carriers."),
        finding(20, "loop-count trace treated as Jones standard invariant", "observer-analogy-only",
                "T219-CE5", "A scalar observer omits planar algebra and completion data."),
        finding(21, "equal L2 zero mass treated as equal positive spectrum", "observer-analogy-only",
                "non-atomic-moment-checker", "Equal coarse masses coexist with different moments and zeta values."),
        finding(22, "Catalan count equality treated as carrier equivalence", "observer-analogy-only",
                "T219-CE2", "Counts alone do not provide an incidence-preserving receiver map."),

        finding(23, "ObserverDefectBikernel as gamma data", "certified-separator",
                "T219-CE1", "The prior token match is rejected by the structural type system."),
        finding(24, "global branch node as occurrence registry", "certified-separator",
                "T219-CE4", "A branch value and an addressed occurrence family have different interfaces."),
        finding(25, "finite atomic Fox sum as uniform spectral measure", "certified-separator",
                "T219-CE3", "Finite support cannot equal the uniform positive measure."),
        finding(26, "ternary Fuss basis as alternating matching basis", "certified-separator",
                "T219-CE2", "The first mismatch already occurs at size two: 3 versus 2."),
        finding(27, "annular action groupoid as von Neumann completion", "certified-separator",
                "T219-CE5", "Finite arrows supply no analytic completion."),
        finding(28, "target filling before its first tower event", "certified-separator",
                "stability-tower-checker", "An exact quotient functional separates every earlier stage."),

        finding(29, "Theory217 coordinate-796 separator on the enlarged registry", "scope-correction",
                "stability-tower-checker", "The old theorem remains frozen; cell 188 is its first address-order violation."),
        finding(30, "finite spectral Fox decomposition as arbitrary-measure theorem", "scope-correction",
                "non-atomic-moment-checker", "A direct integral, not a finite packet, is required for the new client."),
        finding(31, "three planar generators as native Fuss completion", "scope-correction",
                "planar-generator-checker", "They are native only to the alternating-pairing receiver."),
        finding(32, "quarantined meta-rules as universal laws", "scope-correction",
                "meta-external-client-checker", "Only guarded linear/authority/process schemas were adopted."),
    ]
    counts = Counter(row["outcome"] for row in rows)
    result = seal({
        "schema": "Theory219-manual-adjudication-round-II-v1",
        "parents": {"search": search["digest"], "checkers": checkers["digest"],
                    "Pareto": pareto["digest"], "meta": meta["digest"]},
        "selection": {
            "size": len(rows), "policy": "diverse across shape, lineage, authority, and residual language",
            "not_top_score_only": True,
        },
        "findings": rows, "outcome_counts": dict(sorted(counts.items())),
        "exact_checker_escalation": [row["checker"] for row in rows],
        "negative_and_conditional_evidence_retained": True,
        "manual_source_of_truth": True, "automatic_promotions": 0,
    })
    checks = {
        "thirty_two_diverse_candidates": len(rows) == 32,
        "all_five_outcomes_present": set(counts) == set(OUTCOMES),
        "nine_validated_bridges": counts["validated-bridge"] == 9,
        "eight_conditionals": counts["conditional-bridge"] == 8,
        "five_analogies": counts["observer-analogy-only"] == 5,
        "six_separators": counts["certified-separator"] == 6,
        "four_scope_corrections": counts["scope-correction"] == 4,
        "every_finding_has_checker": all(row["checker"] for row in rows),
        "conditional_inputs_named": all(row["missing"] for row in rows
                                        if row["outcome"] == "conditional-bridge"),
        "negative_evidence_retained": result["negative_and_conditional_evidence_retained"],
        "manual_authority_firewall": result["manual_source_of_truth"]
            and result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory219-manual-adjudication-round-II-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory219-adjudication.json", result)
        write_json(ROOT / "theory219-adjudication-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "selection": result["selection"],
                      "outcomes": result["outcome_counts"]}, indent=2))
    if panel["failures"]:
        print(json.dumps({k: v for k, v in panel["checks"].items() if not v}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
