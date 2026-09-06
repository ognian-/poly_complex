"""Work 1570: a minimal nonlinear canonical moment-lift obstruction."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1570-kahler-nonlinear-Tietze-obstruction/v1"
ARCHIVE_PATH="evidence/Kahler-nonlinear-Tietze-obstruction-v1.json"
EXPECTED_ARCHIVE_SHA256="db76a1e1fe2f6cac42ea8b68e0f443999d262f63e7749254c711e795c158f40a"
EXPECTED_REPORT_DIGEST="6f5f4e2856fc9abcac3a9c3394be98791628bbc1e6ce3bc90c65724c3c805a83"
PINS=(("evidence/Kahler-linear-rank-skip-completion-v1.json","768aa19490655ee3dccef612a9bb57a7409346d71ae7aa14c32ab6380157ed8e"),("work-1569.md","dae387aa9b341c5f67e82c95bc7339c0994dd6da70b8d8e1b6e26e566439bff1"),("kahler-presentation-independence-sector.md","22a97425804bd1fbc2190abbd4d5d059ce07470c9ace80e4dc6f3d1445d3836b"))

def tr(a):return tuple(zip(*a))
def mm(a,b):return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))) for i in range(len(a)))
def add(a,b):return tuple(tuple(a[i][j]+b[i][j] for j in range(len(a))) for i in range(len(a)))
def scale(c,a):return tuple(tuple(c*x for x in r) for r in a)
def comm(a):return add(mm(a,tr(a)),scale(F(-1),mm(tr(a),a)))
def enc(a):return tuple(tuple(str(x) for x in r) for r in a)

def payload():
 z=F(0);o=F(1)
 a=((z,z,z),(o,z,z),(z,z,z));b=((z,z,z),(z,z,z),(z,o,z));c=mm(b,a)
 old=add(comm(a),comm(b));res=comm(c);new=add(old,res)
 theta=((F(-1),z,z),(z,z,z),(z,z,o))
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-presentation-independence-sector.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"path_composition_c_equals_ba":c==((z,z,z),(z,z,z),(o,z,z)),"old_moment_exact":old==theta,"nonlinear_residual_nonzero":res==theta,"new_moment_fails_fixed_weight":new==scale(F(2),theta),"underlying_Tietze_relation":"relation \\(c=ba\\)" in text,"identity_lift_ruled_out":"does not descend" in text,"not_global_counterexample":"not a counterexample" in text,"state_dependent_Jacobian":"state-dependent Jacobian" in text,"three_reopening_routes":all(x in text for x in ("nonlinear metric","representation correspondence","different factorization"))}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"fixture":{"quiver":"1-a->2-b->3","weight":("-1","0","1"),"new_arrow":"c=ba","a":enc(a),"b":enc(b),"c":enc(c),"old_moment":enc(old),"residual":enc(res),"new_moment":enc(new)},"verdict":{"first_failed_rung":"canonical-moment-kernel-transport","identity_induced_lift":False,"abstract_star_isomorphism":"undecided","global_Conjecture_5_8":"open"},"reopening_routes":("state-dependent-Jacobian-metric","representation-correspondence","completion-factorization"),"advance":"arbitrary-presentation gap localized to nonlinear generator transport rather than completion","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;vertices:int;old_arrows:int;new_arrows:int;nonzero_residuals:int;reopening_routes:int;global_counterexamples:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),3,2,1,1,len(d["reopening_routes"]),0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"a-length-two-generator-stabilization-preserves-the-path-algebra-but-has-a-nonzero-canonical-moment-residual-localizing-the-global-gap-to-nonlinear-transport",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
