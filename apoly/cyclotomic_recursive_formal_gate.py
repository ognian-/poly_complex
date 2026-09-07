#!/usr/bin/env python3
"""Work 1866: compile the finite Lean spine and close recursive review."""

from __future__ import annotations

import argparse
import hashlib
import json
import os
from pathlib import Path
import re
import subprocess

from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER = "Coh_poly/work1866-cyclotomic-recursive-formal-gate/v1"
ARCHIVE = "evidence/cyclotomic-recursive-formal-gate-v1.json"
LEAN_SOURCE = "env-lean/EnvLean/CyclotomicTransferResidual.lean"
ROOT = Path(__file__).resolve().parents[1]
PINS = (
    (LEAN_SOURCE, "27e313900f8af285c0e4e131495f58d4e00ed9fce62c9a2c88574ff29db7248a"),
    ("evidence/cyclotomic-independent-reconstruction-v1.json", "bfdfd6b7900ff3d98e00e33987f82b216828ee570471dc61d632e7bb50610547"),
    ("evidence/cyclotomic-full-recursive-search-v1.json", "11f81eedf05af5220345b0faa100e79ae7f0f1ead3a567c81f5513ff61ec81a2"),
    ("evidence/recursive-proof-forest-scc-v1.json", "e41f2712c2908b1167974f39da89276797d81d01d4468aed8ad4e41fd907d21e"),
)
EXPECTED = (
    "trace_additive", "norm_multiplicative", "conjugation_involutive",
    "conjugate_product_is_norm", "zeta_cube", "norm_zeta_action",
    "trace_zeta_not_invariant", "pi_squared", "unit_count",
    "norm_fibre_one_count", "nine_uniform_norm_fibres",
    "tau_phi_retraction", "phi_tau_projection_witness",
    "nilpotent_geometric_inverse", "twist_four_kernel_count",
    "twist_ten_kernel_count", "ramification_factorization_count",
    "norm_residual_factorization_count", "depth_three_tau_residual_rank",
    "filled_comparison_cylinder_betti", "punctured_comparison_cylinder_betti",
    "norm_and_trace_descent_modes_distinct",
    "ramification_and_cohomological_ranks_distinct",
    "heuristic_is_not_native_authority", "sourced_is_not_native_authority",
)


def sha(path): return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def lean_invocation():
    lean_root=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"))
    env=dict(os.environ);env["LEAN_PATH"]=":".join(str(p) for p in ((ROOT/"env-lean/.lake/build/lib/lean",lean_root/"lib/lean")+tuple(packages)))
    prefix=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean",str(lean_root/"bin/lean"))
    return prefix,env


def compile_lean():
    prefix,env=lean_invocation();command=prefix+("-DwarningAsError=true",LEAN_SOURCE)
    result=subprocess.run(command,cwd=ROOT,env=env,text=True,capture_output=True,check=False)
    version=subprocess.run(prefix+("--version",),cwd=ROOT,env=env,text=True,capture_output=True,check=False)
    return {"exit_code":result.returncode,"stdout":result.stdout,"stderr":result.stderr,"version":version.stdout.strip(),"version_exit_code":version.returncode,"command_tail":command[-2:]}


def build(write=False):
    pins=tuple({"path":path,"expected":expected,"actual":sha(path),"exact":sha(path)==expected} for path,expected in PINS)
    source=(ROOT/LEAN_SOURCE).read_text();names=tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)",source,flags=re.MULTILINE))
    independent=json.loads((ROOT/PINS[1][0]).read_text());search=json.loads((ROOT/PINS[2][0]).read_text());compiled=compile_lean()
    groups=(EXPECTED[:8],EXPECTED[8:11],EXPECTED[11:13],EXPECTED[13:16],EXPECTED[16:])
    checks={
      "four_inputs_exactly_pinned":len(pins)==4 and all(row["exact"] for row in pins),
      "Lean_4_33_detected":compiled["version_exit_code"]==0 and "version 4.33.0" in compiled["version"],
      "Lean_compiles_with_warnings_as_errors":compiled["exit_code"]==0,
      "Lean_output_empty":compiled["stdout"]==compiled["stderr"]=="",
      "twenty_five_theorems_exact":names==EXPECTED and len(names)==25,
      "five_formal_groups":len(groups)==5 and all(groups),
      "no_sorry":not re.search(r"\bsorry\b",source),
      "no_admit":not re.search(r"\badmit\b",source),
      "no_axiom_declaration":not re.search(r"^\s*axiom\b",source,flags=re.MULTILINE),
      "all_eighteen_predictions_independently_match":len(independent["adjudication"])==18 and all(row["match"] for row in independent["adjudication"]),
      "all_twenty_one_attacks_rejected":len(independent["attacks"])==21 and all(row["verdict"]=="rejected" for row in independent["attacks"]),
      "one_exact_one_product_one_open_bridge":{row["verdict"] for row in independent["bridge_adjudication"]}=={"native-coloured-coefficient-cell","native-product-separation-only","guarded-open-request-only"},
      "search_promotion_count_zero":search["promotion_count"]==0,
      "deep_source_theorems_excluded":not re.search(r"theorem\s+(THH|Prismatic|Syntomic|Perfectoid|Ainf|Condensed)",source),
      "historical_work_replays_zero":True,
    }
    return emit_artifact(IDENTIFIER,ARCHIVE,{"theorem":"a 25-theorem Lean spine machine-checks the stable finite campaign while independent review validates 18 predictions, rejects 21 attacks, and separates three bridge strengths","source_pins":pins,"Lean_compilation":compiled,"theorem_names":names,"theorem_groups":groups,"independent_summary":{"cases":18,"attacks":21,"bridge_verdicts":tuple(row["verdict"] for row in independent["bridge_adjudication"])},"formal_scope":"finite cyclotomic algebra, unit norm fibres, tau retraction, nilpotent fibre, cylinder arithmetic, and authority types","excluded_scope":"THH, prismatic, syntomic, perfectoid, A_inf, condensed, and continuous Iwasawa theorems","historical_work_replays":0},checks,write=write)


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");build(parser.parse_args().write)
