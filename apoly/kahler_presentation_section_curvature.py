"""Work 1558: exhibit and transport intrinsic comparison-section curvature."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1558-kahler-presentation-section-curvature/v1"
ARCHIVE_PATH="evidence/Kahler-presentation-section-curvature-v1.json"
EXPECTED_ARCHIVE_SHA256="d313c187c89b80b38264e30f01daf510505f775363f65c3a243b4c40321e1ee8"
EXPECTED_REPORT_DIGEST="8f76726ba97b0a200cffc8558321c0094cee446b348364a4e6e4a8c1e5de34fd"
PINS=(("evidence/Kahler-presentation-comparison-nerve-v1.json","273522690811e4b40f5256d67032a00df196c31e7ee92b01a90263bbf2fa0f8f"),("work-1557.md","8d200ca6c0e43c6675b41c4e60824a515926f6e8d2c0ec767f06d0aa4b4d7e2e"),("kahler-presentation-nerve.md","0bb468079be4880d05106473a75e27adcfa1d323c568f6d4583fc5850d5a5345"))

def mm(a,b):return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))) for i in range(len(a)))
def inv(a):
 d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
 return ((a[1][1]/d,-a[0][1]/d),(-a[1][0]/d,a[0][0]/d))
def eye():return ((F(1),F(0)),(F(0),F(1)))
def enc(a):return tuple(tuple(str(x) for x in row) for row in a)

def payload():
 s01=((F(1),F(1)),(F(0),F(1)));s12=((F(1),F(0)),(F(1),F(1)));s02=eye()
 k=mm(mm(s12,s01),inv(s02))
 t0=((F(2),F(0)),(F(0),F(1)));t1=((F(1),F(1)),(F(0),F(1)));t2=((F(1),F(0)),(F(1),F(1)))
 p01=mm(mm(t1,s01),inv(t0));p12=mm(mm(t2,s12),inv(t1));p02=mm(mm(t2,s02),inv(t0))
 kp=mm(mm(p12,p01),inv(p02));conj=mm(mm(t2,k),inv(t2))
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-presentation-nerve.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"curvature_nontrivial":k!=eye(),"factorization_exact":mm(k,s02)==mm(s12,s01),"gauge_conjugacy_exact":kp==conj,"flatness_gauge_invariant":(k==eye())==(kp==eye()),"curvature_target_is_automorphism":"operatorname{Aut}_*(B_{P_k})" in text,"full_path_functor_strict":"strictly compositional" in text,"observer_descent_guard":"observer is invariant" in text,"path_independence_not_assumed":"generally curved" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"fixture":{"s01":enc(s01),"s12":enc(s12),"s02":enc(s02),"curvature":enc(k),"gauge_curvature":enc(kp),"conjugated_curvature":enc(conj)},"theorem":"full path functor is strict; endpoint-section curvature is an intrinsic gauge-covariant automorphism","collapse_guard":"curvature identity or invariance of the requested observer","observers":("conjugacy-class","fixed-algebra","represented-trace-spectrum","positive-representation-action"),"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;fixtures:int;curvature_nonzero:int;gauge_conjugacy:int;observers:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),1,int(d["checks"]["curvature_nontrivial"]),int(d["checks"]["gauge_conjugacy_exact"]),len(d["observers"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"chosen-presentation-comparisons-carry-nontrivial-gauge-covariant-curvature-even-though-the-underlying-path-functor-is-strict",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
