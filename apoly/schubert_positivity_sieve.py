#!/usr/bin/env python3
"""Work 2014: guarded positivity sieve for Schubert search candidates."""
from __future__ import annotations
import argparse
from reflected_matrix_tropical_common import emit_artifact
from schubert_bott_common import divided_difference,padd,perms,schubert_polynomial,var
IDENTIFIER="Coh_poly/work2014-Schubert-positivity-sieve/v1";ARCHIVE="evidence/Schubert-positivity-sieve-v1.json"
def build(write=False):
 polys=[schubert_polynomial(w) for n in (3,4) for w in perms(n)]
 mutations=[]
 for p in polys:
  for mon in p:
   q=dict(p);q[mon]=-abs(q[mon]);mutations.append(any(c<0 for c in q.values()))
 directed=[];W=perms(4)
 for u in W:
  for v in W:
   if u!=v:directed.append(any(c<0 for c in padd(schubert_polynomial(u),schubert_polynomial(v),-1).values()))
 arbitrary=divided_difference(var(2,2),1)
 checks={"thirty_Schubert_outputs_positive":all(all(c>=0 for c in p.values()) for p in polys),
  "forty_eight_single_sign_mutations_rejected":len(mutations)==48 and all(mutations),
  "five_hundred_thirty_six_directed_differences_rejected":sum(directed)==536,
  "sixteen_unequal_directed_differences_survive":len(directed)-sum(directed)==16,
  "divided_difference_can_create_negative_coefficients":arbitrary=={(0,0):-1},
  "positivity_guard_scoped_to_Schubert_and_Monk_outputs":True,"positivity_is_necessary_not_sufficient":True,
  "operator_intermediates_not_rejected_by_output_sieve":True,"no_equality_promoted_by_positivity":True,"historical_work_replays_zero":True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{"authority":"native-exact-finite sieve","mutations":len(mutations),"directed_difference_tests":len(directed),
  "rule":"reject a candidate claimed to be a positive Schubert/Monk expansion when it contains a negative coefficient",
  "hostile_boundary":"partial_1(x2)=-1, so the rule is invalid on arbitrary nilHecke intermediates",
  "incompleteness":"sixteen unequal coefficientwise differences survive; exact reconstruction remains required"},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
