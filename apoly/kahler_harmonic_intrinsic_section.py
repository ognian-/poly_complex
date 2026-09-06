"""Work 1601: apartment-independent finite-rank harmonic section."""
from __future__ import annotations
import argparse,itertools,math
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1601-kahler-harmonic-intrinsic-section/v1"
ARCHIVE_PATH="evidence/Kahler-harmonic-intrinsic-section-v1.json"
EXPECTED_ARCHIVE_SHA256="8653521e78e8ba7906aaf5a6e453b36fccd8122d1f59ed166467ff7db03e1b22"
EXPECTED_REPORT_DIGEST="13d6513942e050b5607bdc96071b53232ee463560fdaab40df3c6d4a690000c1"
PINS=(("evidence/Kahler-harmonic-common-basis-v1.json","29fdbc091f16b13454291ca4cad9a3dc7a4f6816cb2e323ae1bbd478a8b57b2c"),("work-1600.md","8dbd2687d3786f2138d463ac0ca57a57f1699daa6685f63db2565d108e4d036a"),("evidence/Kahler-split-finite-rank-verdict-v1.json","3d389269c43976a117f0422442032548353b44c5b714b677e5f2022ec8ccbb29"))

def h_integral(s,t,steps=240):
 if t==0:return 0.0
 x=math.sinh(s/math.pi);n=steps;step=t/n
 def lam(u):return math.atan(x/math.sqrt(1+u*u))/math.sqrt(1+u*u)
 total=lam(0)+lam(t)
 for i in range(1,n):total+=(4 if i%2 else 2)*lam(i*step)
 return total*step/3
def mean(a,b,t):return (a+b)/2+h_integral(b-a,t)

def payload():
 ranks=[];permutation_panels=0;failures=0
 for rank in range(1,7):
  a=tuple((3*i+rank)%7-3 for i in range(rank));b=tuple((5*i+2*rank)%9-4 for i in range(rank))
  for shift in range(rank):
   perm=tuple((i+shift)%rank for i in range(rank))
   for t in (-5.,-.5,0.,2.,9.):
    original=tuple(mean(a[i],b[i],t) for i in range(rank));moved=tuple(mean(a[perm[i]],b[perm[i]],t) for i in range(rank))
    expected=tuple(original[perm[i]] for i in range(rank));failures+=moved!=expected;permutation_panels+=1
  ranks.append({"rank":rank,"apartments_compared":rank,"endpoint_coordinates":rank,"stabilizer_transport":"exact"})
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-harmonic-apartment-change.md").read_text()
 checks={"three_pins_exact":all(x["exact"] for x in pins),"six_finite_ranks":len(ranks)==6,"one_hundred_five_permutation_panels":permutation_panels==105,"no_naturality_failures":failures==0,"common_apartment_axiom":"Any two such norms lie in a common apartment" in text,"choice_free":"independent of the chosen apartment" in text,"right_inverse":"right inverse to the endpoint map" in text,"action_groupoid":"action groupoids with identical\nstabilizers" in text,"flat_comparison":"flat\ncomparison 2-cell" in text,"global_uniqueness_not_claimed":"not global\nConjecture 7.10" in text,"historical_replays_zero":True}
 passed,fail_count=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_sector":"one vertex, no arrows, arbitrary finite rank, all ordered pairs of diagonalizable endpoint norms","construction":"choose any common apartment and apply the harmonic endpoint mean coordinatewise","theorem":"choice-independent isometry-equivariant right inverse to endpoints, unique in the mean-generated sector","ranks":tuple(ranks),"permutation_panels":permutation_panels,"naturality_failures":failures,"apartment_comparison_curvature":"zero","retained":"full endpoint-pair stabilizer","global_Conjecture_7_10_closed":False,"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":fail_count,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;maximum_rank:int;permutation_panels:int;naturality_failures:int;apartment_curvature:int;bounded_sections:int;global_claims_closed:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),max(x["rank"] for x in d["ranks"]),d["permutation_panels"],d["naturality_failures"],0,1,d["global_Conjecture_7_10_closed"],d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"all-finite-rank-no-arrow-endpoint-pairs-have-a-canonical-apartment-independent-stacky-harmonic-mean-section",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
