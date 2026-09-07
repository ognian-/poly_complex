"""Work 1820: compile and audit the Krasner residual-geometry Lean spine."""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1820-Krasner-residual-formal-spine/v1"
ARCHIVE = "evidence/Krasner-residual-formal-spine-v1.json"
LEAN_SOURCE = "env-lean/EnvLean/KrasnerResidualGeometry.lean"
ROOT = Path(__file__).resolve().parents[1]

PINS = (
    (LEAN_SOURCE, "52415c54d323f210d81774641309075c38f0199b4a58b74190977691aeb79e9a"),
    ("evidence/Krasner-residual-cleanroom-v1.json", "58814f1e547036f3ea7b5b6ef5a6a87d4b41ef673d7aa671d7753d93c0c54eb2"),
    ("evidence/valued-reflective-gate-review-v1.json", "ade17acd2e2dcdcb7a23569870d97f87bafab67d7bf9a978345bbedbe9dfebaf"),
    ("evidence/Krasner-reflective-rule-complex-v1.json", "2553e618684b66260dbb1841d39492f7a014f7a3cbf3a513c0a05b4c4cee0371"),
    ("evidence/Krasner-residual-blind-heldout-v1.json", "13bf7a84980ab55bc0fe14e800e4114732354ce12071facbc55cfb7c3c44606a"),
)

EXPECTED = (
    "sourceOperation_is_pushWitness",
    "pushBinary_comp_forward",
    "pushBinary_comp_backward",
    "pushBinary_nested_iff",
    "signHyperaddition_commutative",
    "signHyperaddition_associative",
    "selectedQuotientSum_notAssociative",
    "associativeSource_refinesBoth",
    "F7_minusOne_notSquare",
    "exactPlueckerCircuit",
    "negativeDiscriminantControl",
    "collisionResidues_sameCharacteristicData",
    "collisionProjectors_distinct",
    "diagonalProjector_idempotent",
    "offDiagonalProjector_idempotent",
    "BGP_parameterShift_preservesMoment",
    "BGP_parameterShift_isInvolutive",
    "noFixedParameterAbsorbsEveryShift",
    "nine_eq_thirtySix_mod27",
    "nine_ne_thirtySix_mod81",
    "one_ne_ten_mod27",
    "diagonalPrecisionBudget_example",
    "heuristic_notPromotable",
    "incidenceShell_notCommonSource",
)

GROUPS = {
    "relational-descent": EXPECTED[0:4],
    "hyperaddition-and-selector-obstruction": EXPECTED[4:7],
    "common-refinement": EXPECTED[7:8],
    "polynomial-and-matroid-controls": EXPECTED[8:11],
    "collision-block": EXPECTED[11:15],
    "BGP-parameter-connection": EXPECTED[15:18],
    "valued-precision": EXPECTED[18:22],
    "search-authority": EXPECTED[22:24],
}


def sha256(path: str) -> str:
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def lean_invocation() -> tuple[tuple[str, ...], dict[str, str]]:
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in (
        (ROOT / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(package_paths)
    ))
    prefix = (
        str(glibc_root / "lib64/ld-linux-x86-64.so.2"),
        "--library-path",
        f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"),
    )
    environment = dict(os.environ)
    environment["LEAN_PATH"] = search_path
    return prefix, environment


def compile_lean() -> dict[str, object]:
    prefix, environment = lean_invocation()
    command = prefix + ("-DwarningAsError=true", LEAN_SOURCE)
    result = subprocess.run(
        command, cwd=ROOT, env=environment, text=True, capture_output=True, check=False
    )
    version = subprocess.run(
        prefix + ("--version",), cwd=ROOT, env=environment,
        text=True, capture_output=True, check=False,
    )
    return {
        "command_tail": command[-2:],
        "exit_code": result.returncode,
        "stdout": result.stdout,
        "stderr": result.stderr,
        "version_exit_code": version.returncode,
        "version": version.stdout.strip(),
    }


def build(write: bool = False):
    pins = tuple({
        "path": path,
        "expected": expected,
        "actual": sha256(path),
        "exact": sha256(path) == expected,
    } for path, expected in PINS)
    source = (ROOT / LEAN_SOURCE).read_text()
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, flags=re.MULTILINE))
    groups = tuple({
        "group": group,
        "theorems": theorems,
        "all_present": all(name in names for name in theorems),
    } for group, theorems in GROUPS.items())
    compilation = compile_lean()
    checks = {
        "five_inputs_exactly_pinned": len(pins) == 5 and all(row["exact"] for row in pins),
        "Lean_4_33_detected": compilation["version_exit_code"] == 0 and "version 4.33.0" in compilation["version"],
        "Lean_compiles_with_warnings_as_errors": compilation["exit_code"] == 0,
        "Lean_stdout_empty": compilation["stdout"] == "",
        "Lean_stderr_empty": compilation["stderr"] == "",
        "twenty_four_named_theorems": len(names) == 24,
        "theorem_sequence_exact": names == EXPECTED,
        "eight_formal_groups": len(groups) == 8 and all(row["all_present"] for row in groups),
        "nested_relational_descent_formal": "pushBinary_nested_iff" in names,
        "hyperassociativity_and_selector_failure_both_formal": {
            "signHyperaddition_associative", "selectedQuotientSum_notAssociative"
        }.issubset(names),
        "common_source_retains_both_histories": "associativeSource_refinesBoth" in names,
        "hyperroot_nonlift_control_formal": "F7_minusOne_notSquare" in names,
        "collision_frame_loss_formal": {
            "collisionResidues_sameCharacteristicData", "collisionProjectors_distinct"
        }.issubset(names),
        "moving_BGP_parameter_formal_without_fixed_covariance": {
            "BGP_parameterShift_preservesMoment", "noFixedParameterAbsorbsEveryShift"
        }.issubset(names),
        "finite_precision_boundary_formal": {
            "nine_eq_thirtySix_mod27", "nine_ne_thirtySix_mod81"
        }.issubset(names),
        "search_nonpromotion_formal": "heuristic_notPromotable" in names,
        "unfilled_shell_distinguished_formally": "incidenceShell_notCommonSource" in names,
        "no_sorry": not re.search(r"\bsorry\b", source),
        "no_axiom_declaration": not re.search(r"^\s*axiom\b", source, flags=re.MULTILINE),
        "no_admit": not re.search(r"\badmit\b", source),
        "deep_analytic_or_topological_result_not_claimed": not re.search(
            r"theorem\s+(Bing|Edwards|Cannon|Quinn|Berkovich|Perfectoid|Loewner)", source
        ),
        "search_completeness_not_claimed": "globalComplete" not in source,
        "historical_work_replays_zero": True,
    }
    body = {
        "source_pins": pins,
        "Lean_compilation": compilation,
        "theorem_names": names,
        "theorem_groups": groups,
        "formal_scope": (
            "relational quotient descent, finite hyperaddition, selector obstruction, "
            "common-source coherence, finite polynomial/matroid controls, collision "
            "projectors, BGP parameter transport, finite precision, and search authority"
        ),
        "excluded_scope": (
            "imported Berkovich/perfectoid comparison, analytic functional-calculus "
            "Lyapunov theorems, Bing shrinking, inverse-limit realization, and search completeness"
        ),
        "historical_work_replays": 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
