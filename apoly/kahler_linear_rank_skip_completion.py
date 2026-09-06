"""Work 1569: metric-decorated and Parseval rank-skip completion descent."""
from __future__ import annotations
import argparse
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1569-kahler-linear-rank-skip-completion/v1"
ARCHIVE_PATH="evidence/Kahler-linear-rank-skip-completion-v1.json"
EXPECTED_ARCHIVE_SHA256="768aa19490655ee3dccef612a9bb57a7409346d71ae7aa14c32ab6380157ed8e"
EXPECTED_REPORT_DIGEST="8b2f8d968ccb92834ad26c4b800c7834e83379d98e3d4ef743a9ef8e81392292"
PINS=(("evidence/Kahler-generated-presentation-theorem-v1.json","1d8765b13fe084f2b4fba5bcf9a075f86bcced7e59a6daa402d709b695c850f0"),("work-1568.md","b0db848d3c955f8abc45c91d7669ab8382489a4536d74eb8ba00fdadfcf8d449"),("evidence/Kahler-rank-skip-metric-fibre-v1.json","9726592128d049719d760cfb6690b24b75f6d1e68d5544d61c17cc4749dbdeb1"),("kahler-presentation-independence-sector.md","86a4b3c30ac8ebc3f1a48c87eeba00baa03e3c91a93496a9161ea62844eed554"))

def tr(a):return tuple(zip(*a))
def mm(a,b):return tuple(tuple(sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))) for i in range(len(a)))
def add(a,b):return tuple(tuple(a[i][j]+b[i][j] for j in range(len(a))) for i in range(len(a)))
def scale(c,a):return tuple(tuple(c*x for x in r) for r in a)
def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def inv2(a):
 d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
 return ((a[1][1]/d,-a[0][1]/d),(-a[1][0]/d,a[0][0]/d))
def enc(a):return tuple(tuple(str(x) for x in r) for r in a)

def repair(t,lam):
 tp=mm(inv2(mm(tr(t),t)),tr(t));w0=mm(tr(tp),tp);p=mm(t,tp)
 return add(w0,scale(lam,add(eye(len(t)),scale(F(-1),p))))

def payload():
 parseval=((F(1),F(0)),(F(0),F(3,5)),(F(0),F(4,5)))
 general=((F(1),F(0)),(F(0),F(1)),(F(1),F(1)));w1=repair(general,F(1));w2=repair(general,F(2))
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-presentation-independence-sector.md").read_text()
 checks={"four_pins_exact":all(p["exact"] for p in pins),"parseval_rank_skip":len(parseval)==3 and len(parseval[0])==2,"parseval_unweighted_exact":mm(tr(parseval),parseval)==eye(2),"general_not_parseval":mm(tr(general),general)!=eye(2),"general_repair_one":mm(mm(tr(general),w1),general)==eye(2),"general_repair_two":mm(mm(tr(general),w2),general)==eye(2),"repairs_distinct":w1!=w2,"repair_semantics_identical":mm(mm(tr(general),add(w1,scale(F(-1),w2))),general)==((F(0),F(0)),(F(0),F(0))),"completion_ladder":"universal\nseminorms" in text,"source_native_corollary":"source-native unweighted corollary" in text,"nonlinear_not_licensed":"without licensing general nonlinear" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"metric_decorated":"every full-column T and W>0 with T*WT=I gives completion equivalence","choice_independence":"all repair metrics induce the same moment after dependency quotient","source_unweighted":"rectangular Parseval T with T*T=I gives a source-native rank-changing move"},"fixtures":{"parseval":{"T":enc(parseval),"metric":"identity-3"},"general":{"T":enc(general),"W1":enc(w1),"W2":enc(w2)}},"advance":"strict source groupoid gains a fifth, rectangular-Parseval generator","nonclaim":"no nonlinear-generator or arbitrary-presentation theorem","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;rank_skip_fixtures:int;repair_metrics:int;new_source_generators:int;completion_equivalences:int;global_promotions:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["fixtures"]),2,1,2,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"metric-repaired-linear-rank-skips-descend-to-completion-and-rectangular-Parseval-frames-enlarge-the-source-native-generator-class",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
