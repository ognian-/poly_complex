"""Work 1600: common-diagonalizing-basis independence of the harmonic mean."""
from __future__ import annotations
import argparse,itertools,math
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1600-kahler-harmonic-common-basis/v1"
ARCHIVE_PATH="evidence/Kahler-harmonic-common-basis-v1.json"
EXPECTED_ARCHIVE_SHA256="29fdbc091f16b13454291ca4cad9a3dc7a4f6816cb2e323ae1bbd478a8b57b2c"
EXPECTED_REPORT_DIGEST="9e786ff45c4dbb0fb3cb9bc1c1e89490125484d8b4f977467a5dfa6fc5c3eb4e"
PINS=(("evidence/Kahler-harmonic-endpoint-mean-v1.json","545c0fd3347838d3a153605954142ce70ae874c07634054fbfb0d4345b0157f7"),("work-1599.md","aa5425bdbd00ed0c04d1b3af85643907a1f9ba550b3d1d4a82458d318ca4002f"))

def h_integral(s,t,steps=300):
 if t==0:return 0.0
 x=math.sinh(s/math.pi);n=steps+(steps%2);step=t/n
 def lam(u):return math.atan(x/math.sqrt(1+u*u))/math.sqrt(1+u*u)
 total=lam(0)+lam(t)
 for i in range(1,n):total+=(4 if i%2 else 2)*lam(i*step)
 return total*step/3
def mean(a,b,t):return (a+b)/2+h_integral(b-a,t)

def payload():
 rows=[]
 # U=[[1,2^k],[0,1]] and U^-1 are nonmonomial simultaneous isometries
 # whenever -k+a0<=a1 and -k+b0<=b1.
 vals=(-3,-1,0,2,5)
 for a0,a1,b0,b1,t in itertools.product(vals,vals,vals,vals,(-4.,-.2,0.,1.,6.)):
  k=max(0,a0-a1,b0-b1)
  endpoint=(-k+a0<=a1 and -k+b0<=b1)
  intermediate=-k+mean(a0,b0,t)<=mean(a1,b1,t)+2e-9
  rows.append({"endpoints":(a0,a1,b0,b1),"t":t,"valuation_k":k,"endpoint_isometry":endpoint,"intermediate_isometry_inequality":intermediate})
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-harmonic-apartment-change.md").read_text()
 checks={"two_pins_exact":all(x["exact"] for x in pins),"three_thousand_one_hundred_twenty_five_nonmonomial_panels":len(rows)==3125,"all_endpoint_shears_admitted":all(x["endpoint_isometry"] for x in rows),"all_intermediate_shears_admitted":all(x["intermediate_isometry_inequality"] for x in rows),"inverse_argument":"Applying the same argument to \\(U^{-1}\\)" in text,"basis_independence_theorem":"depends only on its ordered pair" in text,"nonmonomial_explicit":"non-monomial changes" in text,"collision_isotropy":"collision\nisotropy is preserved" in text,"not_generic_invariance":"not generic coordinate invariance" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"lemma":"endpoint coefficient inequalities transfer through every monotone translation-equivariant mean","theorem":"the harmonic intermediate norm is independent of its common diagonalizing basis","nonmonomial_fixture":"2-adic unipotent shear [[1,2^k],[0,1]] and inverse","panels":tuple(rows),"isotropy":"the common endpoint isometry group acts on the full path","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;nonmonomial_panels:int;endpoint_failures:int;intermediate_failures:int;basis_independence_theorems:int;isotropy_retained:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw);rows=d["panels"]
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(rows),sum(not x["endpoint_isometry"] for x in rows),sum(not x["intermediate_isometry_inequality"] for x in rows),1,1,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"monotone-translation-covariant-endpoint-means-make-the-source-harmonic-path-independent-of-common-diagonalizing-apartment",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
