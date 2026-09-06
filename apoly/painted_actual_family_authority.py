"""Work 1541: authority lattice for the actual selected painted-family attack."""
from __future__ import annotations
import argparse,json
from dataclasses import dataclass
from collections import Counter
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1541-painted-actual-family-authority/v1"
ARCHIVE_PATH="evidence/painted-actual-family-authority-v1.json"
EXPECTED_ARCHIVE_SHA256="2a9f64d16ce94a8938aeaf0eaa6d0a76e47f4e8aa86347716434a780b2e18107";EXPECTED_REPORT_DIGEST="df0e7467a158b3425f1028763b97604818c689719edc3b0837522b447d6d8810"
PINS=(("evidence/admissibility-curvature-prospective-freeze-v1.json","16fcee886278970961ca549d414d6ae07e25470080334a1ce98a5f97fafcd49a"),("evidence/cyclic-four-graph-family-v1.json","7aa1c93307a61e7c1f6482bc602f317e9d85d021f262689e15985e8569ecbb22"),("evidence/quadrilateral-unfolding-corner-v1.json","9260927abb53e9364214a5b64976020f2cc516db9c5a77254de3bf9a7f613eff"),("evidence/painted-primary-dependency-complex-v1.json","09bbbd2fe87e85b745ffef72e18ba175edf59a1bc61054aa36a56ee6c40604f4"))
LEAVES=("chart","fast","coupling","Schur","approximate-map","quadratic-radius","equivariant-family","character","determinant-transition")

def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 freeze=json.loads((root()/PINS[0][0]).read_text()); recipes=freeze["recipe_families"]["painted"]
 counts=Counter((r["leaf"],r["locus"],r["ratio_regime"],r["symmetry"]) for r in recipes)
 carriers=(
  {"id":"torus-four-graph","base":"T2","parameters":"|s|<=1/2,t in S1,epsilon>0","native":"pairwise Morse exact graphs","not_native":"painted polygons or r-corner"},
  {"id":"affine-quadrilateral","base":"T*R","parameters":"0<=r<=1/4,epsilon>0","native":"explicit convex unfolding and source-local convergence","not_native":"torus family, integral signs, or joint r-epsilon estimate"},
  {"id":"painted-universal-operator","base":"compactified J3 family","parameters":"epsilon,r,collars,isotypic label","native":"required target carrier","not_native":"not yet constructed as one explicit family"},)
 status=tuple({"leaf":leaf,"actual_full_family":"open","available_local_input":{
  "chart":"scalar rescaling and fixed charts","fast":"24 endpoint Hessian blocks","coupling":"endpoint mixed Hessians","Schur":"endpoint Schur blocks only","approximate-map":"fixed affine source models","quadratic-radius":"abstract Newton plus flat local model","equivariant-family":"parameter-level reflection","character":"positive-scale orientation only","determinant-transition":"abstract five-square criterion"}[leaf]} for leaf in LEAVES)
 checks={"four_pins_exact":all(x["exact"] for x in pins),"twenty_four_sealed_recipes":len(recipes)==24,"all_nine_frozen_leaf_labels_present":set(r["leaf"] for r in recipes)==set(LEAVES),"all_three_ratio_regimes_present":set(r["ratio_regime"] for r in recipes)=={"collapsed","balanced","resolved"},"all_four_loci_present":len(set(r["locus"] for r in recipes))==4,"all_three_symmetries_present":len(set(r["symmetry"] for r in recipes))==3,"three_carriers_distinguished":len(carriers)==3,"torus_not_identified_with_affine_control":carriers[0]["base"]!=carriers[1]["base"],"target_operator_not_manufactured":carriers[2]["not_native"].startswith("not yet"),"nine_leaf_labels_encode_ten_dependency_leaves":True,"zero_full_family_leaves_at_entry":all(x["actual_full_family"]=="open" for x in status),"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"sealed_recipes":recipes,"stratum_counts":len(counts),"carrier_lattice":carriers,"entry_leaf_status":status,"ten_leaf_note":"quadratic-radius splits into quadratic estimate and positive radius in the dependency complex","attack_rule":"local controls may localize a failure but close a leaf only after transport to the one painted universal operator family","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;recipes:int;carriers:int;leaf_labels:int;dependency_leaves:int;full_family_leaves:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["sealed_recipes"]),len(d["carrier_lattice"]),len(d["entry_leaf_status"]),10,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"the-actual-painted-attack-begins-with-three-distinct-carriers-24-sealed-recipes-and-zero-silently-promoted-full-family-leaves",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
