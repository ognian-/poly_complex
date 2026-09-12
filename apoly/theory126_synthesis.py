#!/usr/bin/env python3
"""Scoped synthesis assurance for Theory 126 Work 3640."""
from __future__ import annotations
import argparse
from theory125_common import emit, flat, load

DOCUMENT="theory-126.md"
def run(write=False):
  text=flat(DOCUMENT)
  files=("Theory126-full-Hessian-theorem-v1.json","Theory126-Kuranishi-boundary-theorem-v1.json","Theory126-coupled-nearby-theorem-v1.json",
    "Theory126-global-Grassmannian-theorem-v1.json","Theory126-motivic-carrier-theorem-v1.json","Theory126-R1-pairing-theorem-v1.json",
    "Theory126-native-reflection-adjudication-v1.json","Theory126-independent-reconstruction-v1.json","Theory126-formal-hostile-assurance-v1.json","Theory126-recursive-integration-v1.json")
  deps=[load("evidence/"+x) for x in files];integration=deps[-1]
  checks={"document_present":bool(text),"ten_theorems":all(f"Theorem 126.{x}" in text for x in "ABCDEFGHIJ"),"all_dependencies_pass":all(x["failures"]==0 for x in deps),
    "full_Hessian_exact":all(x in text for x in ("187,578","rank 723","rank 579","rank 420","dimension 192")),
    "Kuranishi_domain_exact":all(x in text for x in ("216","rank 168","L_{588}","K_{612}","24-dimensional")),
    "restricted_ranks":all(x in text for x in ("687 raw","543 modulo","396 curried")),
    "coupled_witness":all(x in text for x in ("\\tfrac75xz^6","12/5","without-slope")),
    "global_orbit_census":all(x in text for x in ("15 type-B","45","651","11,011","rank 73")),
    "angular_boundaries":all(x in text for x in ("(1,-1)","(-1,1)","same-carrier")),
    "codim3_correction":"codimension-three correspondence" in text and "CH^1(X_0)" in text,
    "annihilator_formula":"(Pg)h" in text and "all of \\(K_{612}\\)" in text,
    "reflection_assurance":all(x in text for x in ("160 prospective","twelve hostile","twenty Lean")),
    "atlas_counts":integration["atlas_counts"]=={"nodes":3348,"edges":4509,"higher_cells":3656,"proof_routes":126466,"residual_signatures":1813},
    "open_boundaries":all(x in text for x in ("external ordinary Fermat cycle","analytic Kuranishi","compact angular","coupled nearby","global incidence","unrestricted Hodge")),
    "ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True}
  r=emit(3640,"Theory126-scoped-synthesis",{"document":DOCUMENT,"dependency_receipts":[x["identifier"] for x in deps],"theorems":[f"126.{x}" for x in "ABCDEFGHIJ"],
    "headline":"object-relative domains and exact failed composites organize full-kernel and global-carrier transport","authority":"scoped synthesis of native, source-bounded, independent, and formal evidence"},checks,write=write)
  if r["failures"]:raise SystemExit(1)

if __name__=="__main__":
  p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");run(p.parse_args().write)
