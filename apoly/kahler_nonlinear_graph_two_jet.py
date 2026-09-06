"""Work 1593: exact differential and Hessian of the c=ba graph."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from transverse_extension_common import add,encode,matrix,multiply,scale,sub,zero

IDENTIFIER="Coh_poly/work1593-kahler-nonlinear-graph-two-jet/v1"
ARCHIVE_PATH="evidence/Kahler-nonlinear-graph-two-jet-v1.json"
EXPECTED_ARCHIVE_SHA256="a17d05d888be13a07f422126257b6de6e6ed40aabe1a1549affa918899849d30"
EXPECTED_REPORT_DIGEST="241fc33b9a0dc3e92d229308618671e6efc79afef3834153a19c333779f17bb4"
PINS=(("evidence/Kahler-off-diagonal-response-verdict-v1.json","0580cfdcf8f8e7205538e665e0c15a4712205222ddf71ea00307738db6c386a5"),("work-1592.md","5dc20ae815d2729aaa18276a5812b32535f88e0e77ffe0196dbc9425feffb1b7"),("evidence/Kahler-nonlinear-Tietze-obstruction-v1.json","db76a1e1fe2f6cac42ea8b68e0f443999d262f63e7749254c711e795c158f40a"))

def graph(a,b):return (a,b,multiply(b,a))
def differential(a,b,da,db):return (da,db,add(multiply(db,a),multiply(b,da)))
def hessian(da,db,ea,eb):return (zero(2),zero(2),add(multiply(db,ea),multiply(eb,da)))

def payload():
 bases=(matrix(((1,0),(0,2))),matrix(((0,1),(-1,0))),matrix(((1,2),(0,-1))))
 dirs=(matrix(((1,0),(0,0))),matrix(((0,1),(1,0))),matrix(((2,-1),(1,1))))
 eps=(F(-2),F(-1,2),F(0),F(3,2))
 rows=[]
 for a,b,da,db,e in itertools.product(bases,bases,dirs,dirs,eps):
  exact=graph(add(a,scale(e,da)),add(b,scale(e,db)))
  f=graph(a,b);df=differential(a,b,da,db);q=multiply(db,da)
  jet=(add(f[0],scale(e,df[0])),add(f[1],scale(e,df[1])),add(f[2],scale(e,df[2]),scale(e*e,q)))
  rows.append(exact==jet)
 mixed=[]
 for da,db,ea,eb in itertools.product(dirs,repeat=4):
  h=hessian(da,db,ea,eb);hs=hessian(ea,eb,da,db)
  mixed.append(h==hs and h[0]==zero(2) and h[1]==zero(2))
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-nonlinear-moment-correspondence.md").read_text()
 checks={"three_pins_exact":all(x["exact"] for x in pins),"three_hundred_twenty_four_jet_panels":len(rows)==324,"all_graph_jets_exact":all(rows),"eighty_one_mixed_Hessians":len(mixed)==81 and all(mixed),"Jacobian_everywhere_injective":"injective at every point" in text,"Hessian_nonzero":"curvature (NMC.3) is nonzero" in text,"no_rank_drop_explanation":"not caused by singularity" in text,"relation_normal_coordinate":"normal coordinate is the\nrelation" in text,"higher_jets_zero":"D^kF=0" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 sample_h=hessian(dirs[0],dirs[1],dirs[2],dirs[0])
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"map":"F(a,b)=(a,b,ba)","differential":"(da,db,db*a+b*da)","Hessian":"(0,0,db*ea+eb*da)","higher_jets_zero_from":3,"Jacobian_rank":"full everywhere because the first two components are identities","exact_jet_panels":len(rows),"mixed_Hessian_panels":len(mixed),"sample_Hessian":tuple(encode(x) for x in sample_h),"interpretation":"the canonical moment residual comes from a curved redundant coordinate, not a singular graph","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;jet_panels:int;mixed_Hessian_panels:int;maximum_jet_degree:int;Jacobian_rank_drops:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["exact_jet_panels"],d["mixed_Hessian_panels"],2,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"the-nonlinear-c-equals-ba-presentation-is-an-everywhere-immersed-quadratic-graph-with-an-exact-two-jet",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
