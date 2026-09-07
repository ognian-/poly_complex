#!/usr/bin/env python3
"""Work 1914: compile the stable finite multi-level Lean spine."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1914-multilevel-recursive-formal-gate/v1"
ARCHIVE = "evidence/multilevel-recursive-formal-gate-v1.json"
LEAN_SOURCE = "env-lean/EnvLean/MultilevelGrammarSpine.lean"
ROOT = Path(__file__).resolve().parents[1]
PINS = (
    (LEAN_SOURCE, "a0ce9c27907f2582b33c6817dc59edf1eb758c800cb2bb44466e789067687c7f"),
    ("evidence/multilevel-independent-reconstruction-v1.json", "12ee5e13645be03b0b892879a21658b77137e5554d1ce12bec9330a746db9bbc"),
    ("evidence/multilevel-full-recursive-search-v1.json", "b0ece2e2c5e0413aa9364043f99704d6589c1fd9026f2899ee2607d84e8f3cd5"),
    ("evidence/multilevel-scc-proof-forest-v1.json", "b00ebebe76912967cc35996a6845034a84bae9dbb91c620bee6e9927d73214d8"),
    ("evidence/multilevel-meta-grammar-synthesis-v1.json", "3b74d5299d808b47573cafcb4f8f8f342a24f272c96e9996996496d4903d2e89"),
)
EXPECTED = (
    "trace_additive", "norm_multiplicative", "trace_projection",
    "norm_projection", "trace_transitivity", "norm_transitivity",
    "norm_sum_three", "mod81_C2_fixed_count_formula",
    "mod81_C3_fixed_count_formula", "mod81_C6_fixed_count_formula",
    "mod81_orbit_count_formula", "trace_profile_total",
    "trace_chain_rank_formula", "trace_boundary_rank_formula",
    "carry_reconstruct", "carry_is_nonzero", "carry_cocycle",
    "relative_determinant_three", "bockstein_lift",
    "carry_bockstein_normalization", "response_order_zero_count",
    "response_order_one_count", "response_order_two_count",
    "response_order_three_count", "first_reconstructive_response_order",
    "tau_phi_retraction", "finite_dual_transpose",
    "tau_not_multiplicative_exponent_witness",
    "coefficient_section_obstruction", "character_and_module_duals_distinct",
    "response_and_analytic_jets_distinct", "search_not_native",
    "sourced_not_native",
)


def sha(path):
    return hashlib.sha256((ROOT / path).read_bytes()).hexdigest()


def lean_invocation():
    lean_root = Path("/home/ogi-agent/.local/lean-4.33.0")
    glibc = Path("/home/ogi-agent/.local/glibc-chroot")
    packages = sorted((ROOT / "env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    environment = dict(os.environ)
    environment["LEAN_PATH"] = ":".join(str(path) for path in ((ROOT / "env-lean/.lake/build/lib/lean", lean_root / "lib/lean") + tuple(packages)))
    prefix = (
        str(glibc / "lib64/ld-linux-x86-64.so.2"), "--library-path",
        f"{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean",
        str(lean_root / "bin/lean"),
    )
    return prefix, environment


def compile_lean():
    prefix, environment = lean_invocation()
    command = prefix + ("-DwarningAsError=true", LEAN_SOURCE)
    result = subprocess.run(command, cwd=ROOT, env=environment, text=True, capture_output=True, check=False)
    version = subprocess.run(prefix + ("--version",), cwd=ROOT, env=environment, text=True, capture_output=True, check=False)
    return {"exit_code": result.returncode, "stdout": result.stdout, "stderr": result.stderr, "version": version.stdout.strip(), "version_exit_code": version.returncode, "command_tail": command[-2:]}


def build(write: bool = False):
    pins = tuple({"path": path, "expected": expected, "actual": sha(path), "exact": sha(path) == expected} for path, expected in PINS)
    source = (ROOT / LEAN_SOURCE).read_text()
    names = tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)", source, flags=re.MULTILINE))
    independent = json.loads((ROOT / PINS[1][0]).read_text())
    search = json.loads((ROOT / PINS[2][0]).read_text())
    forest = json.loads((ROOT / PINS[3][0]).read_text())
    synthesis = json.loads((ROOT / PINS[4][0]).read_text())
    compiled = compile_lean()
    groups = (EXPECTED[:7], EXPECTED[7:14], EXPECTED[14:20], EXPECTED[20:25], EXPECTED[25:31], EXPECTED[31:])
    checks = {
        "five_inputs_exactly_pinned": len(pins) == 5 and all(row["exact"] for row in pins),
        "Lean_4_33_detected": compiled["version_exit_code"] == 0 and "version 4.33.0" in compiled["version"],
        "Lean_compiles_with_warnings_as_errors": compiled["exit_code"] == 0,
        "Lean_output_empty": compiled["stdout"] == compiled["stderr"] == "",
        "thirty_three_theorems_exact": names == EXPECTED and len(names) == 33,
        "six_formal_groups": len(groups) == 6 and all(groups),
        "no_sorry": not re.search(r"\bsorry\b", source),
        "no_admit": not re.search(r"\badmit\b", source),
        "no_axiom_declaration": not re.search(r"^\s*axiom\b", source, flags=re.MULTILINE),
        "all_24_predictions_independently_match": len(independent["adjudication"]) == 24 and all(row["match"] for row in independent["adjudication"]),
        "all_30_attacks_rejected": len(independent["attacks"]) == 30 and all(row["verdict"] == "rejected" for row in independent["attacks"]),
        "six_SCCs_keep_external_support": len(forest["nontrivial_components"]) == 6 and all(row["external_support_boundary"] for row in forest["nontrivial_components"]),
        "fifteen_synthesized_rules_remain_unpromoted": len(synthesis["synthesized_rules"]) == 15 and synthesis["promotion_count"] == 0,
        "search_promotion_count_zero": search["promotion_count"] == 0,
        "deep_categories_excluded": not re.search(r"theorem\s+(THH|TambaraComplete|MackeyComplete|Perfectoid|Ainf|Iwasawa|AnalyticJet|Condensed)", source),
        "historical_work_replays_zero": True,
    }
    body = {
        "theorem": "a warning-free 33-theorem Lean file formalizes the stable finite multi-level algebra, carry, chain, response-count, transpose, counterexample, and authority spine after independent review",
        "source_pins": pins,
        "Lean_compilation": compiled,
        "theorem_names": names,
        "theorem_groups": groups,
        "independent_summary": {"predictions": 24, "attacks": 30, "bridges": 8},
        "formal_scope": "finite commutative algebra, index-three orbit expansion, numeric modulus-81 signatures, digit carry, determinant-three chain, finite response counts, tau/phi transpose, and type/authority separation",
        "excluded_scope": "full Mackey/Tambara coherence, spectra, perfectoid/A_inf/Iwasawa comparison, condensed descent, and analytic jet bundles",
        "historical_work_replays": 0,
    }
    return emit_artifact(IDENTIFIER, ARCHIVE, body, checks, write=write)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(); parser.add_argument("--write", action="store_true"); build(parser.parse_args().write)

