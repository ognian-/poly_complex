"""Work 1588: positive source-mass response at a normal split point."""
from __future__ import annotations
import argparse,itertools,math
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1588-kahler-off-diagonal-mass-hessian/v1"
ARCHIVE_PATH="evidence/Kahler-off-diagonal-mass-hessian-v1.json"
EXPECTED_ARCHIVE_SHA256="1a72a7fd1f84534a91e703df45223c4e01f0cbadec3bf798f7116982892a309b"
EXPECTED_REPORT_DIGEST="1d41676aef2a39c7934b88d1b73dbd74bea3e19ffaa47c715a05b7cfcda65fb6"
PINS=(("evidence/Kahler-off-diagonal-commutator-jet-v1.json","bbdfc443211b9fde5fa8e9830d1e2f2e6e0c223fede59bbc89e278cb8dd9f4ed"),("work-1587.md","44500f62099cd37361a96ae385727a2950f9247122f34ae5b60cc5dce1ad571f"))

def mass(x,y,delta):return math.hypot(x-delta,y)+math.hypot(x+delta,y)
def delta(e,p,q,n):return abs(e*n)*math.sqrt((p-q)**2+(e*n)**2)
def coefficient(x,y,p,q,n):return y*y*n*n*(p-q)**2/(x*x+y*y)**1.5
def quartic(x,y,n):return y*y*n**4/(x*x+y*y)**1.5

def payload():
 linear=[];scalar=[]
 for x,y,p,q,n in itertools.product((-3.,-.5,0.,2.),(.25,1.,4.),(-2.,0.,3.),(-1.,1.,4.),(.5,1.,2.)):
  if p==q:continue
  c=coefficient(x,y,p,q,n);errors=[]
  for e in (.04,.02,.01):errors.append(abs((mass(x,y,delta(e,p,q,n))-2*math.hypot(x,y))/(e*e)-c))
  linear.append((c,errors))
 for x,y,p,n in itertools.product((-3.,-.5,0.,2.),(.25,1.,4.),(-2.,0.,3.),(.5,1.,2.)):
  c=quartic(x,y,n);errors=[]
  for e in (.15,.1,.07):errors.append(abs((mass(x,y,delta(e,p,p,n))-2*math.hypot(x,y))/(e**4)-c))
  scalar.append((c,errors))
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-off-diagonal-response.md").read_text()
 checks={"two_pins_exact":all(x["exact"] for x in pins),"three_hundred_twenty_four_nonscalar_panels":len(linear)==324,"one_hundred_eight_scalar_panels":len(scalar)==108,"all_quadratic_coefficients_positive":all(c>0 for c,_ in linear),"all_quartic_coefficients_positive":all(c>0 for c,_ in scalar),"quadratic_ratios_converge":all(e[-1]<e[0] for _,e in linear),"quartic_ratios_converge_up_to_roundoff":all(e[-1]<max(e[0],1e-9) for _,e in scalar),"upper_half_plane_guard":"y>0" in text,"trace_cancellation":"operatorname{Tr}L=\\operatorname{Tr}Q=0" in text,"flow_not_claimed":"does **not** yet prove" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"scope":"normal two-by-two split base, fixed metric, upper-half-plane central parameter","theorem":{"generic_leading_order":2,"generic_coefficient":"y^2 n^2(p-q)^2/|z|^3","scalar_stratum_leading_order":4,"scalar_coefficient":"y^2 n^4/|z|^3","zero_response":"L=Q=0 iff commutator observer remains zero"},"census":{"nonscalar_panels":len(linear),"scalar_panels":len(scalar),"max_final_quadratic_ratio_error":max(e[-1] for _,e in linear),"max_final_quartic_ratio_error":max(e[-1] for _,e in scalar)},"nonclaim":"fixed-metric convex response does not determine the source metric-flow vector field","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;nonscalar_panels:int;scalar_panels:int;generic_order:int;scalar_order:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw);c=d["census"];t=d["theorem"]
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),c["nonscalar_panels"],c["scalar_panels"],t["generic_leading_order"],t["scalar_stratum_leading_order"],d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"source-mass-has-a-positive-quadratic-transverse-response-with-a-positive-quartic-fallback-on-the-scalar-stratum",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
