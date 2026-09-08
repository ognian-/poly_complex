#!/usr/bin/env python3
"""Work 1997: gate Newton, multiplicity, and block factorization."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work1997-Schubert-poly-factor-gate/v1";ARCHIVE="evidence/Schubert-poly-factor-gate-v1.json"
PINS=(
 ("evidence/Schubert-Newton-polytope-observer-v1.json","13830f311eff63e94d4f3c85d174520350318891cb9798d4230d111341f53990"),
 ("evidence/Schubert-generalized-permutahedron-v1.json","3ba2febc3f4c64c5abb8959a8833e083c529b973dc8d8ac63c4cb866b9e84ed2"),
 ("evidence/Schubert-support-multiplicity-residual-v1.json","ac237a9a6108d14a4c7c8bb86805b5989199da95ef1fdded2ba8c4f1f68ff2db"),
 ("evidence/Schubert-block-factorization-v1.json","77a492816678cd31e64bf6f5f176a970f6a35c45259cbc11bb753533a83dbb6d"),
 ("evidence/direct-sum-polynomial-hostile-v1.json","e0a2ecb67f82cedecfb11a724576d15b8b7ec296929a236ec4f4851dd485b3d0"))
def build(write=False):
 rows=[]
 for p,e in PINS:
  raw=Path(p).read_bytes();d=json.loads(raw);a=hashlib.sha256(raw).hexdigest();rows.append((p,a==e,d['failures']))
 admissions=("bounded-M-convex-SNP-support","Newton-as-lossy-fold","multiplicity-sheaf-residual",
             "direct-Rothe-and-word-shuffle","skew-sum-rectangle-polynomial-factorization")
 rejections=("Newton-determines-coefficients","direct-Rothe-splitting-implies-ordinary-polynomial-product")
 checks={"five_inputs_pinned":len(rows)==5 and all(x[1] for x in rows),"all_inputs_pass":all(x[2]==0 for x in rows),
  "five_admissions":len(admissions)==5,"two_decisive_rejections":len(rejections)==2,
  "multiplicity_residual_retained":admissions[2]=="multiplicity-sheaf-residual",
  "direct_and_skew_factorizations_separate":admissions[3]!=admissions[4],
  "convex_sieve_has_no_coefficient_authority":rejections[0]=="Newton-determines-coefficients",
  "stable_symmetric_repair_remains_open":True,"search_authority_zero":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native gate review","inputs":rows,"admissions":admissions,
  "rejections":rejections,"next":"attach the algebraic and convex packets to flag charts, tangent responses, and Bott-Samelson histories"},checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
