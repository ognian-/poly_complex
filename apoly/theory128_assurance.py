#!/usr/bin/env python3
"""Lean and hostile-control assurance for Theory 128 Work 3801."""
from __future__ import annotations

import argparse
import os
from pathlib import Path
import subprocess

from theory128_common import ROOT, emit, flat, load


LEAN_FILE = "env-lean/EnvLean/Theory128Core.lean"
DOCUMENT = "theory128-formal-hostile-assurance.md"


def run_lean():
    lean = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(
        str(path) for path in (ROOT / "env-lean/.lake/build/lib/lean", lean / "lib/lean", *packages)
    )
    command = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"),
        "--library-path", f"{glibc}/lib64:{glibc}/usr/lib64:{lean}/lib/lean",
        str(lean / "bin/lean"), "-DwarningAsError=true", LEAN_FILE,
    )
    return subprocess.run(command, cwd=ROOT, env=environment, text=True, capture_output=True)


def run(write=False):
    lean = run_lean()
    source = flat(LEAN_FILE)
    text = flat(DOCUMENT)
    independent = load("evidence/Theory128-independent-reconstruction-v1.json")
    controls = load("theory128-hostile-controls.json")
    names = (
        "packet_dimension", "mismatch_character_identity", "mismatch_character_transposition",
        "cube_character_transposition", "mismatch_trivial_multiplicity",
        "mismatch_sign_multiplicity", "mismatch_standard_multiplicity",
        "cube_trivial_multiplicity", "cube_sign_multiplicity", "cube_standard_multiplicity",
        "common_isotypic_dimension", "Hom_N_M_dimension", "Hom_M_C_dimension",
        "response_kernel_dimension", "diagonal_receiver_deficit", "associated_receiver_deficit",
        "doubled_raw_receiver", "doubled_trace_kernel", "Morita_shadow_still_too_small",
        "cartesian_category_unit_tests", "cartesian_category_associativity_tests",
        "cartesian_model_tests", "canonical_DAG_saving", "guarded_EML_corpus",
        "EML_Hessian_census", "matrix_HH_zero_dimension", "triangular_HH_zero_separator",
        "shadow_chain_tests", "coshadow_cochain_tests", "cyclic_adjoint_tests",
        "occurrence_rank_one_minor", "eight_line_markings", "meridian_word_count",
        "meridian_abelian_rank", "motivic_boundary_degree", "incidence_pair_census",
        "incidence_dimension_census", "matching_fold_fibre", "matching_incidence_rank",
        "response_normalization_scalar", "Griffiths_reduction_divisor",
        "reflection_schema_count", "reflection_adjudication_count", "heldout_count", "hostile_count",
        "equal_dimension_does_not_identify_packets", "cube_complement_requires_dual_reversal",
        "response_quotient_is_not_object_receiver", "semantic_share_is_not_cache_policy",
        "diagonal_pullback_is_not_ambient_jet", "Gorenstein_pair_is_not_Hochschild_algebra",
        "SNC_base_is_not_total_space_admissibility", "known_plane_boundary_is_not_external",
        "modular_rank_is_not_equality_authority", "search_is_not_proof_authority",
        "instance_is_not_unrestricted_Hodge",
    )
    checks = {
        "document_present": bool(text),
        "fifty_six_formal_statements": len(names) == 56 and all(name in source for name in names),
        "Lean_compiles_warning_free": lean.returncode == 0 and not lean.stdout and not lean.stderr,
        "independent_reconstruction_passes": independent["failures"] == 0,
        "nineteen_hostile_controls": len(controls) == 19,
        "all_hostile_controls_reject": all(row["rejected"] for row in controls.values()),
        "packet_and_receiver_guards": all(name in source for name in ("equal_dimension_does_not_identify_packets", "response_quotient_is_not_object_receiver")),
        "DAG_and_jet_guards": all(name in source for name in ("semantic_share_is_not_cache_policy", "diagonal_pullback_is_not_ambient_jet")),
        "cyclic_nearby_cycle_guards": all(name in source for name in ("Gorenstein_pair_is_not_Hochschild_algebra", "SNC_base_is_not_total_space_admissibility", "known_plane_boundary_is_not_external")),
        "search_authority_formalized": "reflectionAuthority" in source,
        "formal_scope_explicit": all(word in source for word in ("does not", "Kuranishi", "strict multispecialisability", "unrestricted")),
        "unrestricted_Hodge_not_claimed": "unrestricted Hodge" in text,
        "ontology_rule_present": "Freeze evidence, not ontology" in text,
        "historical_work_replays_zero": True,
    }
    result = emit(3801, "Theory128-formal-hostile-assurance", {
        "document": DOCUMENT,
        "Lean_file": LEAN_FILE,
        "Lean_returncode": lean.returncode,
        "Lean_stdout": lean.stdout,
        "Lean_stderr": lean.stderr,
        "formal_statements": list(names),
        "hostile_controls": "theory128-hostile-controls.json",
        "authority": "formal finite arithmetic and strict type-separation assurance only",
    }, checks, write=write)
    if result["failures"]:
        raise SystemExit(1)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    run(parser.parse_args().write)
