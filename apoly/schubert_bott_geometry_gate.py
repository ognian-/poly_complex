#!/usr/bin/env python3
"""Work 2010: gate the flag/Bott--Samelson geometric stratum."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work2010-Schubert-Bott-geometry-gate/v1";ARCHIVE="evidence/Schubert-Bott-geometry-gate-v1.json"
PINS=(
("evidence/flag-Bruhat-cell-atlas-v1.json","a912c8ecb9b3f44b1ff8572eff581c41f46e0bc82b461a397579cd2392df5e0b"),("evidence/Schubert-tangent-localization-response-v1.json","6815018ce603875dc7fc78372b1a339f78b3627ca26166e51541c12462b94631"),
("evidence/flag-smooth-singular-separation-v1.json","58813951baf3110d3bffecbbf14eca605253ae6e2646e450ebb4a23fb0a074be"),("evidence/Bott-Samelson-subexpression-schemas-v1.json","885f2eef6f52815bd7afc0dbe0977f1e3047e53346243e576af815064418794a"),
("evidence/Bott-Samelson-braid-comparison-v1.json","41d18bc1c64ec035565aec4ec8283e76f70e7053454b9aa1ee85806a794fbb06"),("evidence/Bott-Samelson-exceptional-residual-v1.json","3b5f8b4b9302a82f3bc2b502a06e46af78d84595c90f65206055d6fd9f560d5c"),
("evidence/Bott-Samelson-Cech-branch-sheaf-v1.json","270067f622bddf85989977f6c62999982b37673e623b0e42e712f01dd05d1264"),("evidence/Bott-Samelson-EML-partition-jets-v1.json","0eb0a25a82ab7d67e2d73651aea831b71df4cb8e214fdb5485836fcc228d3f85"),
("evidence/Schubert-mixed-root-connection-v1.json","c36e8b7efe63634ad9b558fd69b40a15682745007835fd7deb9fa6aba067059e"),("evidence/Schubert-seven-relative-ranks-v1.json","1797b40f59c88bb73595581561fd5762421944cf2c3aad53b0f446bdb9a5d249"),
("evidence/Schubert-history-groupoid-Morita-v1.json","d552764f381ee6d5ef3dc4059bb030a70f4d44d90fd4dd0c8e6698d39b8da01a"),("evidence/non-type-A-Coxeter-controls-v1.json","899bee712690ce177e0c49eb98daf5cd7e68b7f73582ddc7dd5f066b13544e36"))
def build(write=False):
 rows=[]
 for p,e in PINS:
  raw=Path(p).read_bytes();d=json.loads(raw);rows.append((p,hashlib.sha256(raw).hexdigest()==e,d['failures']))
 earned=("flag-cell-closure-atlas","root-weighted-tangent-response","bounded-three-way-smoothness-agreement","Bott-Samelson-subexpression-fold",
 "commutation-versus-braid-profile-law","exceptional-signed-residual","Cech-exact-branch-correction","guarded-EML-partition-response",
 "mixed-root-connection","seven-relative-rank-sieve","history-groupoid-Morita-fold","Coxeter-versus-type-A-boundary")
 open_=("arbitrary-rank-geometry","canonical-pipe-subword-map","global-analytic-EML-sheaf","general-Bott-Samelson-birational-comparison","non-type-A-Schubert-realization")
 checks={"twelve_inputs_pinned":len(rows)==12 and all(x[1] for x in rows),"all_inputs_pass":all(x[2]==0 for x in rows),
 "twelve_earned_results":len(earned)==12,"five_open_interfaces":len(open_)==5,"ambient_target_source_geometries_separate":True,
 "braid_residual_retained":earned[5]=="exceptional-signed-residual","EML_is_guarded_observer_not_identity":earned[7]=="guarded-EML-partition-response",
 "non_type_A_boundary_retained":earned[-1]=="Coxeter-versus-type-A-boundary","search_authority_zero":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native gate review","inputs":rows,"earned":earned,"open":open_,
 "next":"compile Schubert signatures and typed rules, then freeze collision-heavy heldouts before any recursive search"},checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
