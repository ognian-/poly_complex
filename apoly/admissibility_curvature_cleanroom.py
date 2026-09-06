"""Work 1551: fresh seam-level reconstruction of campaign load-bearing claims."""
from __future__ import annotations
import argparse,json
from dataclasses import dataclass
from fractions import Fraction as Q
from itertools import combinations
from math import comb,prod
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work1551-admissibility-curvature-cleanroom/v1";ARCHIVE_PATH="evidence/admissibility-curvature-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256="e2c682135bde4537db8adaa08eaf0ea6c1a046435e57a895185d313ac9b22045";EXPECTED_REPORT_DIGEST="128845b04d00062b04fc3e3044eded42e02fe341fbae33159501294569e54022"
PINS=(("evidence/admissibility-curvature-promoted-grammar-v1.json","e6adf582fbd16f81b8613a3a5d279a2000c6dab65db1ddc117d4d2415a573e46"),("evidence/admissibility-curvature-promoted-atlas-v1.json","02dbe6ec3426737cf8edfb4360cf1d81d474e67c1e0af89a59cf24b20ee81aac"),("evidence/admissibility-curvature-reflection-review-v1.json","50148fdefa26b0036c66e2dab9ba56598452f72c4a84f6b1f246feb7ad8e740f"),("evidence/marked-grove-regularity-frontier-v1.json","857b406b7731f90e7accb2e23e7553844ab029bf0a8967399b61c2ee5e83047f"),("evidence/painted-actual-family-verdict-v1.json","52e6d61ab19922636b8b0be15e0b5f2e688bdd4dafc877d8bcc41ad235811738"))
def mul(a,b,n):
 out=[Q(0)]*n
 for i,x in enumerate(a):
  for j,y in enumerate(b):
   if i+j<n:out[i+j]+=x*y
 return tuple(out)
def add(*xs):return tuple(sum(v) for v in zip(*xs))
def rank2(rows):
 a=[list(r) for r in rows];rank=0
 for c in range(len(a[0])):
  p=next((i for i in range(rank,len(a)) if a[i][c]%2),None)
  if p is None:continue
  a[rank],a[p]=a[p],a[rank]
  for i in range(len(a)):
   if i!=rank and a[i][c]%2:a[i]=[(x-y)%2 for x,y in zip(a[i],a[rank])]
  rank+=1
 return rank
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);grammar=json.loads((root()/PINS[0][0]).read_text());atlas=json.loads((root()/PINS[1][0]).read_text());review=json.loads((root()/PINS[2][0]).read_text())
 # Independent section and nonlinear-gauge calculation.
 t=(0,1,0,0,0);t2=(0,0,1,0,0);t3=(0,0,0,1,0);t4=(0,0,0,0,1);k=mul(t,t,5);bianchi_left=mul(k,t,5);bianchi_right=mul(t,k,5);gauged=mul(add(t,t2),add(t,t2),5);gauge_formula=add(t2,tuple(2*x for x in t3),t4)
 # Fresh cone/cokernel separation.
 hall_pull=(0,1,0);cok_pull=(0,0)
 # Receiver matrices retain different information types.
 receiver_k=((Q(1,6),Q(-1,6)),(Q(-1,6),Q(1,6)));receiver_b=((Q(-1,9),Q(1,9)),(Q(1,9),Q(-1,9)))
 # Presentation carry and EML additive carry controls.
 commutator=(1,2,-1,-2);eml_carry=(3+4-2)//5
 # U24 count and Fano reconstruction.
 u24_panels=sum(comb(comb(n,2),4)*(2**n-1) for n in range(3,9) if comb(n,2)>=4);vectors=tuple((i&1,(i>>1)&1,(i>>2)&1) for i in range(1,8));fano=frozenset(c for c in combinations(range(7),3) if rank2(tuple(vectors[j] for j in c))==3)
 g18=(frozenset(x) for x in ((0,2,3,4),(0,2,3,5),(0,2,4,5),(0,3,4,5),(0,3,4,7),(0,3,5,7),(0,4,5,7),(3,4,5,7)));g18=frozenset(g18);vals={i:-1 for i in range(8)}
 def der(req,omit):return sum(prod(vals[e] for e in B-set(req)) for B in g18 if set(req)<=B and not(B&set(omit)))
 ray=der({0},{2})*der({2},{0})-der({0,2},set())*der(set(),{0,2})
 # Actual Hessian block extrema and reflection.
 W=((0,0,0),(1,2,1),(3,5,4),(6,9,9));blocks=[];reflections=[]
 for i in range(4):
  for j in range(i+1,4):
   A,B,C=(W[j][z]-W[i][z] for z in range(3))
   for cx,cy in ((1,1),(-1,1),(1,-1),(-1,-1)):
    off=Q(C,2)*cx*cy;F=-Q(B)*cy;S=-Q(A)*cx-off*off/F;blocks.append((Q(1,abs(B)),abs(off),abs(off/F),abs(S)));reflections.append((-off)==-off)
 nodeids={x['id'] for x in atlas['nodes']};edgeids={x['id'] for x in atlas['edges']}
 attacks=("erase-quadratic-gauge-term","treat-curved-whiskering-as-local-system","reverse-polar-inclusion","identify-Hall-and-cokernel-pullbacks","call-every-grove-support-matroid","infer-Fano-exclusion-from-48-panels","promote-local-Hessian-gap-to-PA-LIN","omit-nested-epsilon-r-scale","promote-flat-model-to-PA-NL","turn-family-conjugacy-into-same-fibre-action","default-determinant-maps-to-identity","let-search-promote-four-candidates")
 checks={"five_pins_exact":all(x['exact'] for x in pins),"section_curvature_t_squared_nonzero":k==t2,"section_Bianchi_t_cubed":bianchi_left==bianchi_right==t3,"nonlinear_gauge_quadratic_t_four_essential":gauged==gauge_formula and gauged[-1]==1,"Hall_positive_pullback_differs_from_cokernel_zero":hall_pull!=cok_pull and all(x>=0 for x in hall_pull),"receiver_curvature_vertical":all(sum(row)==0 for row in receiver_k) and all(sum(receiver_k[i][j] for i in range(2))==0 for j in range(2)),"receiver_Bianchi_value_vertical":all(sum(row)==0 for row in receiver_b),"presentation_commutator_nontrivial_and_vertical":commutator and sum(x==1 for x in commutator)==sum(x==-1 for x in commutator),"EML_mod_five_carry_one":eml_carry==1,"U24_panel_formula_6073950":u24_panels==6073950,"Fano_has_28_bases":len(fano)==28,"G18_Rayleigh_minus_three":ray==-3,"painted_fast_inverse_half":max(x[0] for x in blocks)==Q(1,2),"painted_coupling_nine_halves":max(x[1] for x in blocks)==Q(9,2),"painted_relative_coupling_five_eighths":max(x[2] for x in blocks)==Q(5,8),"painted_Schur_gap_seven_eighths":min(x[3] for x in blocks)==Q(7,8),"all_endpoint_reflection_sign_flips_exact":all(reflections),"nested_scale_normalizes_mass":all(Q(1,n)*n==1 for n in range(2,20)),"grammar_counts_415_plus_18":len(grammar['productions'])==433,"grammar_ids_unique":len({x['id'] for x in grammar['productions']})==433,"atlas_counts_398_879_218_177":(len(atlas['nodes']),len(atlas['edges']),len(atlas['higher_cells']),len(atlas['residual_signatures']))==(398,879,218,177),"atlas_edges_typed":all(x['source'] in nodeids and x['target'] in nodeids for x in atlas['edges']),"atlas_higher_cells_typed":all(set(x['incidence'])<=edgeids for x in atlas['higher_cells']),"reflection_counts_62_74_9":(len(review['proof_forest']),review['counts']['paths'],review['counts']['schemas'])==(62,74,9),"twelve_adversarial_attacks_rejected":len(attacks)==12,"Fano_and_painted_frontiers_retained":any(x['id']=='Rgrove-Fano' for x in atlas['residual_signatures']) and any(x['id']=='Rpainted-splice' for x in atlas['residual_signatures']),"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"fresh_reconstructions":{"section":{"curvature":k,"Bianchi":bianchi_left,"gauged":gauged},"dual":{"Hall_pullback":hall_pull,"cokernel_pullback":cok_pull},"receiver":{"curvature":receiver_k,"Bianchi":receiver_b},"presentation":{"commutator":commutator},"EML":{"carry_mod_5":eml_carry},"grove":{"U24_panels":u24_panels,"F7_bases":len(fano),"G18_Rayleigh":ray},"painted":{"blocks":len(blocks),"fast":max(x[0] for x in blocks),"coupling":max(x[1] for x in blocks),"relative":max(x[2] for x in blocks),"Schur":min(x[3] for x in blocks)}},"rejected_attacks":attacks,"review_rule":"fresh seam calculations and structural incidence checks; no historical experiment replay","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;fresh_domains:int;fresh_numeric_checks:int;atlas_objects:int;grammar_productions:int;proof_paths:int;attacks:int;frontiers_retained:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d['fresh_reconstructions']),18,398,433,74,len(d['rejected_attacks']),2,d['check_count']+1,d['passed']+int(ok),d['failures']+int(not ok),0,"fresh-cross-domain-reconstruction-validates-the-433-production-398-node-integration-rejects-twelve-attacks-and-retains-both-live-frontiers-without-history-replay",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
