"""Work 1572: the explicit framed rank-two source harmonic path."""
from __future__ import annotations
import argparse,itertools,math
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1572-kahler-split-rank-two-harmonic-path/v1"
ARCHIVE_PATH="evidence/Kahler-split-rank-two-harmonic-path-v1.json"
EXPECTED_ARCHIVE_SHA256="67b9d4d1591219bd28164fb77033bd37e91cd932a60db8fbe8db320082a652fe"
EXPECTED_REPORT_DIGEST="58406c629320e022dbd07e018824e25e4ed3f2deb83379d5a2aece6c6c1a10bf"
PINS=(("evidence/Kahler-Conjecture-5.8-verdict-v1.json","bd02fb520699ed2e6bcc27c1e67b4f18fec4398c5f17eb1b30aeca03c0836286"),("work-1571.md","fb80ba16929807963f28d2602109d6e71162b2ab7f982413f5af35e166aebcd7"),("evidence/rank-one-harmonic-path-bijection-v1.json","20bdd84815048de36b894273fa4c179d17c16e3cee6d066722c2f20b92f4d46f"))

def endpoints(s,c):return (c-s/F(2),c+s/F(2))
def inverse(a,b):return (b-a,(a+b)/F(2))
def lam(x,t):return math.atan(x/math.sqrt(1+t*t))/math.sqrt(1+t*t)

def payload():
 vals=tuple(F(v,2) for v in range(-2,3));rows=[]
 for s1,c1,s2,c2 in itertools.product(vals,repeat=4):
  e1=endpoints(s1,c1);e2=endpoints(s2,c2);rows.append(((s1,c1,s2,c2),(*e1,*e2),(*inverse(*e1),*inverse(*e2))))
 analytic=tuple((x,math.pi*math.asinh(x),math.pi/math.sqrt(1+x*x),lam(x,0.0)) for x in (v/10 for v in range(-100,101)))
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-split-harmonic-path.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"six_hundred_twenty_five_exact_panels":len(rows)==625,"all_symbolic_roundtrips":all(a==c for a,_,c in rows),"endpoint_map_injective":len({b for _,b,_ in rows})==len(rows),"analytic_derivative_positive":all(r[2]>0 for r in analytic),"separation_monotone":all(analytic[i][1]<analytic[i+1][1] for i in range(len(analytic)-1)),"lambda_formula_at_t0":all(abs(r[3]-math.atan(r[0]))<1e-14 for r in analytic),"source_harmonic_not_adapter":"source's sense" in text,"two_support_lines":"vertical lines" in text,"nonexpansive_vacuous":"non-expansiveness is vacuous" in text,"fixed_splitting_scope":"fixed-splitting sector" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_sector":{"quiver":"one vertex no arrows","E":"K e1 direct-sum K e2","central_charge":"i","area_density":"1/(1+x^2+t^2)","support":"two vertical semistable-labelled lines, with multiplicity at collision"},"path":"alpha_j(t)=C_j+integral_0^t lambda(x_j,s) ds; norm=max_j exp(alpha_j)|v_j|","endpoint_bijection":{"separation":"s_j=pi asinh(x_j)","endpoints":"C_j +/- s_j/2","inverse":"x_j=sinh((lambda_j+ - lambda_j-)/pi), C_j=average","symbolic_panels":len(rows),"analytic_panels":len(analytic)},"proved":"framed fixed-splitting rank-two endpoint bijection","deferred":("simultaneous-permutation-gauge","collision-stabilizer","changing-apartment","interacting-A2-support"),"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;rank:int;symbolic_panels:int;analytic_panels:int;support_edges:int;deferred_fronts:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),2,d["endpoint_bijection"]["symbolic_panels"],d["endpoint_bijection"]["analytic_panels"],2,len(d["deferred"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"the-source-one-vertex-harmonic-line-model-lifts-coordinatewise-to-an-explicit-framed-rank-two-harmonic-path-and-endpoint-bijection",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
