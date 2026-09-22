#!/usr/bin/env python3
"""Build and declaration audit for the selective Theory238 Lean kernel."""
from __future__ import annotations

import argparse, json, subprocess
from theory238_common import ROOT, file_digest, finalize_panel, seal, write_json


LEAN_DIR=ROOT/"env-lean";MODULES=("EnvLean/Theory238Kernel.lean","Theory238Export.lean")
ALLOWED={"propext","Classical.choice","Quot.sound"}


def run(command): return subprocess.run(command,cwd=LEAN_DIR,text=True,capture_output=True,check=False,timeout=1800)


def build(write=False):
    compiled=run(("../lean-env.sh","lake","build","EnvLean.Theory238Kernel"))
    exported=run(("../lean-env.sh","lake","env","lean","Theory238Export.lean"))
    records=[]
    for line in exported.stdout.splitlines():
        try:row=json.loads(line)
        except json.JSONDecodeError:continue
        if isinstance(row,dict) and row.get("record"):records.append(row)
    declarations=[r for r in records if r.get("record")=="declaration"]
    theorems=[r for r in declarations if r["kind"]=="theorem"]
    unexpected=sorted({a for r in theorems for a in r["axioms"] if a not in ALLOWED})
    sources=[{"path":f"env-lean/{p}","sha256":file_digest(LEAN_DIR/p),"contains_sorry":"sorry" in (LEAN_DIR/p).read_text()} for p in MODULES]
    receipt=seal({"schema":"Theory238-selective-Lean-build-receipt-v1","build_returncode":compiled.returncode,"export_returncode":exported.returncode,
        "export_start_seen":any(r.get("record")=="theory238_export_start" for r in records),"export_end_seen":any(r.get("record")=="theory238_export_end" for r in records),
        "declaration_count":len(declarations),"theorem_count":len(theorems),"unexpected_axioms":unexpected,"sources":sources,
        "stderr_tail":(compiled.stderr+exported.stderr)[-3000:],
        "authority":"kernel-checked four-block reconstruction, scoped rank/count identities, route-class and score/proof separations only"})
    export=seal({"schema":"Theory238-Lean-declaration-export-v1","receipt":receipt["digest"],"declarations":declarations,
                 "theorem_names":[r["name"] for r in theorems],"allowed_axioms":sorted(ALLOWED),"unexpected_axioms":unexpected})
    names=set(export["theorem_names"]);required={
      "EnvLean.Theory238Kernel.four_block_reconstruction","EnvLean.Theory238Kernel.compression_exact_of_zero_residuals",
      "EnvLean.Theory238Kernel.split_octic_primitive_rank","EnvLean.Theory238Kernel.split_octic_full_middle_rank",
      "EnvLean.Theory238Kernel.split_octic_gram_exponent","EnvLean.Theory238Kernel.finite_C2_first_betti",
      "EnvLean.Theory238Kernel.reduced_resolvent_trace_excess","EnvLean.Theory238Kernel.conditional_is_not_exact",
      "EnvLean.Theory238Kernel.score_is_not_proof","EnvLean.Theory238Kernel.automatic_promotions"}
    checks={"selective_build_passes":compiled.returncode==0,"export_passes":exported.returncode==0,
            "markers_seen":receipt["export_start_seen"] and receipt["export_end_seen"],"required_exported":required<=names,
            "at_least_twenty_theorems":len(theorems)>=20,"no_sorry":not any(r["contains_sorry"] for r in sources),
            "no_unexpected_axioms":not unexpected,"sources_pinned":all(len(r["sha256"])==64 for r in sources)}
    panel=finalize_panel({"schema":"Theory238-formal-panel-v1","receipt_digest":receipt["digest"],"export_digest":export["digest"]},checks)
    if write:
        write_json(ROOT/"theory238-lean-build-receipt.json",receipt);write_json(ROOT/"theory238-lean-declarations.json",export);write_json(ROOT/"theory238-formal-computation-panel.json",panel)
    return panel,receipt,export


if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args();panel,receipt,_=build(a.write)
    print(json.dumps({"failures":panel["failures"],"declarations":receipt["declaration_count"],"theorems":receipt["theorem_count"],"unexpected_axioms":receipt["unexpected_axioms"]},indent=2));raise SystemExit(bool(panel["failures"]))
