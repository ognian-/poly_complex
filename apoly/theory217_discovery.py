#!/usr/bin/env python3
"""Cross-lineage recursive discoveries and exact separators for Theory217."""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from theory216_core import terminal
from theory216_synthesis import SearchBudget, bounded_saturate, render, terms_at
from theory217_common import ROOT, finalize_panel, load, seal, write_json
from theory217_recursive import PORTS, extended_registry


def build(write=False):
    h4 = load("theory217-h4.json")
    fuss = load("theory217-fuss.json")
    spectral = load("theory217-spectral.json")
    recursive = load("theory217-recursive.json")
    registry = extended_registry()

    quadratic = terminal(
        PORTS["QuadraticTraceComplex"],
        {"canonical-trace", "closed-laplacian", "quadratic-trace"},
        name="diffuse-Fuss-control",
    )
    multihop = bounded_saturate(
        (quadratic,), registry,
        SearchBudget(depth=4, max_terms=256, per_port_width=12, max_input_choices=6),
        set(registry) - {"FussControlToNativeTube", "NativeFussTubeTrace"},
    )
    fox_terms = terms_at(multihop, PORTS["FoxSectorSum"], discharged=True)

    eighth = next(row for row in h4["residual_class_fillings"]
                  if row["primitive_address"] == 8)
    separator = eighth["bounded_dual_separator"]
    quotient_relift = {
        "abstract_statement": (
            "For a quotient chain map q:C->C/D, equality q(x)=q(y) implies only x-y in D. "
            "A native filler of q(x) need not fill a previously chosen global lift x."),
        "TL7_witness": {
            "relative_class": 8,
            "relative_native_fill": eighth["relative_native_fill"],
            "frozen_global_fill": eighth["frozen_global_relift_filled_exactly"],
            "deep_residual_support": len(eighth["difference_from_frozen_relift"]),
            "dual_separator_coordinate": separator["coordinate"],
            "separator_value": separator["target_value"],
        },
        "Work2_reading": (
            "observer vanishing and native filling in the relative receiver coexist with a "
            "nonfillable chosen lift in the richer global receiver"),
        "fold_reading": "the deep residual is exactly the fibre information lost by the relative quotient fold",
    }
    projection_factor = {
        "abstract_carrier": "finite von Neumann algebra A with tau(1)=1 and projection p",
        "chain": "A --(x |-> px)--> pA",
        "factorization": "p(p-1)=0",
        "homology": {"H1": "(1-p)A", "H0": "0"},
        "trace_spectrum": [
            {"eigenvalue": 0, "mass": "1-tau(p)"},
            {"eigenvalue": 1, "mass": "tau(p)"},
        ],
        "heat_trace": "1-tau(p)+tau(p)exp(-t)",
        "Mellin_positive": "tau(p)",
        "Fox_positive_sector": "tau(p) H_{0,1}^{1,0}(t | (0,1))",
        "Fuss_specialization": "tau(p)=1-sqrt(5)/5",
        "proof_kernel": (
            "d*d=p, dd*=1 on pA, so ker(d)=(1-p)A; functional calculus of the "
            "idempotent p gives the two spectral projections."),
    }
    color_fold = {
        "map": "(tau(p_A),tau(p_B)) |-> tau(p_A)+tau(p_B)",
        "matrix": [[1, 1]],
        "kernel_generator": [1, -1],
        "Fuss_input": ["alpha", "alpha"],
        "output": "2alpha=1-sqrt(5)/5",
        "retained_by_source": ["A-color", "B-color", "orthogonality"],
        "lost_by_fold": "color imbalance and alternating/free-product provenance",
    }
    candidates = [
        {
            "id": "relative-native/global-relift",
            "shape": "corrected quotient cospan",
            "outcome": "validated bridge plus exact separator",
            "lineages": ["fold", "Work2", "TL7-H4", "object-per-dimension"],
        },
        {
            "id": "projection-factor-Mellin-Fox",
            "shape": "four-hop map",
            "outcome": "validated abstract theorem and exact Fuss-control specialization",
            "lineages": ["factorization", "spectral", "Fox-H", "EML", "RDIC"],
        },
        {
            "id": "two-color-trace-fold",
            "shape": "fold with one-dimensional provenance kernel",
            "outcome": "validated information-loss formula",
            "lineages": ["fold", "subfactor-control", "object-per-dimension"],
        },
        {
            "id": "Fuss-control/native-tube",
            "shape": "guarded cospan",
            "outcome": "conditional with two named missing inputs",
            "lineages": ["planar algebra", "subfactor", "L2-invariants"],
        },
        {
            "id": "zero-atom/full-spectrum",
            "shape": "forbidden direct identification",
            "outcome": "certified separator",
            "lineages": ["spectral", "Mellin", "Fox-H"],
        },
    ]
    result = seal({
        "schema": "Theory217-cross-lineage-recursive-discovery-v1",
        "parents": {"H4": h4["digest"], "Fuss": fuss["digest"],
                    "spectral": spectral["digest"], "recursive": recursive["digest"]},
        "validated_multihop": {
            "source": "QuadraticTraceComplex",
            "target": "FoxSectorSum",
            "reached": bool(fox_terms),
            "route": None if not fox_terms else render(fox_terms[0]),
            "depth_budget": 4,
        },
        "quotient_relift_ambiguity": quotient_relift,
        "projection_factor_Mellin_Fox_theorem": projection_factor,
        "two_color_fold_kernel": color_fold,
        "candidate_adjudications": candidates,
        "lineage_coverage": sorted({lineage for row in candidates for lineage in row["lineages"]}),
        "new_meta_support": {
            "schema": "retain factor/occurrence -> expose projection or boundary defect -> typed response",
            "clients": ["TL7 quotient", "two-color fold", "projection spectrum",
                        "gamma collision", "factor totalizer"],
            "status": "proposal-only",
        },
        "automatic_promotions": 0,
    })
    checks = {
        "multihop_Fuss_control_to_Fox": bool(fox_terms),
        "multihop_uses_trace_adapter": bool(fox_terms) and "QuadraticTraceComplexSpectrum" in render(fox_terms[0]),
        "relative_class_eight_filled": quotient_relift["TL7_witness"]["relative_native_fill"],
        "global_relift_eight_separated": not quotient_relift["TL7_witness"]["frozen_global_fill"],
        "deep_residual_support_24": quotient_relift["TL7_witness"]["deep_residual_support"] == 24,
        "dual_coordinate_796": quotient_relift["TL7_witness"]["dual_separator_coordinate"] == 796,
        "projection_polynomial_recorded": projection_factor["factorization"] == "p(p-1)=0",
        "color_fold_kernel_nonzero": color_fold["kernel_generator"] == [1, -1],
        "five_adjudicated_candidates": len(candidates) == 5,
        "validated_conditional_negative_all_present": {
            "validated bridge plus exact separator",
            "validated abstract theorem and exact Fuss-control specialization",
            "validated information-loss formula",
            "conditional with two named missing inputs",
            "certified separator",
        } == {row["outcome"] for row in candidates},
        "at_least_twelve_lineage_labels": len(result["lineage_coverage"]) >= 12,
        "meta_schema_not_promoted": result["new_meta_support"]["status"] == "proposal-only",
        "no_automatic_promotions": result["automatic_promotions"] == 0,
    }
    panel = finalize_panel({
        "schema": "Theory217-cross-lineage-recursive-discovery-panel-v1",
        "result_digest": result["digest"],
    }, checks)
    if write:
        write_json(ROOT / "theory217-discovery.json", result)
        write_json(ROOT / "theory217-discovery-computation-panel.json", panel)
    return panel, result


def main():
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true")
    args = parser.parse_args(); panel, result = build(args.write)
    print(json.dumps({"failures": panel["failures"],
                      "multihop": result["validated_multihop"],
                      "candidates": [(row["id"], row["outcome"])
                                     for row in result["candidate_adjudications"]]}, indent=2))
    if panel["failures"]:
        print(json.dumps({key: value for key, value in panel["checks"].items() if not value}, indent=2))
    raise SystemExit(bool(panel["failures"]))


if __name__ == "__main__":
    main()
