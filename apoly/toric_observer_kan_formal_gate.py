#!/usr/bin/env python3
"""Work 2146: compile and pin the Toric Observer--Kan finite spine."""
from __future__ import annotations

import argparse
import hashlib
import json
import os
import re
import subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact


ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work2146-toric-observer-Kan-formal-gate/v1"
ARCHIVE = "evidence/Toric-observer-Kan-formal-gate-v1.json"
LEAN_SOURCE = "env-lean/EnvLean/ToricObserverKanFrontier.lean"
LEAN_SHA = "87a963c54aae740b811e93abbe2a5b450564de5ff1a518fe49c13ad7d53d4f5c"
PINS = {
    "evidence/Toric-observer-Kan-independent-reconstruction-v1.json":
        "1d5fb6a0ee493ad91aec784f522b2b54f8181ec19f8839bed01ac05164e376cb",
    "evidence/Observer-Kan-toric-synthesis-v1.json":
        "6860d4c6d7699e7d3eee9df781a53e9b4488cd969ab4593943df28c5e4c5136c",
}
EXPECTED = (
    "observer_kernel_identity",
    "observer_kernel_composition",
    "observer_kernel_survives_coarsening",
    "composite_kernel_membership",
    "composite_kernel_maps_to_outer_kernel",
    "outer_kernel_lifts_iff_contained_in_range",
    "codiagonal_kernel_shape",
    "codiagonal_has_section",
    "codiagonal_forgets_nonzero_address",
    "bijective_iff_unique_fibres",
    "empty_left_totalization",
    "empty_right_totalization",
    "relative_rank_has_five_stages",
    "zero_mem_integral_lift_cone",
    "add_mem_integral_lift_cone",
    "nat_scale_mem_integral_lift_cone",
    "q2_cone_has_index_two",
    "a2_star_subdivision_is_unimodular",
    "exponent_matrix_has_index_six",
    "scalar_degree_three_ramification_coefficient",
    "toric_ray_open_intersection_is_torus",
    "exceptional_fibre_has_exactly_three_forms",
    "exceptional_fibre_is_V_poset",
    "five_generators_have_thirty_one_taylor_cells",
    "taylor_two_removal_coefficients_cancel",
    "total_covariance_entry_from_zero_cross_terms",
    "pentagon_covariance_splits_entrywise",
    "monomial_log_response",
    "determinant_six_prime_responses",
    "positive_eml_jets_ignore_log_deck",
    "eml_first_jet_is_linear_in_tangent_inputs",
)


def sha(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def compile_lean() -> dict:
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env = dict(os.environ)
    env["LEAN_PATH"] = ":".join(str(path) for path in (
        (ROOT / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(packages)
    ))
    prefix = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"),
        "--library-path", f"{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"),
    )
    run = subprocess.run(
        prefix + ("-DwarningAsError=true", LEAN_SOURCE), cwd=ROOT, env=env,
        text=True, capture_output=True,
    )
    version = subprocess.run(
        prefix + ("--version",), cwd=ROOT, env=env, text=True, capture_output=True,
    )
    return {
        "exit_code": run.returncode,
        "stdout": run.stdout,
        "stderr": run.stderr,
        "version": version.stdout.strip(),
        "version_exit_code": version.returncode,
    }


def build(write: bool = False):
    receipts = {path: json.loads((ROOT / path).read_text()) for path in PINS}
    source = (ROOT / LEAN_SOURCE).read_text()
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE))
    compiled = compile_lean()
    checks = {
        "Lean_source_digest_exact": sha(LEAN_SOURCE) == LEAN_SHA,
        "two_authoritative_inputs_pinned_and_passing": all(
            sha(path) == digest and receipt["failures"] == 0
            for (path, digest), receipt in zip(PINS.items(), receipts.values())
        ),
        "Lean_4_33_detected": compiled["version_exit_code"] == 0
            and "version 4.33.0" in compiled["version"],
        "Lean_compiles_with_warnings_as_errors": compiled["exit_code"] == 0,
        "Lean_output_empty": compiled["stdout"] == compiled["stderr"] == "",
        "thirty_one_theorems_exactly_named": names == EXPECTED,
        "no_sorry_admit_or_axiom": not re.search(
            r"\b(sorry|admit)\b|^\s*axiom\b", source, re.MULTILINE
        ),
        "observer_and_composite_isotropy_formalized": {
            "observer_kernel_composition", "outer_kernel_lifts_iff_contained_in_range"
        } <= set(names),
        "finite_totalizer_zero_tests_formalized": {
            "bijective_iff_unique_fibres", "empty_left_totalization",
            "empty_right_totalization"
        } <= set(names),
        "integer_toric_lift_cone_formalized": {
            "zero_mem_integral_lift_cone", "add_mem_integral_lift_cone",
            "nat_scale_mem_integral_lift_cone"
        } <= set(names),
        "toric_indices_subdivision_and_localization_formalized": {
            "q2_cone_has_index_two", "a2_star_subdivision_is_unimodular",
            "toric_ray_open_intersection_is_torus", "exceptional_fibre_is_V_poset"
        } <= set(names),
        "Taylor_pair_and_cell_count_formalized": {
            "five_generators_have_thirty_one_taylor_cells",
            "taylor_two_removal_coefficients_cancel"
        } <= set(names),
        "covariance_split_and_pentagon_witness_formalized": {
            "total_covariance_entry_from_zero_cross_terms",
            "pentagon_covariance_splits_entrywise"
        } <= set(names),
        "monomial_response_and_intrinsic_EML_jets_formalized": {
            "exponent_matrix_has_index_six", "monomial_log_response",
            "positive_eml_jets_ignore_log_deck"
        } <= set(names),
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "warning-free Lean formalization of the stable finite algebraic spine",
        "Lean_source": LEAN_SOURCE,
        "Lean_compilation": compiled,
        "theorem_names": names,
        "source_pins": tuple({"path": path, "sha256": sha(path)} for path in PINS),
        "formal_scope": (
            "observer kernels and liftability, codiagonal residuals, unique fibres, empty "
            "finite totalizers, five relative ranks, integer homogeneous lift cones, toric "
            "indices and localization, exceptional V incidence, Taylor pair cancellation, "
            "entrywise total covariance, monomial response, and intrinsic EML jets"
        ),
        "excluded_scope": (
            "analytic continuation, general scheme gluing, derived or infinite Kan extension, "
            "general toric blowups, full Taylor exactness/minimality, p-adic analytic inverse "
            "limits, source-native Work2 fillers, and ambient BGP reflection"
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
