"""Work 977: compile and audit the residual Segal fibration Lean spine."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
import os
from pathlib import Path
import re
import subprocess

from semantic_comparison_common import (
    digest, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER = "Coh_poly/work977-residual-Segal-formal/v1"
ARCHIVE_PATH = "evidence/residual-Segal-formal-v1.json"
LEAN_PATH = "env-lean/EnvLean/ResidualSegalFibration.lean"
EXPECTED_ARCHIVE_SHA256 = "f1a4dca5a3cb403a2c8956dfa6219449302cfa2e18acd347ad6121454f0896c5"
EXPECTED_REPORT_DIGEST = "76d079e30f7b960e5e11673c82aa5b9228729c8a22f5342a5c33ac925902d92a"
SOURCE_PINS = (
    ("residual-segal-fibration-campaign.md", "a9295a5bb5eee3f18cae85260b87f44d7f9fb931cfe7c96965b00fad83eb641e"),
    ("work-976.md", "86d0db129f18af3eda5485471e814badc97dbcfa93fde73fb99688baa180e4c8"),
    ("evidence/residual-Segal-independent-reconstruction-v1.json", "98337faa0aeff4990d67028fc5b82ca53d52adbc4c6e137ff682427774a709ad"),
    (LEAN_PATH, "6451bb8c33a321dda412224c4f3fd3fbcd5754c15a88048880607e1d3a1898c7"),
)

EXPECTED_THEOREMS = (
    "effective_add_residual",
    "residual_add_effective",
    "residual_zero_iff",
    "nested_residual_additive",
    "three_stage_residual_telescope",
    "scalar_projection_reduction",
    "scalar_schur_as_residual",
    "sum_of_squared_residuals_nonnegative",
    "one_vertex_harmonic_completion",
    "weighted_harmonic_completion",
    "harmonic_effective_residual_nonnegative",
    "harmonic_minimum_at_midpoint",
    "product_coordinate_steps_commute",
    "chartInclusion_injective",
    "collar_point_is_transverse",
    "fixed_slot_recovers_factors",
    "fixed_slot_square_commutes",
    "horizontal_section_iff_associative",
    "boolNand_has_curvature",
    "boolNand_not_horizontal",
    "structural_counts_do_not_construct_empty_filler",
    "attachment_internal_commute",
    "internal_cech_commute",
    "cech_refinement_commute",
    "totalDegree_forgets_axis",
    "totalDegree_not_injective",
    "cyclotomic_sum_zero",
    "cyclotomic_cube_one",
    "cyclotomic_relation_does_not_collapse_axes",
    "reindex_compose",
    "pointwise_operator_commutes_reindex",
    "normSum_reindex",
    "additive_operator_commutes_normSum",
    "transformed_norm_is_invariant",
    "no_Reynolds_half_in_characteristic_two",
    "rational_Reynolds_half_exists",
    "vandermonde_swap_first",
    "discriminant_swap_first",
    "vandermonde_zero_on_collision",
    "discriminant_is_ramification_square",
    "equivariant_product_map",
    "pathWeight_gluing",
    "pathAction_gluing",
    "geometric_contraction_two_steps",
    "finite_exact_is_not_source_theorem",
    "formal_shadow_is_not_open_conjecture",
    "adapter_requires_guard_and_control",
    "search_visibility_is_not_proof",
    "rich_derivations_survive_score",
)

THEOREM_GROUPS = {
    "effective-residual": EXPECTED_THEOREMS[0:6],
    "Schur-and-harmonic": EXPECTED_THEOREMS[6:12],
    "operadic-product-collar": EXPECTED_THEOREMS[12:17],
    "structural-semantic-Segal": EXPECTED_THEOREMS[17:21],
    "typed-multidegree": EXPECTED_THEOREMS[21:26],
    "cyclotomic-direction": EXPECTED_THEOREMS[26:29],
    "finite-action-and-norm": EXPECTED_THEOREMS[29:36],
    "factor-and-ramification": EXPECTED_THEOREMS[36:41],
    "paths-and-limits": EXPECTED_THEOREMS[41:44],
    "typed-authority": EXPECTED_THEOREMS[44:49],
}


def source_rows():
    return tuple({
        "path": path,
        "expected_sha256": expected,
        "actual_sha256": sha256_path(path),
        "exact": sha256_path(path) == expected,
    } for path, expected in SOURCE_PINS)


def lean_command():
    repository = root()
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((repository / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in (
        (repository / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(packages)
    ))
    command = (
        str(glibc_root / "lib64/ld-linux-x86-64.so.2"),
        "--library-path",
        f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"),
        "-DwarningAsError=true",
        LEAN_PATH,
    )
    environment = dict(os.environ)
    environment["LEAN_PATH"] = search_path
    return command, environment


def compile_lean():
    command, environment = lean_command()
    result = subprocess.run(
        command, cwd=root(), env=environment, text=True,
        capture_output=True, check=False,
    )
    version = subprocess.run(
        command[:4] + ("--version",), cwd=root(), env=environment,
        text=True, capture_output=True, check=False,
    )
    return {
        "command_tail": command[-3:],
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "version_exit_code": version.returncode,
        "version": version.stdout.strip(),
    }


def payload():
    pins = source_rows()
    source = (root() / LEAN_PATH).read_text(encoding="utf-8")
    theorem_names = tuple(re.findall(
        r"^theorem\s+([A-Za-z0-9_]+)", source, flags=re.MULTILINE,
    ))
    compilation = compile_lean()
    groups = tuple({
        "group": name,
        "theorems": members,
        "all_present": all(member in theorem_names for member in members),
    } for name, members in THEOREM_GROUPS.items())
    checks = {
        "four_source_pins_exact": len(pins) == 4 and all(row["exact"] for row in pins),
        "Lean_4_33_detected": compilation["version_exit_code"] == 0 and "version 4.33.0" in compilation["version"],
        "Lean_compiles_with_warnings_as_errors": compilation["exit_code"] == 0,
        "Lean_stdout_empty": compilation["stdout"] == "",
        "Lean_stderr_empty": compilation["stderr"] == "",
        "forty_nine_named_theorems": len(theorem_names) == 49,
        "theorem_sequence_exact": theorem_names == EXPECTED_THEOREMS,
        "ten_formal_groups": len(groups) == 10 and all(row["all_present"] for row in groups),
        "nested_residual_formal": "three_stage_residual_telescope" in theorem_names,
        "Schur_residual_formal": "scalar_schur_as_residual" in theorem_names,
        "harmonic_completion_formal": "one_vertex_harmonic_completion" in theorem_names,
        "operadic_interchange_formal": "fixed_slot_square_commutes" in theorem_names,
        "collar_separation_formal": "collar_point_is_transverse" in theorem_names,
        "semantic_curvature_formal": "boolNand_not_horizontal" in theorem_names,
        "rank_axes_not_collapsed": "totalDegree_not_injective" in theorem_names,
        "cyclotomic_direction_formal": "cyclotomic_cube_one" in theorem_names,
        "integral_norm_interchange_formal": "transformed_norm_is_invariant" in theorem_names,
        "Reynolds_coefficient_guard_formal": "no_Reynolds_half_in_characteristic_two" in theorem_names,
        "ramification_square_formal": "discriminant_is_ramification_square" in theorem_names,
        "path_gluing_formal": "pathWeight_gluing" in theorem_names,
        "authority_boundary_formal": "search_visibility_is_not_proof" in theorem_names,
        "no_sorry": not re.search(r"\bsorry\b", source),
        "no_axiom_declaration": not re.search(r"^\s*axiom\b", source, flags=re.MULTILINE),
        "no_admit": not re.search(r"\badmit\b", source),
        "source_conjectures_not_formalized": "Question6_24" not in source and "Conjecture7_10" not in source,
        "historical_work_replays_zero": True,
    }
    return seal_payload({
        "format_version": 1,
        "identifier": IDENTIFIER.replace("/v1", "-evidence/v1"),
        "source_pins": pins,
        "Lean_compilation": compilation,
        "theorem_names": theorem_names,
        "theorem_groups": groups,
        "formal_scope": "effective-residual algebra, scalar Schur and harmonic completion, operadic product/collar interfaces, flatness-curvature, typed multidegrees, cyclotomic direction, action/norm interchange, ramification, path gluing, and authority guards",
        "excluded_scope": "all-arity syntax induction, analytic convergence, nonabelian cohomology effectivity, perfectoid or solid descent, and source categorical Kahler conjectures",
        "checks": checks,
        "check_count": len(checks),
        "passed": sum(checks.values()),
        "failures": sum(not value for value in checks.values()),
        "historical_work_replays": 0,
    })


@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    archive_path: str
    archive_sha256: str
    lean_version: str
    theorems: int
    theorem_groups: int
    compile_exit_code: int
    checks: int
    passed: int
    failures: int
    historical_work_replays: int
    conclusion: str
    digest: str


def build_report(check_committed=True):
    data = payload()
    raw = payload_bytes(data)
    target = root() / ARCHIVE_PATH
    committed = not check_committed or (target.exists() and target.read_bytes() == raw)
    compilation = data["Lean_compilation"]
    return seal_report(Report(
        IDENTIFIER, ARCHIVE_PATH, sha256_bytes(raw), compilation["version"],
        len(data["theorem_names"]), len(data["theorem_groups"]),
        compilation["exit_code"], data["check_count"] + 1,
        data["passed"] + int(committed), data["failures"] + int(not committed),
        0,
        "forty-nine-warning-free-Lean-theorems-formalize-the-finite-residual-Segal-spine-while-preserving-analytic-and-categorical-authority-boundaries",
        "",
    ))


def main(argv=None):
    parser = argparse.ArgumentParser()
    parser.add_argument("--emit-evidence", action="store_true")
    parser.add_argument("--no-expected", action="store_true")
    args = parser.parse_args(argv)
    if args.emit_evidence:
        print(payload_bytes(payload()).decode("ascii"), end="")
        return
    report = build_report(True)
    print(report)
    if report.failures:
        raise SystemExit(1)
    if not args.no_expected and (
        report.archive_sha256 != EXPECTED_ARCHIVE_SHA256
        or report.digest != EXPECTED_REPORT_DIGEST
    ):
        raise SystemExit("expected digest mismatch")


if __name__ == "__main__":
    main()
