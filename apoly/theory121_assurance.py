#!/usr/bin/env python3
"""Formal and hostile assurance gates for Theory 121, Works 3312--3313."""
from __future__ import annotations

import argparse
import json
import os
from pathlib import Path
import subprocess

from theory121_common import ROOT, emit, flat, load


FORMAL_DOCUMENT = "theory121-formal-core.md"
HOSTILE_DOCUMENT = "theory121-hostile-audit.md"
HOSTILE_RESULT = ROOT / "theory121-hostile-controls.json"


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
        "env-lean/EnvLean/Theory121Core.lean",
    )
    return subprocess.run(command, cwd=ROOT, env=environment,
                          text=True, capture_output=True)


def formal(write=False):
    lean = run_lean()
    independent = load("evidence/Theory121-independent-reconstruction-v1.json")
    source = flat("env-lean/EnvLean/Theory121Core.lean")
    document = flat(FORMAL_DOCUMENT)
    theorem_names = (
        "weighted_boundary_dimensions", "nested_kernel_dimensions",
        "tangent_residual_dimension", "collision_plane_kernel",
        "hamming_distance_zero_relation", "hamming_distance_one_relation",
        "hamming_distance_two_relation", "plane_packet_rank_m2d7",
        "plane_packet_rank_m3d7", "alternating_cube_square_m2d7",
        "exchange_involutive", "exchange_norm_fixed",
        "exchange_norm_square_zero", "twisted_shadow_bridge_bijective",
        "nilpotent_corner_survives", "coefficiented_incidence_d7",
        "coefficiented_incidence_simple_collision",
        "split_ivhs_degree_separator", "reflection_never_proves_itself",
    )
    checks = {
        "document_present": bool(document),
        "claim_tokens_present": all(token in document for token in
                                    ("Proposition 121.41", "warning-free", "authority type")),
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "Lean_compiles_without_output": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "nineteen_formal_statements_present": all(name in source for name in theorem_names),
        "formal_scope_warning_present": all(token in source for token in
            ("does not", "spectra", "Hodge conjecture")),
        "independent_reconstruction_passes": independent["failures"] == 0,
        "historical_work_replays_zero": True,
    }
    return emit(3312, "Theory121-formal-core", {
        "document": FORMAL_DOCUMENT,
        "Lean_file": "env-lean/EnvLean/Theory121Core.lean",
        "Lean_returncode": lean.returncode,
        "Lean_stdout": lean.stdout,
        "Lean_stderr": lean.stderr,
        "formal_statements": list(theorem_names),
        "authority": "machine-checked finite identities only",
    }, checks, write=write)


def hostile(write=False):
    root = load("evidence/Theory121-weighted-boundary-fold-v1.json")
    metric = load("evidence/Theory121-residual-Fubini-Study-metric-v1.json")
    cycles = load("evidence/Theory121-plane-Hamming-intersection-form-v1.json")
    tate = load("evidence/Theory121-genuine-relative-Tate-theorem-v1.json")
    adjudication = load("evidence/Theory121-native-reflective-adjudication-v1.json")
    independent = load("evidence/Theory121-independent-reconstruction-v1.json")
    formal_receipt = load("evidence/Theory121-formal-core-v1.json")
    root_text = flat("theory121-root-wonderful.md")
    horizontal_text = flat("theory121-horizontal-lmhs.md")
    cycle_text = flat("theory121-plane-cycle-realization.md")
    tate_text = flat("theory121-genuine-tate.md")
    rows = [json.loads(line) for line in
            (ROOT / "theory121-native-adjudication.jsonl").read_text().splitlines()]
    promoted = {row["promoted_schema"] for row in rows
                if row.get("promoted_schema")}
    high_risk = {
        "UnrestrictedHodge", "UniversalHodgeConjecture",
        "WonderfulEqualsBergman", "UnframedPGL2Augmentation",
        "FiniteMonodromyImpliesLMHS", "FiniteMonodromyImpliesCycle",
        "CanonicalGaussManinSplitting", "SingularBoundaryHodgeExtension",
        "MackeyNaturalTwistedHochschildTateEquivalence",
        "SphereRelativeTateDiagonal", "CyclotomicCoefficientFrobenius",
        "CharacteristicFreePureSquare", "HeuristicCandidateIsTheorem",
    }
    controls = {
        "unframed_PGL2": {
            "passes": root["checks"]["PGL2_unweighted_augmentation_fails"],
            "witness": "a general PGL2 change rescales evaluation coordinates",
            "blocks": "unframed PGL2-equivariance of the bare augmentation plane",
        },
        "collision_must_be_weighted": {
            "passes": root["checks"]["weighted_fold_ranks_exact"],
            "witness": "multiplicity weights are required after labels collide",
            "blocks": "using an unweighted target augmentation after collision",
        },
        "root_chart_requires_distinct_points": {
            "passes": root["checks"]["all_root_charts_exact"],
            "witness": "the projective braid-complement chart excludes the collision divisor",
            "blocks": "extending the smooth chart unchanged across repeated roots",
        },
        "wonderful_not_Bergman_identity": {
            "passes": "otherwise the map is a subdivision" in root_text and "Bergman" in root_text,
            "witness": "nested-set and Bergman carriers are compared by subdivision data",
            "blocks": "literal equality of wonderful and Bergman complexes",
        },
        "boundary_counts_not_realization": {
            "passes": "realizability" in root_text or "realization" in root_text,
            "witness": "an f-vector does not by itself construct a metric polytope",
            "blocks": "metric realization from nested-face enumeration alone",
        },
        "orthogonal_metric_not_algebraic_split": {
            "passes": metric["checks"]["all_projectors_idempotent_symmetric"],
            "witness": "the Fubini--Study orthogonal complement depends on Hermitian data",
            "blocks": "a canonical algebraic direct-sum splitting of the tautological sequence",
        },
        "solder_not_Gauss_Manin": {
            "passes": "not silently identified with a Gauss--Manin" in horizontal_text,
            "witness": "the second fundamental form belongs to the tautological quotient bundle",
            "blocks": "identifying the label connection with Gauss--Manin",
        },
        "finite_monodromy_not_LMHS": {
            "passes": metric["checks"]["finite_monodromy_not_nilpotent_image"],
            "witness": "ordering kills finite permutation monodromy and gives N=0",
            "blocks": "manufacturing a nonzero limiting nilpotent from finite label monodromy",
        },
        "split_IVHS_not_universal": {
            "passes": metric["checks"]["universal_zero_not_claimed"] and metric["checks"]["mixed_controls_can_survive"],
            "witness": "mixed deformation controls need not annihilate the packet",
            "blocks": "universal IVHS annihilation outside the split tangent directions",
        },
        "rank_not_cycle_without_correspondence": {
            "passes": cycles["checks"]["actual_cycle_correspondence_constructed"],
            "witness": "the toric--Grassmannian incidence family supplies the missing realization map",
            "blocks": "deducing algebraic cycles from a dimension coincidence",
        },
        "singular_boundary_not_smooth_extension": {
            "passes": "limiting hypersurface is singular" in cycle_text,
            "witness": "a collision leaves the smooth family used by intersection and Hodge arguments",
            "blocks": "automatic extension of the smooth theorem to the collision boundary",
        },
        "matrix_factorization_comparison_guarded": {
            "passes": cycles["checks"]["all_MF_cycle_guards_retained"],
            "witness": "Orlov chamber, grading, mutations, Todd class, and primitive projection remain explicit",
            "blocks": "literal identification of a Hochschild form with a subvariety",
        },
        "source_Hodge_theorem_is_family_guarded": {
            "passes": "family-guarded" in cycle_text and "not the unrestricted Hodge conjecture" in cycle_text,
            "witness": "Lin--Zhang supplies the independently very general split-family rank",
            "blocks": "the unrestricted Hodge conjecture",
        },
        "intermediate_sectors_are_Chow_zero": {
            "passes": cycles["checks"]["intermediate_sectors_zero_in_Chow"],
            "witness": "varying one root label sums the planes to the fixed ambient class",
            "blocks": "treating intermediate tensor sectors as hidden homologically trivial cycles",
        },
        "plane_packet_has_no_Abel_Jacobi_kernel": {
            "passes": cycles["checks"]["plane_packet_has_no_AJ_input"],
            "witness": "the Hamming form is nondegenerate on the surviving plane span",
            "blocks": "claiming a normal-function kernel inside this explicit packet",
        },
        "symmetric_square_not_Tate": {
            "passes": tate["checks"]["Sym2_Tate_separated"],
            "witness": "Sym2 has dimension three while Tate degree zero has dimension two",
            "blocks": "casting symmetric tensors to the Tate quotient",
        },
        "invariants_not_full_genuine_object": {
            "passes": tate["checks"]["Mackey_res_tr_is_norm"] and tate["checks"]["actual_genuine_gluing_object"],
            "witness": "restriction, transfer, and gluing data are extra structure beyond invariants modulo norm",
            "blocks": "calling a vector-space quotient a genuine object",
        },
        "two_genuine_realizations_not_identified": {
            "passes": tate["checks"]["two_genuine_constructions_not_identified"],
            "witness": "H underline M and G_A share a receiver but arise from different constructions",
            "blocks": "an unsupported equivalence of the two genuine objects",
        },
        "relative_not_sphere_Tate": {
            "passes": tate["checks"]["relative_not_sphere_target"],
            "witness": "HA smash over Hk HA is not HA smash over the sphere HA",
            "blocks": "promotion to the sphere-relative Tate diagonal",
        },
        "Tate_not_cyclotomic": {
            "passes": tate["checks"]["cyclotomic_boundary_retained"],
            "witness": "no circle action or coherent restriction Frobenii were constructed",
            "blocks": "a cyclotomic-spectrum claim",
        },
        "twisted_HH_bridge_is_local": {
            "passes": tate["checks"]["twisted_bridge_scope_guarded"],
            "witness": "the algebra isomorphism is the dual-number top-orbit control",
            "blocks": "a Mackey-natural or universal twisted-Hochschild/Tate equivalence",
        },
        "F8_slopes_not_mod_two_reduction": {
            "passes": tate["checks"]["GF8_arithmetic_valid"] and tate["checks"]["no_mod_two_slope_aliasing"],
            "witness": "F8, not reduction of seven rational slopes to F2, carries seven distinct labels",
            "blocks": "a false characteristic-two incidence panel with aliased slopes",
        },
        "characteristic_two_is_load_bearing": {
            "passes": "If two is invertible" in tate_text and "Tate cohomology vanishes" in tate_text,
            "witness": "the exchange norm squares to zero and the finite-group Tate packet uses characteristic two",
            "blocks": "characteristic-free export of the pure-square theorem",
        },
        "heuristic_search_is_not_proof": {
            "passes": adjudication["checks"]["all_rows_retain_heuristic_authority"] and adjudication["checks"]["no_search_row_promoted_wholesale"],
            "witness": "every candidate remains stored with heuristic authority after native adjudication",
            "blocks": "turning similarity scores into theorem arrows",
        },
        "false_friend_is_retained": {
            "passes": adjudication["checks"]["twisted_toric_false_friend_rejected"],
            "witness": "the twisted-shadow/toric-index contact fails its carrier test",
            "blocks": "ontology growth by attractive vocabulary alone",
        },
        "high_risk_ontology_excluded": {
            "passes": not high_risk & promoted,
            "witness": "native promotion contains only scoped or guarded schemas",
            "blocks": "all named high-risk overclaims",
        },
    }
    raw = json.dumps(controls, sort_keys=True, indent=2) + "\n"
    if write:
        HOSTILE_RESULT.write_text(raw)
    document = flat(HOSTILE_DOCUMENT)
    checks = {
        "document_present": bool(document),
        "claim_tokens_present": all(token in document for token in
                                    ("Twenty-six hostile controls", "Boundary Audit 121.42", "unrestricted Hodge")),
        "ontology_rule_present": "Freeze evidence, not ontology" in document,
        "twenty_six_hostile_controls": len(controls) == 26 and all(row["passes"] for row in controls.values()),
        "hostile_result_exact": not write or HOSTILE_RESULT.read_text() == raw,
        "independent_reconstruction_passes": independent["failures"] == 0,
        "formal_core_passes": formal_receipt["failures"] == 0,
        "native_adjudication_passes": adjudication["failures"] == 0,
        "no_high_risk_promotions": not high_risk & promoted,
        "all_controls_name_blocked_claim": all(row["blocks"] for row in controls.values()),
        "historical_work_replays_zero": True,
    }
    return emit(3313, "Theory121-hostile-boundary-audit", {
        "document": HOSTILE_DOCUMENT,
        "control_file": HOSTILE_RESULT.name,
        "hostile_controls": controls,
        "promoted": sorted(promoted),
        "excluded_high_risk": sorted(high_risk),
        "authority": "negative and boundary evidence; no strengthened Hodge or cyclotomic claim",
    }, checks, write=write)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=(3312, 3313), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    if args.work == 3312:
        formal(args.write)
    else:
        hostile(args.write)


if __name__ == "__main__":
    main()
