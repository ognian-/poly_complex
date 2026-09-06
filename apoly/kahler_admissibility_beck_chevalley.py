"""Work 1563: quotient-kernel and polar Beck--Chevalley receipts."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1563-kahler-admissibility-Beck-Chevalley/v1"
ARCHIVE_PATH="evidence/Kahler-admissibility-Beck-Chevalley-v1.json"
EXPECTED_ARCHIVE_SHA256="ff01b948512f23a5a1486142342d24c4b02727a7767b3e4de93a6e521294237b"
EXPECTED_REPORT_DIGEST="451172c8221f9e7970c1aa19b771591093d2266c0aa31422d6ac8457712a57a7"
PINS=(("evidence/Kahler-positive-representation-pullback-v1.json","fa66e74c9b699e4b75dc13a935dba4711ce746e7e43f251613b0cdebd38cd71c"),("work-1562.md","f94cac70a11c1c191f161d1384e94cf86d27d492335234c127b82874e3655e1f"),("kahler-moment-admissibility.md","31fa5ca829e2ae9ef7f72667d0ad76fee3da6c9b48990dd5a319abe7f7d1d3c7"))

def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
def mv(a,x):return tuple(dot(r,x) for r in a)
def tr(a):return tuple(zip(*a))
def mm(a,b):return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))) for i in range(len(a)))
def inv2(a):
 d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
 return ((a[1][1]/d,-a[0][1]/d),(-a[1][0]/d,a[0][0]/d))

def payload():
 # Finite quotient model: K=<e3>, L carries K to K'=<e1+e3>.
 l=((F(1),F(0),F(1)),(F(0),F(1),F(0)),(F(0),F(0),F(1)))
 k=(F(0),F(0),F(1));kp=mv(l,k)
 annihilators=((F(1),F(0),F(0)),(F(0),F(1),F(0)))
 target_ann=((F(1),F(0),F(-1)),(F(0),F(1),F(0)))
 pullbacks=tuple(mv(tr(l),r) for r in target_ann)
 # Polar fixture C=positive quadrant; L2 diagonal positive.
 l2=((F(2),F(0)),(F(0),F(3)));linvstar=tr(inv2(l2));polar_generators=((F(-1),F(0)),(F(0),F(-1)))
 transformed_polar=tuple(mv(linvstar,r) for r in polar_generators)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-moment-admissibility.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"kernel_transport_exact":kp==(F(1),F(0),F(1)),"target_annihilates_target_kernel":all(dot(r,kp)==0 for r in target_ann),"pullback_annihilates_source_kernel":all(dot(r,k)==0 for r in pullbacks),"pullback_spans_source_annihilator":set(pullbacks)==set(annihilators),"polar_transport_exact":transformed_polar==((F(-1,2),F(0)),(F(0),F(-1,3))),"kernel_equality_criterion":"widetilde\\beta(K_P)=K_{P'}" in text,"four_strict_moves_routed":"four strict moves" in text,"metric_decorated_rank_skip_routed":"metric-decorated category" in text,"uncorrected_holdout_routed":"fails (KMA.9)" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"descent":"free lift maps relation-star-moment kernel into target kernel","isomorphism":"inverse lifts make kernel transport equality","representation_square":"quotient representation fibres form an exact pullback","polar":"(L C)^polar=L^{-star} C^polar for invertible L"},"finite_fixture":{"source_kernel":tuple(map(str,k)),"target_kernel":tuple(map(str,kp)),"target_annihilator":tuple(tuple(map(str,r)) for r in target_ann),"pullbacks":tuple(tuple(map(str,r)) for r in pullbacks),"transformed_polar":tuple(tuple(map(str,r)) for r in transformed_polar)},"routing":{"strict_moves":"exact","metric_rank_skip":"exact after metric choice","unweighted_duplicate":"fails at moment kernel"},"one_way_boundary":"kernel inclusion yields descent but neither inverse representation reflection nor polar equality","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;exact_squares:int;routed_sectors:int;polar_transfers:int;one_way_nonpromotions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),2,len(d["routing"]),1,2,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"one-kernel-equality-criterion-controls-star-moment-descent-representation-pullback-and-bidirectional-polar-obstruction-transfer",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
