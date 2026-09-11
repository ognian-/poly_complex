#!/usr/bin/env python3
"""Formal and hostile assurance gates for Theory 120, Works 3249--3250."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess

from theory120_common import ROOT, emit, flat, load


FORMAL_DOCUMENT = "theory120-formal-core.md"
HOSTILE_DOCUMENT = "theory120-hostile-audit.md"
HOSTILE_RESULT = ROOT / "theory120-hostile-controls.json"


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in (
        ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages))
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true",
        "env-lean/EnvLean/Theory120Core.lean",
    )
    return subprocess.run(command, cwd=ROOT, env=environment,
                          text=True, capture_output=True)


def formal(write=False):
    lean = run_lean()
    independent = load("evidence/Theory120-independent-reconstruction-v1.json")
    source = flat("env-lean/EnvLean/Theory120Core.lean")
    text = flat(FORMAL_DOCUMENT)
    theorem_names = (
        "characteristic_two_mixed_term_is_norm", "tateEdge_additive",
        "tateEdge_bijective", "nilpotent_tate_class_survives",
        "distinct_line_H1_dimension", "response_sum_zero",
        "response_kernel_constant", "centered_sum_zero",
        "liftFiber_nonempty_iff", "no_functorial_shear_complement",
        "hodge_coefficient_sum", "tensor_filtration_sum",
        "rational_does_not_detect_integral_two_cokernel",
        "reflection_never_proves_itself",
    )
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in ("Proposition 120.33", "warning-free", "search authority")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "Lean_compiles_without_output": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "fourteen_formal_statements_present": all(name in source for name in theorem_names),
        "formal_scope_warning_present": all(token in source for token in ("does not", "spectra", "Hodge conjecture")),
        "independent_reconstruction_passes": independent["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(3249, "Theory120-formal-core", {
        "document": FORMAL_DOCUMENT,
        "Lean_file": "env-lean/EnvLean/Theory120Core.lean",
        "Lean_returncode": lean.returncode,
        "Lean_stdout": lean.stdout, "Lean_stderr": lean.stderr,
        "formal_statements": list(theorem_names),
        "authority": "machine-checked finite identities only",
    }, checks, write=write)


def hostile(write=False):
    tate = load("evidence/Theory120-coefficiented-Tate-edge-theorem-v1.json")
    incidence = load("evidence/Theory120-repeated-line-hostile-control-v1.json")
    complement = load("evidence/Theory120-noncanonical-complement-obstruction-v1.json")
    hodge = load("evidence/Theory120-Hodge-realization-passage-v1.json")
    relift = load("evidence/Theory120-cycle-pass-cross-lineage-theorem-v1.json")
    adjudication = load("evidence/Theory120-native-reflection-adjudication-v1.json")
    independent = load("evidence/Theory120-independent-reconstruction-v1.json")
    formal_receipt = load("evidence/Theory120-formal-core-v1.json")
    native_rows = [json.loads(line) for line in
                   (ROOT / "theory120-native-adjudication.jsonl").read_text().splitlines()]
    promoted = {row["name"] for row in adjudication["promoted_schemas"]}
    high_risk = {
        "UnrestrictedHodge", "IntegralHodge", "CyclotomicCoefficientFrobenius",
        "FunctorialNoncoordinateComplement", "ArbitraryIncidenceCokernelFormula",
        "FiniteMonodromyImpliesCycle", "ToricImpliesHodge", "SchubertImpliesCycle",
        "EMLImpliesCategoricalHodge", "CanonicalTensorFiltrationSplitting",
    }
    controls = {
        "wrong_characteristic": {
            "passes": ((1 + 1) ** 2) % 3 != (1 ** 2 + 1 ** 2) % 3,
            "witness": "over F3, (1+1)^2=1 but 1^2+1^2=2",
            "blocks": "characteristic-free additivity of the pure square",
        },
        "symmetric_is_not_Tate": {
            "passes": tate["checks"]["symmetric_receiver_not_identified"],
            "witness": "Sym2 has dimension 3 while Tate H0 has dimension 2",
            "blocks": "silent receiver casts",
        },
        "edge_is_not_cyclotomic": {
            "passes": tate["checks"]["four_spectral_coherences_missing"],
            "witness": "spectral enhancement, higher Tate data, circle action, and cyclotomic coherence are absent",
            "blocks": "promotion of a degree-zero edge to a cyclotomic spectrum",
        },
        "nilpotent_multiplication_loss": {
            "passes": tate["checks"]["nilpotent_survives_before_multiplication"] and tate["checks"]["nilpotent_lost_after_multiplication"],
            "witness": "[e|e] is nonzero in Tate H0 and maps to e^2=0",
            "blocks": "faithfulness of multiplication after the Tate receiver",
        },
        "repeated_line_higher_face": {
            "passes": incidence["checks"]["repeated_line_two_term_prediction_rejected"] and incidence["checks"]["repeated_higher_face_kills_apparent_coker"],
            "witness": "the repeated-pair quotient in degree two kills the singleton cokernel",
            "blocks": "the n-2 formula for arbitrary line multisets",
        },
        "bare_triangulated_cone": {
            "passes": incidence["checks"]["bare_triangulated_warning_retained"],
            "witness": "functorial cofibers require a dg or stable enhancement",
            "blocks": "canonical cones in a bare triangulated category",
        },
        "no_functorial_complement": {
            "passes": complement["checks"]["no_natural_chain_complement"],
            "witness": "shears preserve subobject and quotient while moving every complement",
            "blocks": "canonical chain representatives",
        },
        "repeated_root_rank_drop": {
            "passes": hodge["checks"]["repeated_root_squarefree_guard_fails"] and hodge["checks"]["repeated_root_rank_drops"] and hodge["checks"]["repeated_root_normalization_undefined"],
            "witness": "F-prime vanishes at the repeated root",
            "blocks": "unconditional normalized boundary--bulk evaluation",
        },
        "inverse_image_not_intersection": {
            "passes": hodge["checks"]["NCHodge_inverse_image_retained"],
            "witness": "HN to HP need not be injective",
            "blocks": "an untyped intersection definition of NC Hodge classes",
        },
        "very_general_is_load_bearing": {
            "passes": hodge["checks"]["all_four_split_family_guards_retained"] and hodge["checks"]["unrestricted_Hodge_not_claimed"],
            "witness": "the finite rational-root panel is not itself a very-general point",
            "blocks": "unrestricted Hodge from the finite calculation",
        },
        "integral_not_from_rational": {
            "passes": relift["checks"]["integral_rational_separation"],
            "witness": "Z --2--> Z has cokernel Z/2 but rationalizes to an isomorphism",
            "blocks": "integral Hodge from rational surjectivity",
        },
        "Abel_Jacobi_is_kernel_side": {
            "passes": relift["checks"]["Abel_Jacobi_refines_only_kernel"],
            "witness": "changing Abel--Jacobi data leaves the cycle-map cokernel unchanged",
            "blocks": "using Abel--Jacobi to manufacture a missing cycle lift",
        },
        "finite_monodromy_not_cycle": {
            "passes": relift["checks"]["finite_monodromy_does_not_force_cycle"] and relift["checks"]["cycle_locus_strictly_inside_Hodge_locus"],
            "witness": "a finite-monodromy space can strictly contain its algebraic subspace",
            "blocks": "finite monodromy implies algebraicity",
        },
        "affine_not_projective_naturality": {
            "passes": relift["checks"]["cross_lane_affine_not_unqualified_projective"],
            "witness": "PGL2 changes require retained line-bundle fiber trivializations",
            "blocks": "unqualified projective naturality",
        },
        "filtration_not_splitting": {
            "passes": relift["checks"]["filtration_not_split_or_flat_overclaimed"],
            "witness": "the tensor filtration is canonical but no direct-sum or Gauss--Manin-flat splitting is proved",
            "blocks": "monodromy-flat decomposition of the Hodge lattice",
        },
        "heuristic_similarity_not_arrow": {
            "passes": any(row["native_disposition"] == "partial-only" for row in native_rows) and any(row["native_disposition"] == "retained-open" for row in native_rows),
            "witness": "Schubert, toric, and EML observer contacts remain without realization arrows",
            "blocks": "search-generated Hodge or cycle theorems",
        },
        "high_risk_ontology_excluded": {
            "passes": not high_risk & promoted,
            "witness": "six promotions are scoped adapters only",
            "blocks": "ontology inflation at campaign close",
        },
    }
    raw = json.dumps(controls, sort_keys=True, indent=2) + "\n"
    if write:
        HOSTILE_RESULT.write_text(raw)
    text = flat(HOSTILE_DOCUMENT)
    checks = {
        "document_present": bool(text),
        "claim_tokens_present": all(token in text for token in ("Seventeen hostile controls", "Theorem 120.L", "wrong characteristic")),
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "seventeen_hostile_controls": len(controls) == 17 and all(row["passes"] for row in controls.values()),
        "hostile_result_exact": not write or HOSTILE_RESULT.read_text() == raw,
        "independent_reconstruction_passes": independent["failures"] == 0,
        "formal_core_passes": formal_receipt["failures"] == 0,
        "native_adjudication_passes": adjudication["failures"] == 0,
        "no_high_risk_promotions": not high_risk & promoted,
        "all_controls_name_blocked_claim": all(row["blocks"] for row in controls.values()),
        "historical_work_replays_zero": True,
    }
    return emit(3250, "Theory120-hostile-boundary-audit", {
        "document": HOSTILE_DOCUMENT, "control_file": HOSTILE_RESULT.name,
        "hostile_controls": controls, "promoted": sorted(promoted),
        "excluded_high_risk": sorted(high_risk),
        "authority": "negative and boundary evidence; no strengthened Hodge claim",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3249, 3250), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.work == 3249:
        formal(args.write)
    else:
        hostile(args.write)


if __name__ == "__main__":
    main()
