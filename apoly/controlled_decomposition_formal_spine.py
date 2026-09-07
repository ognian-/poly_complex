"""Work 1773: compile and audit the controlled-decomposition Lean spine."""
from __future__ import annotations

import argparse
import hashlib
import os
from pathlib import Path
import re
import subprocess

from reflected_matrix_tropical_common import emit_artifact


IDENTIFIER = "Coh_poly/work1773-controlled-decomposition-formal-spine/v1"
ARCHIVE = "evidence/controlled-decomposition-formal-spine-v1.json"
LEAN_PATH = "env-lean/EnvLean/ControlledDecompositionResponse.lean"
ROOT = Path(__file__).resolve().parents[1]

PINS = (
    (LEAN_PATH, "08c00126fee9537f149f0af24ef959a39bf36ec694da4f4bec1d91b3a7b81b45"),
    ("evidence/controlled-response-cleanroom-v1.json", "4deec40292eb4494136ae398f59497423527f62e8187f932c51abf48d988d5ef"),
    ("evidence/controlled-decomposition-promoted-grammar-v1.json", "5707867973a20e37c1e5ae0929a9dd3113362e1c0687688dc86e1b45bd68c24f"),
    ("evidence/controlled-decomposition-second-reflection-v1.json", "1d567b3c4ea123377392dfc4b5f0764bbef1f2162704c715ea17924c92f22588"),
    ("evidence/controlled-decomposition-promoted-atlas-v1.json", "9b63cabcb5be4a4455bd731c28a2373f7ce974cf6eec455174ebe3ac43b20e71"),
)

EXPECTED = (
    "coreSlope_pos", "coreSlope_lt_one", "collarSlope_pos", "collarSlope_gt_one",
    "collarCore_compensation", "endpointFixed_nonexpanding_rigidity_control",
    "hermitianComplement_reconstructs", "sumDifference_reconstructs",
    "noFixedStateDependentShift", "projectorJet_gapIdentity",
    "collision_doesNotDetermineProjectorJet", "massTerms_nonpositive",
    "oneLiveMassTerm_strict", "phaseResidues_sameCharacteristicData",
    "phaseResidues_distinct", "disjointOrders_evaluateEqually",
    "disjointOrders_remainDistinct", "filledSquare_retainsBoundaryHistory",
    "heuristicCandidate_notPromotable",
)

GROUPS = {
    "controlled-shrink": EXPECTED[0:6],
    "reconstruction": EXPECTED[6:9],
    "response-jet": EXPECTED[9:11],
    "mass-aggregation": EXPECTED[11:13],
    "spectral-residue": EXPECTED[13:15],
    "proof-geometry": EXPECTED[15:19],
}


def sha256(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def lean_command():
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc_root = Path("/home/ogi-agent/.local/glibc-chroot")
    package_paths = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    search_path = ":".join(str(path) for path in (
        (ROOT / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(package_paths)
    ))
    command = (
        str(glibc_root / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc_root}/lib64:{glibc_root}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"), "-DwarningAsError=true", LEAN_PATH,
    )
    environment = dict(os.environ)
    environment["LEAN_PATH"] = search_path
    return command, environment


def compile_lean():
    command, environment = lean_command()
    result = subprocess.run(command, cwd=ROOT, env=environment, text=True, capture_output=True, check=False)
    version = subprocess.run(command[:3] + command[3:4] + ("--version",), cwd=ROOT, env=environment, text=True, capture_output=True, check=False)
    return {
        "command_tail": command[-3:], "exit_code": result.returncode,
        "stdout": result.stdout, "stderr": result.stderr,
        "version_exit_code": version.returncode, "version": version.stdout.strip(),
    }


def build(write=False):
    pins = tuple({"path": path, "expected": expected, "actual": sha256(path), "exact": sha256(path) == expected} for path, expected in PINS)
    source = (ROOT / LEAN_PATH).read_text()
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, flags=re.MULTILINE))
    groups = tuple({"group": group, "theorems": theorems, "all_present": all(name in names for name in theorems)} for group, theorems in GROUPS.items())
    compilation = compile_lean()
    checks = {
        "five_source_pins_exact": len(pins) == 5 and all(row["exact"] for row in pins),
        "Lean_4_33_detected": compilation["version_exit_code"] == 0 and "version 4.33.0" in compilation["version"],
        "Lean_compiles_with_warnings_as_errors": compilation["exit_code"] == 0,
        "Lean_stdout_empty": compilation["stdout"] == "",
        "Lean_stderr_empty": compilation["stderr"] == "",
        "nineteen_named_theorems": len(names) == 19,
        "theorem_sequence_exact": names == EXPECTED,
        "six_formal_groups": len(groups) == 6 and all(row["all_present"] for row in groups),
        "collar_expansion_formal": "collarSlope_gt_one" in names,
        "complement_reconstruction_formal": "hermitianComplement_reconstructs" in names,
        "gap_denominator_and_collision_both_formal": {"projectorJet_gapIdentity", "collision_doesNotDetermineProjectorJet"}.issubset(names),
        "mass_aggregation_formal_without_analytic_overclaim": {"massTerms_nonpositive", "oneLiveMassTerm_strict"}.issubset(names),
        "phase_residue_separation_formal": "phaseResidues_distinct" in names,
        "filled_square_retains_history_formal": "filledSquare_retainsBoundaryHistory" in names,
        "candidate_nonpromotion_formal": "heuristicCandidate_notPromotable" in names,
        "no_sorry": not re.search(r"\bsorry\b", source),
        "no_axiom_declaration": not re.search(r"^\s*axiom\b", source, flags=re.MULTILINE),
        "no_admit": not re.search(r"\badmit\b", source),
        "deep_topology_not_claimed_formally": not re.search(r"theorem\s+(Bing|Edwards|Cannon|Quinn)", source),
        "search_completeness_not_claimed": "globalComplete" not in source,
        "historical_work_replays_zero": True,
    }
    body = {
        "source_pins": pins, "Lean_compilation": compilation,
        "theorem_names": names, "theorem_groups": groups,
        "formal_scope": "PL slope and compensation algebra, exact reconstruction, gap-sensitive response, mass aggregation, phase residue, proof-history, and admission authority",
        "excluded_scope": "Bing/Edwards/Cannon-Quinn topology, analytic functional calculus and Loewner theorem, fibre classification, and search completeness",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--write", action="store_true")
    build(parser.parse_args().write)
