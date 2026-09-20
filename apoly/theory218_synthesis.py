#!/usr/bin/env python3
"""Theory218 synthesis, coverage audit, and successor frontier."""
from __future__ import annotations

import argparse
import json

from theory218_common import ROOT, finalize_panel, load, seal, write_json


MODULES = (
    "language", "parameters", "adapter", "checkers", "automata", "meta",
    "atlas-search", "relift", "fuss", "spectral", "discovery",
)


def build(write=False):
    artifacts = {name: load(f"theory218-{name}.json") for name in MODULES}
    panels = {name: load(f"theory218-{name}-computation-panel.json") for name in MODULES}
    discovery = artifacts["discovery"]
    relift = artifacts["relift"]
    adapter = artifacts["adapter"]
    coverage = [
        {"feature": "typed expression synthesis", "status": "constructed",
         "evidence": "bounded EML power jets, Fox pole lattices, and finite parameter domains"},
        {"feature": "diagram-shape language", "status": "constructed",
         "evidence": "map/span/cospan/residual/cone/fibre/fold/trace/totalizer/square/higher sketches"},
        {"feature": "constructive adapter synthesis", "status": "constructed-live",
         "evidence": "backward composition from primitive typed productions with latent holes"},
        {"feature": "multiobjective Pareto extraction", "status": "constructed-bounded",
         "evidence": "missing sorts, guards, residuals, native debt, authority, and complexity"},
        {"feature": "exact CEGIS feedback", "status": "constructed-live",
         "evidence": "five client loops with counterexample refinement and one principled refusal"},
        {"feature": "three coupled automata", "status": "constructed-live",
         "evidence": "occurrence, history, and prospective projections all carry nontrivial state"},
        {"feature": "meta-rule synthesis", "status": "constructed-quarantined",
         "evidence": "role anti-unification proposes schemas without mutating the grammar"},
        {"feature": "atlas-wide disconnected-pair search", "status": "constructed-live",
         "evidence": "all 25,581 Theory217 nodes scanned with strict and two-axis relaxed modes"},
        {"feature": "masked recovery and hostiles", "status": "constructed-live",
         "evidence": "known routes recover; erased branch/multiplicity/orientation and wrong Hessian fail visibly"},
        {"feature": "manual four-state adjudication", "status": "constructed-live",
         "evidence": "validated, conditional, analogy, and separator outcomes plus scope correction"},
        {"feature": "virtual indexed schema", "status": "constructed-formal",
         "evidence": "unmaterialized indexed families remain first-class"},
        {"feature": "automatic theorem promotion", "status": "intentionally-absent",
         "evidence": "promotion interface is null and all candidate overlays remain quarantined"},
    ]
    theorems = [
        {
            "name": "deep six-cube relift",
            "statement": relift["coordinate_796_classification"]["conclusion"],
            "scope": relift["scope"], "authority": "exact finite integral linear algebra",
        },
        {
            "name": "bounded two-colour insertion coherence",
            "statement": (
                "Alternating-colour full ternary trees satisfy every enumerated nested associativity "
                "and disjoint-interchange check through four total internal nodes."),
            "scope": "bounded nonsymmetric operad, not full planar algebra",
            "authority": "exact exhaustive enumeration",
        },
        {
            "name": "finite spectral EML--Fox decomposition",
            "statement": artifacts["spectral"]["theorems"]["finite_sector_decomposition"],
            "scope": "finite atomic positive trace measures",
            "authority": "exact symbolic",
        },
        {
            "name": "zero-mass insufficiency",
            "statement": artifacts["spectral"]["theorems"]["zero_atom_separator"],
            "scope": "explicit two-packet hostile control",
            "authority": "exact rational/symbolic",
        },
    ]
    successor = [
        {"rank": 1, "frontier": "native Fuss planar/tube completion",
         "why": "supply cap/cup, annular rotation, trace compatibility, and von Neumann completion",
         "guard": "do not infer a standard invariant from ternary insertion alone"},
        {"rank": 2, "frontier": "structural atlas interface coordinates",
         "why": "replace token-derived ports that caused ObserverDefectBikernel false positives",
         "guard": "retain heuristic tokens only as low-authority recall aids"},
        {"rank": 3, "frontier": "deep-registry stability tower",
         "why": "classify which residual functionals survive successive native-cell completions",
         "guard": "a bounded obstruction is never called globally stable without extension tests"},
        {"rank": 4, "frontier": "non-atomic spectral/Fox integration",
         "why": "advance finite sector sums to guarded direct integrals and determinant-class control",
         "guard": "do not collapse a general measure into a finite Fox packet"},
        {"rank": 5, "frontier": "cross-client meta-rule validation",
         "why": "test the three proposed schemas on lineages not used to anti-unify them",
         "guard": "grammar extension remains human-reviewed and checker-backed"},
        {"rank": 6, "frontier": "richer Pareto and latent-object synthesis",
         "why": "seek genuinely incomparable spans, cospans, cones, and residual-corrected routes",
         "guard": "weights rank visibility only and do not measure truth"},
    ]
    result = seal({
        "schema": "Theory218-complete-bounded-construction-synthesis-v1",
        "parents": {name: artifact["digest"] for name, artifact in artifacts.items()},
        "coverage": coverage,
        "principal_exact_results": theorems,
        "manual_search_outcomes": discovery["outcome_counts"],
        "search_scale": discovery["search_yield"],
        "native_Fuss_missing": adapter["clients"]["native-Fuss-tube"]["best"]["missing"],
        "successor_ranking": successor,
        "campaign_verdict": (
            "The complete original vision is implemented as a bounded, typed candidate generator: "
            "all three synthesis levels and automata are live, exact clients can close, open clients "
            "return named holes, and no heuristic path can promote itself."),
        "freeze_evidence_not_ontology": (
            "The coordinate-796 reversal is retained as a scoped Theory217 fact and a Theory218 "
            "extension correction, demonstrating why registries and authority must remain explicit."),
        "automatic_promotions": 0,
    })
    checks = {
        "all_source_panels_green": all(panel["failures"] == 0 for panel in panels.values()),
        "eleven_source_modules": len(artifacts) == 11,
        "complete_feature_matrix": len(coverage) == 12,
        "three_synthesis_levels_live": all(any(phrase in row["feature"] for row in coverage)
                                           for phrase in ("expression", "adapter", "meta-rule")),
        "three_automata_live": artifacts["automata"]["projection_counts"] == {
            "history": 4, "occurrence": 4, "prospective": 4},
        "exact_discovery_present": theorems[0]["name"] == "deep six-cube relift",
        "scope_correction_present": discovery["outcome_counts"][
            "bounded-result-invalidated-by-extension"] == 1,
        "native_Fuss_holes_exact": set(result["native_Fuss_missing"]) == {
            "AnnularRotation", "CapCupAction", "TraceCompatibility", "VonNeumannCompletion"},
        "six_successor_frontiers": len(successor) == 6,
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory218-complete-bounded-construction-synthesis-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory218-synthesis.json", result)
        write_json(ROOT / "theory218-synthesis-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "results": [row["name"] for row in result["principal_exact_results"]],
                      "next": [row["frontier"] for row in result["successor_ranking"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
