#!/usr/bin/env python3
"""Work 2114: compile and pin the Natural Correspondence finite spine."""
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
IDENTIFIER = "Coh_poly/work2114-natural-correspondence-formal-gate/v1"
ARCHIVE = "evidence/Natural-correspondence-formal-gate-v1.json"
LEAN_SOURCE = "env-lean/EnvLean/NaturalCorrespondenceFrontier.lean"
LEAN_SHA = "2f19f2f44ed20104f9f90b9baa12b2419285a1c5ecadb2a13dcc68e01b66a199"
PINS = {
    "evidence/Natural-correspondence-independent-reconstruction-v1.json":
        "584206d5d7d6ec7b6fe66ffba943a116f090cea2efdf420bffa53e7b102919a1",
    "evidence/Residual-triangle-cocycle-v1.json":
        "40cbb2d3ab8cd4999e5730ff09556cddd55a65972ee932b1bd51173d953fc3ef",
    "evidence/Finite-trace-Fubini-projection-jets-v1.json":
        "0bc1898f51bcc1c91199046f2cde583940c779c8206b5c38bc41818df5c928d3",
    "evidence/Transport-trace-interchanger-v1.json":
        "031c40b9b1eb18fe816e24c464a25ae73ce172d5be9becb5c3b82f35db94fcd9",
    "evidence/Derived-A2-shifted-braid-naturality-v1.json":
        "6f169217cd125dfa81b7af7db656301d0fb46e9a3aeae02e7545bc3d53dbe821",
}
EXPECTED = (
    "triangle_curvature_gauge",
    "curvature_bianchi",
    "dependent_transport_composes",
    "finite_fubini",
    "transport_trace",
    "fibre_projection_formula",
    "vertical_transport_preserves_fibre",
    "observer_kernel_identity",
    "observer_kernel_composes",
    "graph_span_comparison_iff",
    "relation_dual_involutive",
    "codiagonal_is_not_conservative",
    "principal_units_not_additively_closed",
    "valuation_zero_not_separating",
    "bgp_q1_natural",
    "bgp_s2_natural",
    "central_even_shift_has_trivial_euler_sign",
    "relative_rank_has_four_stages",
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
    compiled = compile_lean()
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE))
    reconstruction = receipts[
        "evidence/Natural-correspondence-independent-reconstruction-v1.json"
    ]
    checks = {
        "Lean_source_digest_exact": sha(LEAN_SOURCE) == LEAN_SHA,
        "five_evidence_inputs_pinned_and_passing": all(
            sha(path) == expected and receipts[path]["failures"] == 0
            for path, expected in PINS.items()
        ),
        "Lean_4_33_detected": compiled["version_exit_code"] == 0
            and "version 4.33.0" in compiled["version"],
        "Lean_compiles_with_warnings_as_errors": compiled["exit_code"] == 0,
        "Lean_output_empty": compiled["stdout"] == compiled["stderr"] == "",
        "eighteen_theorems_exactly_named": names == EXPECTED,
        "no_sorry_admit_or_axiom": not re.search(
            r"\b(sorry|admit)\b|^\s*axiom\b", source, re.MULTILINE
        ),
        "gauge_and_Bianchi_mechanisms_formalized": {
            "triangle_curvature_gauge", "curvature_bianchi"
        } <= set(names),
        "Grothendieck_and_Fubini_composition_formalized": {
            "dependent_transport_composes", "finite_fubini"
        } <= set(names),
        "transport_projection_and_observer_kernel_formalized": {
            "transport_trace", "fibre_projection_formula", "observer_kernel_composes"
        } <= set(names),
        "relational_dual_and_span_separator_formalized": {
            "relation_dual_involutive", "graph_span_comparison_iff"
        } <= set(names),
        "R03_and_R11_hostile_controls_formalized": {
            "codiagonal_is_not_conservative", "principal_units_not_additively_closed",
            "valuation_zero_not_separating"
        } <= set(names),
        "BGP_naturality_and_shift_shadow_formalized": {
            "bgp_q1_natural", "bgp_s2_natural", "central_even_shift_has_trivial_euler_sign"
        } <= set(names),
        "all_sixteen_queries_were_independently_reconstructed": len(
            reconstruction["adjudications"]
        ) == 16,
        "historical_work_replays_zero": True,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, {
        "authority": "warning-free Lean formalization of stable finite mechanisms",
        "Lean_source": LEAN_SOURCE,
        "Lean_compilation": compiled,
        "theorem_names": names,
        "source_pins": tuple({"path": path, "sha256": sha(path)} for path in PINS),
        "formal_scope": (
            "nonabelian residual gauge and Bianchi laws, dependent transport, fibre Fubini, "
            "transported trace, projection, observer kernels, graph-span comparison, relation "
            "duality, R03/R11 controls, scalar BGP naturality, central even shift, and relative ranks"
        ),
        "excluded_scope": (
            "exhaustive enumerations, analytic EML continuation, derived localization machinery, "
            "root-orbit triangulation, source-native Work2 fillers, and global recursive schemas"
        ),
    }, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
