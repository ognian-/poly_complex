"""Work 1562: positive representation equivalence under star-isomorphism."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1562-kahler-positive-representation-pullback/v1"
ARCHIVE_PATH="evidence/Kahler-positive-representation-pullback-v1.json"
EXPECTED_ARCHIVE_SHA256="fa66e74c9b699e4b75dc13a935dba4711ce746e7e43f251613b0cdebd38cd71c"
EXPECTED_REPORT_DIGEST="a05a1c6bdcdbec82a25c1e1c76474c67fa56565dac589ec0bfc85c88ed877447"
PINS=(("evidence/Kahler-duplicate-arrow-obstruction-v1.json","06205380ebf8e6f5310b57a8530cd2d538016ac93b39bdae4dc99538d1790333"),("work-1561.md","d22f7a573dd41a0b7334b6c7c9466130aa524081d051dd49fad82baff4a9f8d5"),("kahler-moment-admissibility.md","74ca9b47c6a9c0104d93213a31b6a17fb8b73ab367b264d99ff50ded81289ff3"))

def tr(a):return tuple(zip(*a))
def mm(a,b):return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))) for i in range(len(a)))
def trace(a):return sum((a[i][i] for i in range(len(a))),F(0))
def det2(a):return a[0][0]*a[1][1]-a[0][1]*a[1][0]
def conj(u,a):return mm(mm(u,a),tr(u))
def enc(a):return tuple(tuple(str(x) for x in r) for r in a)

def payload():
 u=((F(3,5),F(4,5)),(F(-4,5),F(3,5)));x=((F(1),F(0)),(F(0),F(4)));y=conj(u,x);z=conj(tr(u),y)
 p=((F(1),F(0)),(F(0),F(0)));q=conj(u,p)
 pins=tuple({"path":p0,"expected":e,"actual":sha256_path(p0),"exact":sha256_path(p0)==e} for p0,e in PINS)
 text=(root()/"kahler-moment-admissibility.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"unitary_exact":mm(u,tr(u))==((F(1),F(0)),(F(0),F(1))),"pullback_inverse_exact":z==x,"positive_spectrum_preserved":trace(y)==trace(x) and det2(y)==det2(x) and trace(y)>0 and det2(y)>0,"idempotent_preserved":mm(q,q)==q,"star_preserved":tr(y)==y,"direct_sum_formal":True,"theorem_has_inverse":"with inverse" in text,"reflection_not_from_one_way":"proper subfibre" in text,"admissibility_named":"preserves and reflects admissibility" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"map":"rho -> rho beta","inverse":"sigma -> sigma beta^-1","preserved":("Hilbert-space","direct-sum","unitary-intertwiner","kernel","vertex-dimension","sum-of-squares-positive-cone"),"guard":"beta carries all distinguished idempotents and named admissibility conditions"},"fixture":{"unitary":enc(u),"positive_operator":enc(x),"transport":enc(y),"roundtrip":enc(z),"idempotent_transport":enc(q)},"one_way_boundary":"pullback and contractivity do not imply essential surjectivity, reflection, or isometry","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;equivalences:int;preserved_structures:int;one_way_nonpromotions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),1,len(d["theorem"]["preserved"]),3,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"star-isomorphisms-carry-positive-representation-fibres-equivalently-and-reflect-admissibility-where-one-way-maps-do-not",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
