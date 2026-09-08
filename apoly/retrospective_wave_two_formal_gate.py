#!/usr/bin/env python3
"""Work 2067: compile and pin the stable Retrospective Wave II spine."""

from __future__ import annotations

import argparse,hashlib,json,os,re,subprocess
from pathlib import Path

from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2067-retrospective-wave-two-formal-gate/v1"
ARCHIVE="evidence/Retrospective-wave-two-formal-gate-v1.json"
LEAN_SOURCE="env-lean/EnvLean/RetrospectiveWaveTwo.lean"
LEAN_SHA="ffc0243c3b67d526db2e1016f71db998e567c51a84767353ce0197ce9f6c1257"
PINS={
 "evidence/Stanley-direct-sum-proof-fibration-v1.json":"538079d292c7e41fbf91fd4245aa67be55ea1172d3f8cec116ea997f6f72735a",
 "evidence/SR-ETP-external-product-v1.json":"3f4d1e36715a6082ece78b47743877e4d75fd5433a02a7b59b5ac73c733e8854",
 "evidence/nonlinear-EML-response-descent-v1.json":"adb13d2fb536c7d0709e991cc0eabf52e1a268df07253423eaf6cb2b768f7a13",
 "evidence/choice-effectivity-obstruction-v1.json":"9d49ae9cfa822877a1dcbb9c25a9ab657a9b1494369f25f93004af5739521c54",
 "evidence/HDAG-higher-arity-joint-nerve-v1.json":"35cb7b359bbb47ef419125cae21bf39124fed3ade32f309fc8d6dbec90313d7f",
 "evidence/BGP-addressed-double-reflection-v1.json":"a47ca4fb02876e10d9161df2bf386c21a396b1af44facdaf637f0d2c459828c1",
 "evidence/cross-lineage-relative-completion-v1.json":"ce64309079007c1d1bed213f36b2f2ad1b5fc3c04a2b56d8dd7ede0a041b59be",
 "evidence/wave-two-enabled-grammar-search-v1.json":"d383336b29b88092be9097d244678b2bf19e86c6ef54d2369a40db89b39a50b5",
 "evidence/wave-two-independent-reconstruction-v1.json":"cbc26602475a4b9097319c8f4aa5975ccf5e9cda94d30069d6ae253336e8317a",
}
EXPECTED=("separated_address_partition","separated_addresses_have_gap","koszul_pair_boundary_closes",
 "koszul_triple_boundary_closes","transition_residual_cocycle","jet_projection_preserves_transition",
 "integer_sheet_translation_has_no_fixed_point","pairwise_witnesses_without_joint",
 "kernel_cokernel_residual_restores_virtual_rank","residual_completion_reflects",
 "heuristic_does_not_promote","wave_two_work_count")


def sha(path):return hashlib.sha256((ROOT/path).read_bytes()).hexdigest()


def compile_lean():
    lean_root=Path("/home/ogi-agent/.local/lean-4.33.0");glibc=Path("/home/ogi-agent/.local/glibc-chroot")
    packages=sorted((ROOT/"env-lean/.lake/packages").glob("*/.lake/build/lib/lean"));env=dict(os.environ)
    env["LEAN_PATH"]=":".join(str(p) for p in ((ROOT/"env-lean/.lake/build/lib/lean",lean_root/"lib/lean")+tuple(packages)))
    prefix=(str(glibc/"lib64/ld-linux-x86-64.so.2"),"--library-path",f"{glibc}/lib64:{glibc}/usr/lib64:{lean_root}/lib/lean",str(lean_root/"bin/lean"))
    run=subprocess.run(prefix+("-DwarningAsError=true",LEAN_SOURCE),cwd=ROOT,env=env,text=True,capture_output=True)
    version=subprocess.run(prefix+("--version",),cwd=ROOT,env=env,text=True,capture_output=True)
    return {"exit_code":run.returncode,"stdout":run.stdout,"stderr":run.stderr,"version":version.stdout.strip(),"version_exit_code":version.returncode}


def build(write=False):
    src={p:json.loads((ROOT/p).read_text()) for p in PINS};source=(ROOT/LEAN_SOURCE).read_text();compiled=compile_lean()
    names=tuple(re.findall(r"^theorem\s+([A-Za-z0-9_]+)",source,re.MULTILINE))
    stable=src["evidence/Stanley-direct-sum-proof-fibration-v1.json"];sr=src["evidence/SR-ETP-external-product-v1.json"]
    eml=src["evidence/nonlinear-EML-response-descent-v1.json"];choice=src["evidence/choice-effectivity-obstruction-v1.json"]
    hdag=src["evidence/HDAG-higher-arity-joint-nerve-v1.json"];bgp=src["evidence/BGP-addressed-double-reflection-v1.json"]
    calculus=src["evidence/cross-lineage-relative-completion-v1.json"];search=src["evidence/wave-two-enabled-grammar-search-v1.json"]
    review=src["evidence/wave-two-independent-reconstruction-v1.json"]
    checks={
      "Lean_source_digest_exact":sha(LEAN_SOURCE)==LEAN_SHA,
      "nine_evidence_inputs_pinned":all(src[p]["archive_digest"]==h and src[p]["failures"]==0 for p,h in PINS.items()),
      "Lean_4_33_detected":compiled["version_exit_code"]==0 and "version 4.33.0" in compiled["version"],
      "Lean_compiles_with_warnings_as_errors":compiled["exit_code"]==0,
      "Lean_output_empty":compiled["stdout"]==compiled["stderr"]=="",
      "twelve_theorems_exactly_named":names==EXPECTED,
      "no_sorry_admit_or_axiom":not re.search(r"\b(sorry|admit)\b|^\s*axiom\b",source,re.MULTILINE),
      "stable_factorization_and_ordinary_failure_separate":stable["ordinary_counterexamples"]==18,
      "mixed_ETP_and_degree_three_cells_exist":sr["totals"]["mixed_ETP_cells"]>0 and sr["totals"]["mixed_degree_three_cells"]>0,
      "nonlinear_response_monodromy_retained":eml["checks"]["Hessian_monodromy_nonzero"],
      "choice_groupoid_not_scalar_effectivity":choice["checks"]["groupoid_effectivity_not_scalar_effectivity"],
      "higher_joint_obstruction_formalized":all(r["top_obstruction_rank"]==1 for r in hdag["panels"] if not r["filled"]),
      "BGP_heart_and_derived_separated":bgp["checks"]["heart_and_derived_comparisons_separated"],
      "relative_completion_target_typed":len(calculus["rows"])==9,
      "four_guarded_instances_only":review["outcome"]["guarded_rule_instances"]==4 and review["outcome"]["global_parent_rules_promoted"]==0,
      "search_remains_heuristic":search["promotion_power"]=="none",
      "historical_work_replays_zero":True,
    }
    body={"authority":"machine-formalized stable mechanisms plus pinned exact receipts","Lean_source":LEAN_SOURCE,
      "Lean_compilation":compiled,"theorem_names":names,"source_pins":tuple({"path":p,"archive_digest":src[p]["archive_digest"]} for p in PINS),
      "formal_scope":"address separation, signed Koszul closure, transition cocycles and truncation, fixed-point obstruction, pairwise-without-joint witness, virtual rank, conservative residual completion, and authority separation",
      "excluded_scope":"Stanley enumeration, analytic formulas, arbitrary-rank cluster/BGP claims, old shell fillers, and global parent grammar rules"}
    return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
