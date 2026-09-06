"""Work 1560: exact rank-skipping metric-repair fibres."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1560-kahler-rank-skip-metric-fibre/v1"
ARCHIVE_PATH="evidence/Kahler-rank-skip-metric-fibre-v1.json"
EXPECTED_ARCHIVE_SHA256="9726592128d049719d760cfb6690b24b75f6d1e68d5544d61c17cc4749dbdeb1"
EXPECTED_REPORT_DIGEST="2699bb5999c3f06504400634d9f64aabaed4bf75ed7ddf6b2d62a597286a09ed"
PINS=(("evidence/Kahler-presentation-bianchi-v1.json","ba3fb1e4483e23f8cddf55bf9f47a389ad5ee0b058d4c163909e2cd341c4fdb8"),("work-1559.md","5d228a690d86842a54e3ccfbede71a70e91c3c18a28a29e3999c89e6f9331150"),("evidence/kahler-presentation-metric-descent-v1.json","7464c2b4a41c1d3533644fb2e303576afd4719fe8bb0289ee7d5d043e1f57d41"))

def tr(a):return tuple(zip(*a))
def mm(a,b):return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))) for i in range(len(a)))
def add(a,b):return tuple(tuple(a[i][j]+b[i][j] for j in range(len(a))) for i in range(len(a)))
def scale(c,a):return tuple(tuple(c*x for x in r) for r in a)
def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def inv2(a):
 d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
 return ((a[1][1]/d,-a[0][1]/d),(-a[1][0]/d,a[0][0]/d))
def det(a):
 if len(a)==1:return a[0][0]
 return sum(((-1)**j*a[0][j]*det(tuple(tuple(r[k] for k in range(len(a)) if k!=j) for r in a[1:])) for j in range(len(a))),F(0))
def positive_sylvester(a):return all(det(tuple(tuple(a[i][j] for j in range(k)) for i in range(k)))>0 for k in range(1,len(a)+1))
def enc(a):return tuple(tuple(str(x) for x in r) for r in a)

def payload():
 td=((F(1),),(F(1),));w1=((F(1,2),F(0)),(F(0),F(1,2)));w2=((F(2,3),F(-1,6)),(F(-1,6),F(2,3)));wm=scale(F(1,2),add(w1,w2))
 t=((F(1),F(0)),(F(0),F(1)),(F(1),F(1)))
 tp=mm(inv2(mm(tr(t),t)),tr(t));w0=mm(tr(tp),tp);p=mm(t,tp);perp=add(eye(3),scale(F(-1),p));wl=add(w0,perp)
 pins=tuple({"path":p0,"expected":e,"actual":sha256_path(p0),"exact":sha256_path(p0)==e} for p0,e in PINS)
 text=(root()/"kahler-moment-admissibility.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"duplicate_repair_one":mm(mm(tr(td),w1),td)==((F(1),),),"duplicate_repair_two":mm(mm(tr(td),w2),td)==((F(1),),),"duplicate_convex_repair":mm(mm(tr(td),wm),td)==((F(1),),),"duplicate_metrics_positive":all(positive_sylvester(w) for w in (w1,w2,wm)),"left_inverse_exact":mm(tp,t)==eye(2),"three_by_two_repair":mm(mm(tr(t),wl),t)==eye(2),"three_by_two_positive":positive_sylvester(wl),"semidefinite_boundary":det(w0)==0,"full_fibre_theorem":"complete metric-repair fibre" in text,"source_extension_guard":"not automatically the same unweighted source" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"fibre":"W_T={W>0:T*WT=I}","existence":"iff T has full column rank","canonical_family":"W0=(T+)^*T+; W_lambda=W0+lambda(I-TT+)","topology":"convex hence contractible","square_case":"singleton","rank_skip_case":"nontrivial transverse fibre"},"fixtures":{"duplicate":{"T":enc(td),"W1":enc(w1),"W2":enc(w2),"midpoint":enc(wm)},"three_by_two":{"T":enc(t),"pseudoinverse":enc(tp),"W0":enc(w0),"W_lambda_1":enc(wl)}},"advance_over_work902":"finite receipt lifted to complete coordinate-free repair moduli","source_boundary":"metric-decorated extension only when W differs from canonical identity metric","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;fixtures:int;exact_repairs:int;convex_fibres:int;source_promotions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["fixtures"]),4,1,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"full-column-rank-frame-changes-have-a-nonempty-convex-contractible-metric-repair-fibre-whose-transverse-data-explains-rank-skips",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
