#!/usr/bin/env python3
"""Adjudicate independent mathematical and provenance attacks on Theory225."""
from __future__ import annotations

import argparse
import json

from theory225_common import ROOT, finalize_panel, load, seal, valid_digest, write_json


FROZEN_V2 = "55cee5737b3ace9a63b86493d5f5ffdee01cb906683b1d16f62bd73dd815491f"


def build(write=False):
    metric = load("theory225-metric.json")
    harmonic = load("theory225-harmonic.json")
    coxeter = load("theory225-coxeter.json")
    literature = load("theory225-literature.json")
    halo = load("theory225-halo-live.json")
    adjudication = load("theory225-adjudication.json")
    v2 = load("benchmark-clients/manifest-v2.json")
    v3 = load("benchmark-clients/manifest.json")
    run = load(halo["run_manifest"]["path"])
    harmonic_source = (ROOT / "apoly/theory225_harmonic.py").read_text()
    metric_source = (ROOT / "apoly/theory225_metric.py").read_text()
    lean_source = (ROOT / "env-lean/EnvLean/HarmonicReceiver225.lean").read_text()
    findings = [
        {
            "id": "REV-P01", "reviewer": "skeptical-halo-reviewer", "severity": "critical",
            "finding": "registry replay overwrote the frozen v2 manifest with a stale v3 packet",
            "resolution": "restore exact Theory224 digest 55cee... and make the v3 builder load, validate, and never rewrite it",
            "evidence": v2["digest"], "status": "resolved",
        },
        {
            "id": "REV-P02", "reviewer": "skeptical-halo-reviewer", "severity": "high",
            "finding": "conditioned roles initially saw v3 campaign conclusions and were circular",
            "resolution": "replace them with clean conditioned roles using the same frozen v2 spec plus only blind parent and declared frontier",
            "evidence": halo["digest"], "status": "resolved",
        },
        {
            "id": "REV-L01", "reviewer": "skeptical-halo-reviewer", "severity": "material",
            "finding": "W30-C001 was method-used but marked unconsumed; C004 adjudication read the wrong status field",
            "resolution": "classify C001 as bounded method consumption and C004 as exact finite-instance consumption; retain every excluded theorem",
            "evidence": literature["digest"], "status": "resolved",
        },
        {
            "id": "REV-M01", "reviewer": "metric-harmonic-attacker", "severity": "material",
            "finding": "the artifact falsely said all seven compressed forward arrows agree across slots",
            "resolution": "state only slotwise native/dagger coincidence and explicitly deny cross-slot equality",
            "evidence": harmonic["digest"], "status": "resolved",
        },
        {
            "id": "REV-M02", "reviewer": "metric-harmonic-attacker", "severity": "scope",
            "finding": "moment residual language conflated source relation energy with the distinct target Leibniz boundary",
            "resolution": "split source and target statements in harmonic, registry, engine, halo, and synthesis records",
            "evidence": harmonic["digest"], "status": "resolved",
        },
        {
            "id": "REV-F01", "reviewer": "metric-harmonic-attacker", "severity": "scope",
            "finding": "Lean residual lemmas used square matrices although the client maps are rectangular",
            "resolution": "generalize both lemmas to independent source and target finite index types",
            "evidence": "env-lean/EnvLean/HarmonicReceiver225.lean", "status": "resolved",
        },
        {
            "id": "REV-M03", "reviewer": "metric-harmonic-attacker", "severity": "scope",
            "finding": "eventual positivity was justified by an overly loose positive-leading-coefficient phrase",
            "resolution": "record the precise x^(-n)G_n to identity argument and isolate the x=5/2 pseudo-metric control",
            "evidence": metric["digest"], "status": "resolved",
        },
        {
            "id": "REV-C01", "reviewer": "skeptical-halo-reviewer", "severity": "material",
            "finding": "the general thick-building cone formula exceeded executable evidence",
            "resolution": "make it explicitly conditional on connectedness, source homology, and primitive apartment inclusion; retain q^4-1 as the exact graph theorem",
            "evidence": coxeter["digest"], "status": "scope-limited-not-erased",
        },
        {
            "id": "REV-S01", "reviewer": "skeptical-halo-reviewer", "severity": "scope",
            "finding": "Direct* masked routes are macro aliases, not independent rediscovery",
            "resolution": "classify all three as visibility calibration in adjudication and synthesis",
            "evidence": adjudication["digest"], "status": "scope-limited-not-erased",
        },
        {
            "id": "REV-F02", "reviewer": "both reviewers", "severity": "permanent-limit",
            "finding": "selective Lean files prove algebraic kernels and profiles, not the Sage ranks, mapping-cone homology, analytic claims, or registry chronology",
            "resolution": "retain claim-local authority and exact-computation receipts; do not call the selective kernels full formalization",
            "evidence": "env-lean/EnvLean/Theory225Kernel.lean", "status": "scope-limited-not-erased",
        },
        {
            "id": "REV-P03", "reviewer": "skeptical-halo-reviewer", "severity": "permanent-limit",
            "finding": "digest parentage checks artifact dependency, not raw historical execution chronology",
            "resolution": "state the missing raw transport explicitly in every run manifest and conclusion",
            "evidence": run["digest"], "status": "scope-limited-not-erased",
        },
    ]
    result = seal({
        "schema": "Theory225-independent-role-review-adjudication-v1",
        "review_roles": ["metric-harmonic-attacker", "skeptical-halo-reviewer", "integrator"],
        "findings": findings,
        "blocking_open": [r["id"] for r in findings if r["severity"] in {"critical", "high"}
                          and r["status"] != "resolved"],
        "publication_verdict": "pass after corrections, with explicit formal and provenance limits",
        "successor_requests": [
            "same-carrier native harmonic projection natural for seven distinct slot maps and rotation",
            "normalizer-equivariant thick B2 building comparison with local groups and panels",
        ],
        "automatic_promotions": 0,
    })
    consumed = sorted(r["candidate_id"].split(":", 1)[1]
                      for r in adjudication["adjudications"]
                      if r["source"] == "source-method"
                      and r["conclusion_class"] == "scoped method consumption")
    conditioned_specs = []
    for delta_pointer in halo["sentinel_deltas"].values():
        delta = load(delta_pointer["path"])
        conditioned_input = load(delta["conditioned_packet"]["path"].replace(
            "conditioned-output", "conditioned-input"))
        conditioned_specs.append(conditioned_input["client_spec"])
    checks = {
        "no_open_blockers": not result["blocking_open"],
        "frozen_v2_manifest_exact": valid_digest(v2) and v2["digest"] == FROZEN_V2
            and v2["schema"] == "BenchmarkClientManifest-v2",
        "v3_chains_to_frozen_v2": v3["previous_manifest_digest"] == FROZEN_V2
            and v3["previous_manifest_path"] == "benchmark-clients/manifest-v2.json",
        "conditioned_inputs_use_only_v2_specs": sorted(conditioned_specs)
            == sorted(row["digest"] for row in (load(f"benchmark-clients/{name}-v2.json")
                for name in ("classical-hodge", "categorical-kahler", "discrete-lie", "condensed-perfectoid"))),
        "literature_consumption_correct": consumed == ["W30-C001", "W30-C004"]
            == literature["consumption_summary"]["consumed"],
        "slotwise_not_cross_slot_claim": "No cross-slot equality is asserted" in harmonic[
            "compressed_common_arrows"]["theorem"] and "All seven forward arrows agree" not in harmonic_source,
        "source_target_residuals_separate": "source residual is exactly minus relation energy" in harmonic[
            "moment_path"]["interpretation"] and "target is a relation-decorated" in harmonic[
                "moment_path"]["interpretation"],
        "rectangular_Lean_kernel": "(A N : Matrix ι κ ℚ) (U W : Matrix κ ι ℚ)" in lean_source,
        "precise_eventual_positivity": "x^(-n)G_n(x) tends entrywise to the identity" in metric_source,
        "thick_cone_formula_guarded": "conditional_cone_after_integral_transfer" in coxeter[
            "thick_building_residual"]["formulas"] and "conditional_cone_guard" in coxeter[
                "thick_building_residual"],
        "masked_routes_not_novel": all(r["conclusion_class"] == "visibility/macro-alias calibration"
            for r in adjudication["adjudications"] if r["source"] == "masked-calibration"),
        "provenance_limit_retained": not run["raw_agent_transport_logs_retained"]
            and "not a raw execution chronology" in run["ordering_receipt"],
        "fifteen_open_no_promotions": halo["hard_obligations"] == 15
            and not halo["hard_discharges"] and result["automatic_promotions"] == 0,
    }
    # The clean-role names live in the conditioned output packets; check them directly.
    checks["clean_conditioned_roles_named"] = all(
        "conditioned_clean" in load(load(ptr["path"])["conditioned_packet"]["path"])["agent_instance"]
        for ptr in halo["sentinel_deltas"].values())
    panel = finalize_panel({"schema": "Theory225-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory225-review.json", result)
        write_json(ROOT / "theory225-review-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "verdict": result["publication_verdict"],
                      "open_blockers": result["blocking_open"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
