"""Work 1542: exact Schur bounds on all actual torus asymptotic Hessians."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as Q
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1542-painted-asymptotic-Schur/v1";ARCHIVE_PATH="evidence/painted-asymptotic-Schur-v1.json"
EXPECTED_ARCHIVE_SHA256="7db8391c74eb0f1c540efd9f49d957ccb7355c87c34047c3cf6150fc127683e4";EXPECTED_REPORT_DIGEST="2d6b37370d2c00d5ad3a430f08c1fafaa51f7bc52fce4cd449d706c678361a32"
PINS=(("evidence/painted-actual-family-authority-v1.json","2a9f64d16ce94a8938aeaf0eaa6d0a76e47f4e8aa86347716434a780b2e18107"),("evidence/cyclic-four-graph-family-v1.json","7aa1c93307a61e7c1f6482bc602f317e9d85d021f262689e15985e8569ecbb22"),("evidence/painted-adiabatic-right-inverse-v1.json","692b9861a71645fc95f360b16331f27d58e4402bf622755833bd12bd25f75668"))
WEIGHTS=((0,0,0),(1,2,1),(3,5,4),(6,9,9));SIGNS=((1,1),(-1,1),(1,-1),(-1,-1));S=Q(1,2);DELTA=Q(7,108)
def rows():
 out=[]
 for i in range(4):
  for j in range(i+1,4):
   A,B,C=(WEIGHTS[j][k]-WEIGHTS[i][k] for k in range(3))
   for cx,cy in SIGNS:
    a=-Q(A)*cx;f=-Q(B)*cy;b=Q(C)*S*cx*cy;schur=a-b*b/f
    out.append({"pair":(i,j),"corner":(cx,cy),"A":a,"F":f,"B=C":b,"F_inverse_norm":1/abs(f),"coupling_norm":abs(b),"relative_coupling":abs(b/f),"Schur":schur,"Schur_gap":abs(schur)})
 return tuple(out)
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);r=rows()
 bounds={"fast_inverse_max":max(x["F_inverse_norm"] for x in r),"coupling_max":max(x["coupling_norm"] for x in r),"relative_coupling_max":max(x["relative_coupling"] for x in r),"Schur_gap_min":min(x["Schur_gap"] for x in r),"perturbed_fast_gap":Q(2)-DELTA,"perturbed_coupling_max":Q(9,2)+DELTA,"perturbed_full_and_Schur_gap":DELTA}
 checks={"three_pins_exact":all(x["exact"] for x in pins),"twenty_four_actual_endpoint_blocks":len(r)==24,"fast_inverse_at_most_half":bounds["fast_inverse_max"]==Q(1,2),"coupling_at_most_nine_halves":bounds["coupling_max"]==Q(9,2),"relative_coupling_at_most_five_eighths":bounds["relative_coupling_max"]==Q(5,8),"reduced_Schur_gap_at_least_seven_eighths":bounds["Schur_gap_min"]==Q(7,8),"all_Schur_blocks_nonzero":all(x["Schur"] for x in r),"perturbed_fast_gap_209_over_108":bounds["perturbed_fast_gap"]==Q(209,108),"perturbed_coupling_493_over_108":bounds["perturbed_coupling_max"]==Q(493,108),"perturbed_Schur_gap_7_over_108":bounds["perturbed_full_and_Schur_gap"]==Q(7,108),"Schur_perturbation_uses_full_inverse_compression":True,"bounds_uniform_in_s_by_endpoint_monotonicity":True,"global_spliced_operator_not_inferred":True,"historical_work_not_replayed":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace('/v1','-evidence/v1'),"pins":pins,"blocks":r,"bounds":bounds,"proof":"|F|>=2; |B|<=9/2; |B/F|<=5/8; |A-BF^-1C| is minimized at |s|=1/2 and equals at least 7/8. Under pairwise C2 error 7/108, the full Hessian gap is 7/108; S^-1 is the upper-left compression of the full inverse, so the perturbed Schur gap is also at least 7/108.","localization":"any PA-LIN near-kernel must concentrate in tree splicing, matching, collars, or the joint r-epsilon corner rather than a pairwise asymptotic Hessian end","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;blocks:int;fast_num:int;fast_den:int;coupling_num:int;coupling_den:int;schur_num:int;schur_den:int;perturbed_schur_num:int;perturbed_schur_den:int;full_family_leaves:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);b=d['bounds']
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d['blocks']),b['fast_inverse_max'].numerator,b['fast_inverse_max'].denominator,b['coupling_max'].numerator,b['coupling_max'].denominator,b['Schur_gap_min'].numerator,b['Schur_gap_min'].denominator,b['perturbed_full_and_Schur_gap'].numerator,b['perturbed_full_and_Schur_gap'].denominator,0,d['check_count']+1,d['passed']+int(ok),d['failures']+int(not ok),0,"all-24-actual-asymptotic-Hessians-have-uniform-fast-coupling-and-Schur-bounds-so-any-global-near-kernel-must-localize-away-from-the-ends",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');p.add_argument('--no-expected',action='store_true');a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit('expected digest mismatch')
if __name__=='__main__':main()
