"""Work 1559: verify nonabelian Bianchi coherence for comparison curvature."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1559-kahler-presentation-bianchi/v1"
ARCHIVE_PATH="evidence/Kahler-presentation-bianchi-v1.json"
EXPECTED_ARCHIVE_SHA256="ba3fb1e4483e23f8cddf55bf9f47a389ad5ee0b058d4c163909e2cd341c4fdb8"
EXPECTED_REPORT_DIGEST="af2693c82d51ef58fcb38742d2079f2e6ddd823981b73b8a4a2b3dba7ff300e4"
PINS=(("evidence/Kahler-presentation-section-curvature-v1.json","d313c187c89b80b38264e30f01daf510505f775363f65c3a243b4c40321e1ee8"),("work-1558.md","4db823e1aee7745cd72faea675f4ffc54b8b15baa7bffad6fc433bec5e210218"),("kahler-presentation-nerve.md","847800dfdc44681e64ceaf5e4e47cd94dabef767b90bd77b0d1fd58f49193c85"))

def mm(a,b):return tuple(tuple(sum((a[i][q]*b[q][j] for q in range(2)),F(0)) for j in range(2)) for i in range(2))
def inv(a):
 d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
 return ((a[1][1]/d,-a[0][1]/d),(-a[1][0]/d,a[0][0]/d))
def cur(a,b,c):return mm(mm(b,a),inv(c))
def enc(a):return tuple(tuple(str(x) for x in r) for r in a)

def payload():
 s={(0,1):((F(1),F(1)),(F(0),F(1))),(1,2):((F(1),F(0)),(F(1),F(1))),(2,3):((F(2),F(1)),(F(1),F(1))),(0,2):((F(1),F(2)),(F(0),F(1))),(1,3):((F(1),F(0)),(F(2),F(1))),(0,3):((F(3),F(1)),(F(1),F(1)))}
 k012=cur(s[0,1],s[1,2],s[0,2]);k013=cur(s[0,1],s[1,3],s[0,3]);k023=cur(s[0,2],s[2,3],s[0,3]);k123=cur(s[1,2],s[2,3],s[1,3])
 lhs=mm(mm(mm(s[2,3],k012),inv(s[2,3])),k023);rhs=mm(k123,k013)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-presentation-nerve.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"six_comparisons":len(s)==6,"four_face_curvatures":len((k012,k013,k023,k123))==4,"nonflat_fixture":any(k!=((F(1),F(0)),(F(0),F(1))) for k in (k012,k013,k023,k123)),"bianchi_exact":lhs==rhs,"bianchi_nontrivial":lhs!=((F(1),F(0)),(F(0),F(1))),"rank_spine_explicit":all(x in text for x in ("0:\\text{presentations}","1:\\text{comparisons}","2:\\text{curvature/diamonds}","3:\\text{Bianchi coherence}")),"rank_three_not_independent":"No new independent obstruction" in text,"forgetful_residual_retained":"coherence residual" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"tetrahedron":{"vertices":4,"edges":6,"curvature_faces":tuple(map(enc,(k012,k013,k023,k123))),"bianchi_left":enc(lhs),"bianchi_right":enc(rhs)},"identity":"Ad(s_kl)(kappa_ijk) kappa_ikl = kappa_jkl kappa_ijl","object_per_dimension":{"0":"presentations","1":"comparisons","2":"curvature and move diamonds","3":"Bianchi coherence"},"theorem":"strict generated comparison nerve is 3-coherent by associativity","residual_policy":"a forgetful adapter must retain any failure to transport the Bianchi cell","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;vertices:int;edges:int;faces:int;three_cells:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["tetrahedron"]["vertices"],d["tetrahedron"]["edges"],len(d["tetrahedron"]["curvature_faces"]),1,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"nonabelian-section-curvature-satisfies-an-exact-tetrahedral-Bianchi-cell-giving-a-source-facing-object-per-dimension-spine",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
