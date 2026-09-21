#!/usr/bin/env python3
"""Adjudicate the attacker, literature-liaison, and skeptical Theory224 reviews."""
from __future__ import annotations

import argparse
import json

from theory224_common import ROOT, finalize_panel, load, seal, write_json


def build(write=False):
    planar = load("theory224-planar.json"); backtest = load("theory224-halo-backtest.json")
    registry = load("theory224-halo-registry.json"); halo = load("theory224-halo-live.json")
    adjudication = load("theory224-adjudication.json"); engine = load("theory224-engine.json")
    analytic = load("theory224-analytic.json"); literature = load("theory224-literature.json")
    seam = planar["native_planar_relations"]["seam_obstruction"]
    findings = [
        {"id": "REV-A01", "reviewer": "attacker", "severity": "blocking",
         "finding": "the original four-arm fixture was synthetic and client-shaped",
         "resolution": "replaced by git-show/AST extraction from pinned Theory222/223 trees; client-named rules excluded",
         "evidence": backtest["digest"], "status": "resolved"},
        {"id": "REV-A02", "reviewer": "attacker", "severity": "material",
         "finding": "two n=1 cap/rotation composites were ill typed, not failed equalities",
         "resolution": "separated 140 defined tests, 126 failures, and two ill-typed composites",
         "evidence": planar["digest"], "status": "resolved"},
        {"id": "REV-A03", "reviewer": "attacker", "severity": "material",
         "finding": "Coxeter type-erasure hostile retained rather than erased type",
         "resolution": "renamed retained-type mismatch and added the successful lossy-erasure collision",
         "evidence": engine["digest"], "status": "resolved"},
        {"id": "REV-S01", "reviewer": "skeptic", "severity": "blocking",
         "finding": "registry omitted type guards, residual ASTs, proof forests, and version pins",
         "resolution": "append-only BenchmarkClientSpec-v2 adds each required field",
         "evidence": registry["digest"], "status": "resolved"},
        {"id": "REV-S02", "reviewer": "skeptic", "severity": "blocking",
         "finding": "live halo lacked durable manifest, sentinel, deep-attack, and adjudication packets",
         "resolution": "digest-chained packet family added with explicit raw-transport-log limitation",
         "evidence": halo["digest"], "status": "resolved"},
        {"id": "REV-S03", "reviewer": "skeptic", "severity": "blocking",
         "finding": "adjudication conflated conclusion class and authority",
         "resolution": "v2 rows separate both axes and link exact evidence/checker digests",
         "evidence": adjudication["digest"], "status": "resolved"},
        {"id": "REV-S04", "reviewer": "skeptic", "severity": "scope",
         "finding": "varying-parameter, saturation, Kahler, and B2 claims were too broad",
         "resolution": "claims narrowed to tested parameters, degrees, carriers, actions, and coefficient rings",
         "evidence": analytic["digest"], "status": "resolved"},
        {"id": "REV-L01", "reviewer": "literature-liaison", "severity": "material",
         "finding": "Boolean intervals were conflated with local-diamond confluence",
         "resolution": "four cards are explicit unconsumed method probes; C001 separates the three proof shapes",
         "evidence": literature["digest"], "status": "resolved"},
        {"id": "REV-L02", "reviewer": "literature-liaison", "severity": "scope",
         "finding": "operator, convex-cone, and warrant-lattice hypotheses were incomplete",
         "resolution": "exact hypotheses and type collisions are recorded with no theorem import",
         "evidence": literature["digest"], "status": "resolved"},
        {"id": "REV-R01", "reviewer": "integrator", "severity": "permanent-limit",
         "finding": "raw collaboration transport logs are not repository artifacts",
         "resolution": "fresh/order claims are restricted to digest-chained integrator-retained packet abstractions",
         "evidence": halo["digest"], "status": "scope-limited-not-erased"},
    ]
    result = seal({
        "schema": "Theory224-independent-role-review-adjudication-v1",
        "review_roles": ["attacker", "literature-liaison", "skeptical-reviewer", "integrator"],
        "findings": findings,
        "blocking_open": [row["id"] for row in findings if row["severity"] == "blocking"
                          and row["status"] != "resolved"],
        "publication_verdict": "pass with explicit provenance and scope limits",
        "successor_request": {
            "name": "bounded native-relation local-diamond confluence audit",
            "aim": "compare local-relation normal forms with the 302 frozen action-semantic classes",
            "authority": "recommended experiment, not a current theorem",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "all_original_blockers_resolved": not result["blocking_open"],
        "planar_defined_profile_corrected": seam["rotation-cap-tests"] == 140
            and seam["rotation-cap-failures"] == 126 and seam["rotation-cap-ill-typed"] == 2,
        "snapshot_backtest_not_synthetic_fixture": backtest["schema"].endswith("v2")
            and backtest["extraction"]["method"].startswith("git-show"),
        "temporal_grade_not_overstated": backtest["utility_grade"] == "C-valid-no-benchmark-signal",
        "registry_v2_has_guards": registry["schema"].endswith("v2")
            and all(load(item["path"])["type_guards"] for item in load("benchmark-clients/manifest.json")["clients"]),
        "durable_halo_manifest_exists": load(halo["run_manifest"]["path"])["schema"] == "HaloRunManifest-v1",
        "adjudication_axes_separate": all(row["conclusion_class"] and row["authority_after"]
                                         for row in adjudication["adjudications"]),
        "literature_zero_import": not literature["imports"]
            and all(not row["consumed_by_search"] for row in literature["cards"]),
        "provenance_limit_retained": "raw transport" in halo["main_conclusion"],
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({"schema": "Theory224-review-panel-v1",
                            "result_digest": result["digest"]}, checks)
    if write:
        write_json(ROOT / "theory224-review.json", result)
        write_json(ROOT / "theory224-review-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"], "verdict": result["publication_verdict"],
                      "open_blockers": result["blocking_open"]}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
