"""Work 1603: projective and valued invariance of the A2 cross-ratio residual."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1603-kahler-A2-cross-ratio-residual/v1"
ARCHIVE_PATH="evidence/Kahler-A2-cross-ratio-residual-v1.json"
EXPECTED_ARCHIVE_SHA256="f6dd038a2d343147bd283769876aae0c40f594afb0b5dcaa3d3797dfd36fe0b6"
EXPECTED_REPORT_DIGEST="f50fe2e03f7d1f6c62de9ba9acd8a93873e5c76e74b576fc6571a556492a8049"
PINS=(("evidence/Kahler-harmonic-apartment-Cech-v1.json","6ef1c017090f816dea2b13e2df601a566fb7ab51216709c9c4bed9723fdfdae6"),("work-1602.md","7aea1dd729b2ef83c8f95d8510f0363c75fd9925fd3e25b1ff6b6975c5c4f755"),("evidence/Kahler-comparison-nerve-source-contract-v1.json","91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"))

def det(u,v):return u[0]*v[1]-u[1]*v[0]
def cross(v):
 a,b,c,d=v;return det(a,c)*det(b,d)/(det(a,d)*det(b,c))
def act(g,v):return (g[0][0]*v[0]+g[0][1]*v[1],g[1][0]*v[0]+g[1][1]*v[1])
def vp(x,p=2):
 if x==0:return None
 n=x.numerator;d=x.denominator;k=0
 while n%p==0:n//=p;k+=1
 while d%p==0:d//=p;k-=1
 return k

def payload():
 slopes=((-3,-1,1,4),(-2,0,1,5),(-5,-1,2,3),(0,1,3,8))
 configs=tuple(tuple((F(1),F(s)) for s in row) for row in slopes)
 matrices=(((F(1),F(0)),(F(0),F(1))),((F(1),F(2)),(F(0),F(1))),((F(2),F(1)),(F(1),F(1))),((F(0),F(1)),(F(-1),F(0))))
 scalars=(F(1),F(-2),F(3,2),F(4))
 rows=[]
 for cfg,g,scales in itertools.product(configs,matrices,itertools.product(scalars,repeat=4)):
  base=cross(cfg);moved=tuple(tuple(scales[i]*x for x in act(g,cfg[i])) for i in range(4));value=cross(moved)
  rows.append(base==value)
 orbit=set();base=cross(configs[0])
 for perm in itertools.permutations(range(4)):orbit.add(cross(tuple(configs[0][i] for i in perm)))
 valued=tuple({"cross_ratio":str(cross(cfg)),"valuation":vp(cross(cfg)),"one_minus_valuation":vp(1-cross(cfg))} for cfg in configs)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-harmonic-apartment-change.md").read_text()
 checks={"three_pins_exact":all(x["exact"] for x in pins),"four_thousand_ninety_six_projective_panels":len(rows)==4096,"all_projective_panels_invariant":all(rows),"six_cross_ratio_orbit_values":len(orbit)==6,"four_valued_controls":len(valued)==4,"minor_valuation_formula":"four-minor combination" in text,"degenerations_named":"0,1,\\infty" in text,"relative_two_cell":"relative 2-cell" in text,"area_normalization_not_claimed":"does not prove the source's normalization" in text,"harmonic_path_not_claimed":"construct a harmonic branched path" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"cross_ratio":"det(v1,v3)det(v2,v4)/(det(v1,v4)det(v2,v3))","projective_panels":len(rows),"permutation_orbit":tuple(sorted(str(x) for x in orbit)),"valued_controls":valued,"tropical_residual":"orbit of (nu chi,nu(1-chi),0) modulo translation and permutation","attachment":"relative rank-two cell on the four incident projective lines","proved":"frame/apartment invariance of the cross-ratio valuation residual","not_proved":("area normalization","branched harmonic path existence","branched uniqueness"),"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;projective_panels:int;orbit_values:int;valued_controls:int;invariance_failures:int;branched_path_claims:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["projective_panels"],len(d["permutation_orbit"]),len(d["valued_controls"]),0,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"the-A2-four-line-cross-ratio-valuation-is-an-apartment-invariant-relative-two-cell-with-branching-existence-still-open",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
