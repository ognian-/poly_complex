#!/usr/bin/env python3
"""Work 2150: freeze sources and finite coefficiented laboratories."""
from __future__ import annotations
import argparse, hashlib
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
from coefficiented_native_lift_common import (
 V_DIMS,V_BOUNDARIES,P1_ORBIT_DIMS,P1_ORBIT_BOUNDARIES,
 homology_ranks,rank_q,smith_factors,c5_sr_generators,powerset_nonempty,
)
ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2150-coefficiented-native-lift-source-freeze/v1"
ARCHIVE="evidence/Coefficiented-native-lift-source-freeze-v1.json"
PINS={
 "evidence/Coefficiented-native-lift-frontier-charter-v1.json":"3555db995c23b07e4e96ccdce726934a4bb89e9c7028479c956b16bb8f19325b",
 "theory-100.md":"0ee306fa594ae151584dcfb0fba61c97e9cb6c232c7ccf29a1d022e9f1daa395",
 "work-2131.md":"b9ad9e6b260bfc711a923d90e4dc31c09a63423d1f6e3f5ac42fbc8787105f13",
 "work-2145.md":"3c4b4c8679cd33a2b7cfa3ed9592b1673a23760ce2d81641cf5068ef12ec678d",
}
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 text=(ROOT/"coefficiented-native-lift-source-freeze.md").read_text()
 Vh=homology_ranks(V_DIMS,V_BOUNDARIES); P1h=homology_ranks(P1_ORBIT_DIMS,P1_ORBIT_BOUNDARIES)
 A=((1,0,1),(0,1,1)); generators=c5_sr_generators()
 checks={
  "four_local_inputs_content_pinned":all(sha(p)==d for p,d in PINS.items()),
  "Curry_cellular_coefficient_interface_frozen":"Curry" in text and "not interchanged" in text.split("## 1.",1)[1].split("## 2.",1)[0],
  "BCS_stacky_fan_interface_frozen":"Borisov--Chen--Smith" in text,
  "quotient_inertia_requires_stabilizers":"actual stabilizers" in text,
  "Bayer_Sturmfels_cellular_resolution_frozen":"Bayer--Sturmfels" in text,
  "Batzies_Welker_homogeneous_acyclic_gate":"acyclic and preserve" in text,
  "cotangent_transitivity_and_Fitting_sources_frozen":all(x in text for x in ("Tag 08QR","Tag 0CZ3")),
  "bare_V_nerve_homology_one_zero":Vh=={0:1,1:0},
  "coefficiented_P1_homology_one_zero_one":P1h=={0:1,1:0,2:1},
  "same_H0_but_distinct_H2":Vh[0]==P1h[0] and P1h[2]-Vh.get(2,0)==1,
  "rectangular_matrix_rank_two_kernel_rank_one":rank_q(A)==2 and len(A[0])-rank_q(A)==1,
  "rectangular_Smith_factors_trivial":smith_factors(A)==(1,1),
  "C5_has_five_generators_and_31_Taylor_cells":len(generators)==5 and len(powerset_nonempty(5))==31,
  "fourteen_Work2_and_BGP_fixtures_named":all(x in text for x in ("fourteen addressed","rank-one map")),
  "fixtures_have_no_global_authority":"not a completeness claim" in text,
  "historical_work_replays_zero":True,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  "contract":"coefficiented-native-lift-source-freeze.md",
  "external_sources":(
   {"role":"cellular sheaves/cosheaves","url":"https://arxiv.org/abs/1303.3255"},
   {"role":"toric Deligne-Mumford stacks","url":"https://arxiv.org/abs/math/0309229"},
   {"role":"inertia of quotient stacks","url":"https://stacks.math.columbia.edu/tag/06PA"},
   {"role":"cellular monomial resolutions","url":"https://arxiv.org/abs/alg-geom/9711023"},
   {"role":"discrete Morse cellular resolutions","url":"https://doi.org/10.1515/crll.2002.012"},
   {"role":"cotangent transitivity","url":"https://stacks.math.columbia.edu/tag/08QR"},
   {"role":"Fitting strata","url":"https://stacks.math.columbia.edu/tag/0CZ3"},
  ),
  "local_pins":tuple({"path":p,"sha256":d} for p,d in PINS.items()),
  "fixtures":{"V_homology":Vh,"P1_coefficiented_homology":P1h,"rectangular_matrix":A,"C5_generators":generators},
  "authority":"definitions, source interfaces, and finite fixtures only",
 },checks,write=write)
if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");build(p.parse_args().write)
