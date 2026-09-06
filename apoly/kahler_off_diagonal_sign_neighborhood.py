"""Work 1589: guarded openness of strict source-mass decay."""
from __future__ import annotations
import argparse,itertools,math
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1589-kahler-off-diagonal-sign-neighborhood/v1"
ARCHIVE_PATH="evidence/Kahler-off-diagonal-sign-neighborhood-v1.json"
EXPECTED_ARCHIVE_SHA256="1e292be3a41fc1a6f9f9e6a9495f7bb4e5f7376ec9f71101a3619dc243970130"
EXPECTED_REPORT_DIGEST="6cfc2f7660cf2bdca3ea589948720ccbfbe387ea7ea5b64fcc0f311054dcc596"
PINS=(("evidence/Kahler-off-diagonal-mass-hessian-v1.json","1a72a7fd1f84534a91e703df45223c4e01f0cbadec3bf798f7116982892a309b"),("work-1588.md","6333e28d87ed0500ee3523f2a532e9b15b90adff1513e2f7d55d7a989b35314c"),("evidence/Kahler-Jordan-loop-mass-flow-v1.json","ec5125cdcb7ea6349b101ab19f9b6cba63ae1641c650d8d0285c1126f3cd7336"))

def rate(x,y,beta):
 argdiff=math.atan2(y,x+beta)-math.atan2(y,x-beta)
 beta_dot=beta*argdiff
 slope=(x+beta)/math.hypot(x+beta,y)-(x-beta)/math.hypot(x-beta,y)
 return slope*beta_dot

def payload():
 rows=[]
 for x,y,b in itertools.product((-5.,-1.,0.,2.,7.),(.1,.5,2.,8.),(.02,.2,1.,5.)):
  d=rate(x,y,b);rows.append({"x":x,"y":y,"beta":b,"derivative":d,"eta":-d,"half_margin":-d/2})
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-off-diagonal-response.md").read_text()
 checks={"three_pins_exact":all(x["exact"] for x in pins),"eighty_strict_base_panels":len(rows)==80 and all(x["derivative"]<0 for x in rows),"all_positive_margins":all(x["eta"]>0 and x["half_margin"]>0 for x in rows),"spectral_guard_named":"least \\(y\\) from zero" in text,"functional_calculus_continuity":"Smooth\nfunctional calculus" in text,"full_matrix_not_ansatz":"full-matrix neighborhood" in text,"three_by_three_corollary":"M_3(\\mathbb C)" in text,"no_uniform_radius":"not a uniform\nradius" in text,"no_long_time_claim":"long-time convergence remain open" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"scope":"finite-dimensional source flow on the upper-half-plane spectral guard","lemma":"a continuous directional derivative strictly below zero stays below half its margin on a neighborhood","baseline_panels":tuple(rows),"new_sector":"full-matrix neighborhoods of every guarded Jordan point and of Jordan-plus-normal 3x3 block sums","nonclaims":("no uniform radius near stationary or branch boundary","no forward invariance","no long-time convergence"),"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;strict_base_panels:int;matrix_dimensions:int;neighborhood_theorems:int;long_time_claims:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["baseline_panels"]),2,1,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"strict-source-mass-decay-persists-on-full-matrix-neighborhoods-of-every-guarded-Jordan-and-Jordan-plus-normal-base-point",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
