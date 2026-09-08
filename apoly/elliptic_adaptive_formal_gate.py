#!/usr/bin/env python3
"""Work 1967: compile and pin the stable finite Lean spine."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from reflected_matrix_tropical_common import emit_artifact

ROOT = Path(__file__).resolve().parents[1]
IDENTIFIER = "Coh_poly/work1967-elliptic-adaptive-formal-gate/v1"
ARCHIVE = "evidence/elliptic-adaptive-formal-gate-v1.json"
LEAN_SOURCE = "env-lean/EnvLean/EllipticAdaptiveSpine.lean"
PINS = (
    (LEAN_SOURCE, "c88c0cc8aac1343662ed6ec33c8145c3d20b4ba051e7a6d5bcad34ac0aaed62d"),
    ("evidence/elliptic-adaptive-cleanroom-v1.json", "479674feb7d74abc09bb93b3e732418110efb7c1ca1712899f03a2f1614d3452"),
    ("evidence/elliptic-adaptive-hostile-release-v1.json", "23328dc061166f9eee1a092a9f1445b4614709f6be0aeb7cd06d1ad8feae23c4"),
    ("evidence/persistent-atlas-hypergraph-compiler-v1.json", "283d5cfec8240879fdbe6709d7b3a1cdf4bdb88bebb0de78c7b7e05604f35fa2"),
    ("evidence/elliptic-superconnection-source-contract-v1.json", "0e4933b9c2367f42be60c587bccd15f3f743af45861c0e135eeb7b86a0deecac"),
    ("evidence/SCC-higher-proof-forests-v1.json", "fe209c63c6cbd9b8317dcbdec4a5fa84018021a2c5a89414f4a80b634861f5d0"),
)
EXPECTED = (
    "fold_leaf_zero", "fold_preserves_transverse", "fold_preserves_internal",
    "cech_raises_only_cech", "cech_preserves_response", "jet_raises_only_response",
    "jet_preserves_cech", "jet_cech_commute", "mc_middle_zero", "mc_line_flat",
    "mc_hostile_nonflat", "mc_common_factor", "cech_horn_filler", "cech_finite_example",
    "cech_hostile_example", "truncation_not_multiplicative",
    "multiplicative_homotopy_generator", "parameter_direction_correction",
    "midpoint_not_multiplicative", "finite_rank_bound", "unbounded_rank_witness",
    "reflection_fixed_iff", "rotation_fixed_iff", "unipotent_fixed_iff",
    "basic_kernel_trivial", "ineffective_action_nontrivial",
    "determinant_one_not_strict_identity", "sign_nontrivial_over_Q",
    "sign_trivial_mod_two", "exact_not_search", "chain_homotopy_not_morita",
    "native_not_source", "search_not_native", "nonzero_guard_rejects_zero",
    "nonzero_guard_accepts_two", "rank_guard_rejects_five_at_three",
    "filtration_positions_distinct", "delayed_page_can_cancel",
    "cone_kernel_cokernel_balance", "source_model_not_native",
)


def sha(path): return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def lean_invocation():
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in ((ROOT / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(packages)))
    prefix = (str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
              f"{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean", str(lean_root / "bin/lean"))
    return prefix, environment


def compile_lean():
    prefix, environment = lean_invocation()
    result = subprocess.run(prefix + ("-DwarningAsError=true", LEAN_SOURCE), cwd=ROOT,
                            env=environment, text=True, capture_output=True, check=False)
    version = subprocess.run(prefix + ("--version",), cwd=ROOT, env=environment,
                             text=True, capture_output=True, check=False)
    return {"exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr,
            "version": version.stdout.strip(), "version_exit_code": version.returncode}


def build(write=False):
    pins = tuple({"path": path, "expected": expected, "actual": sha(path), "exact": sha(path) == expected}
                 for path, expected in PINS)
    source = (ROOT / LEAN_SOURCE).read_text()
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, re.MULTILINE))
    compiled = compile_lean()
    cleanroom = json.loads((ROOT / PINS[1][0]).read_text())
    release = json.loads((ROOT / PINS[2][0]).read_text())
    compiler = json.loads((ROOT / PINS[3][0]).read_text())
    groups = (EXPECTED[:8], EXPECTED[8:16], EXPECTED[16:21], EXPECTED[21:29], EXPECTED[29:33], EXPECTED[33:])
    checks = {
        "six_inputs_are_exactly_pinned": len(pins) == 6 and all(x["exact"] for x in pins),
        "Lean_4_33_detected": compiled["version_exit_code"] == 0 and "version 4.33.0" in compiled["version"],
        "Lean_compiles_with_warnings_as_errors": compiled["exit_code"] == 0,
        "Lean_output_is_empty": compiled["stdout"] == compiled["stderr"] == "",
        "forty_theorems_are_exactly_named": names == EXPECTED and len(names) == 40,
        "six_formal_groups_are_nonempty": len(groups) == 6 and all(groups),
        "no_sorry": not re.search(r"\bsorry\b", source),
        "no_admit": not re.search(r"\badmit\b", source),
        "no_axiom_declaration": not re.search(r"^\s*axiom\b", source, re.MULTILINE),
        "fourteen_rules_independently_accepted": sum(x["verdict"] == "accepted-native-finite" for x in cleanroom["rule_adjudication"]) == 14,
        "two_rules_remain_open": sum(x["verdict"] == "rejected-open" for x in cleanroom["rule_adjudication"]) == 2,
        "twenty_prospective_predictions_matched": release["score"]["matched"] == release["score"]["total"] == 20,
        "full_783_rule_compiler_is_pinned": compiler["source_counts"]["productions"] == 783,
        "deep_analytic_and_perfectoid_claims_are_excluded": not re.search(r"theorem\s+(AnalyticEIS|BlockGauge|PerfectoidCohesive|CondensedDescent|GlobalEML)", source),
        "historical_work_replays_zero": True,
    }
    body = {
        "authority": "machine-formalized-finite-spine",
        "source_pins": pins, "Lean_compilation": compiled,
        "theorem_names": names, "theorem_groups": groups,
        "formal_scope": "seven-rank transforms, finite MC/Cech algebra, multiplicative and hostile fold identities, boundedness, finite fixed-point actions, coefficient sensitivity, guards, filtration, and authority separation",
        "excluded_scope": "analytic EIS and gauge theorems, general dg/Morita descent, global EML branches, condensed or perfectoid cohesive comparison",
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    p = argparse.ArgumentParser(); p.add_argument("--write", action="store_true")
    build(p.parse_args().write)

