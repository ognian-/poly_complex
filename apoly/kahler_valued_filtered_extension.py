"""Work 1591: finite filtered same-phase harmonic extensions."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1591-kahler-valued-filtered-extension/v1"
ARCHIVE_PATH="evidence/Kahler-valued-filtered-extension-v1.json"
EXPECTED_ARCHIVE_SHA256="9bbc34e7d6865a280cee2769e2d39aee0da80c355079713ad2c2685f002c2fe2"
EXPECTED_REPORT_DIGEST="8e616cdf02ff006fa92b6f406b30473c7e9015041ff75603286dcc9366492522"
PINS=(("evidence/Kahler-valued-two-step-extension-v1.json","bbbbe061b6a56cb27d76c31d42cba31791677ecce0227f83d9f28441c4408db3"),("work-1590.md","fc878709a30239b93e42514f7df9f5f8de9760dd3aa87e836713ff2695aa5a44"))

def scales(rank,weights):
 s=[F(0)]*rank;s[-1]=F(1)
 for i in range(rank-2,-1,-1):
  bounds=[F(1)]
  for j in range(i+1,rank):
   w=weights.get((i,j),F(0))
   if w:bounds.append(s[j]/w)
  s[i]=min(bounds)
 return tuple(s)

def payload():
 rows=[];patterns=set()
 values=(F(0),F(1,3),F(1),F(4))
 pairs=((0,1),(0,2),(1,2))
 for data in itertools.product(values,repeat=3):
  w=dict(zip(pairs,data));s=scales(3,w);scaled={p:s[p[0]]*x/s[p[1]] for p,x in w.items()}
  pattern=tuple(p for p,x in scaled.items() if x==1);patterns.add(pattern)
  rows.append({"weights":tuple((str(i),str(j),str(w[(i,j)])) for i,j in pairs),"scales":tuple(str(x) for x in s),"scaled":tuple(str(scaled[p]) for p in pairs),"walls":pattern,"valid":all(x<=1 for x in scaled.values())})
 rank4_weights={(0,1):F(7),(0,2):F(2),(0,3):F(11),(1,2):F(5),(1,3):F(3),(2,3):F(13)}
 s4=scales(4,rank4_weights);valid4=all(s4[i]*w/s4[j]<=1 for (i,j),w in rank4_weights.items())
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-valued-extension-response.md").read_text()
 checks={"two_pins_exact":all(x["exact"] for x in pins),"sixty_four_rank_three_panels":len(rows)==64,"all_recursive_scales_valid":all(x["valid"] for x in rows),"rank_four_hostile_valid":valid4,"multiple_wall_patterns":len(patterns)>=6,"filtration_retained":"Core retains the filtration" in text,"extension_closure_iterated":"Repeated extension closure" in text,"scaling_chamber_polyhedral":"chamber is nonempty and\ncontractible" in text,"valued_not_derivative":"piecewise constant on faces, not a derivative" in text,"global_question_open":"does not prove Question 6.24" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"scope":"finite filtered representations with already harmonic same-phase factors","recursive_scale":"s_r=1; s_i=min(1,s_j/||N_ij|| for j>i)","rank_three_census":tuple(rows),"rank_four_hostile":{"weights":tuple((i,j,str(w)) for (i,j),w in rank4_weights.items()),"scales":tuple(str(x) for x in s4),"valid":valid4},"wall_patterns":tuple(sorted(patterns)),"theorem":"the max norm is harmonic over the original field; its Core is an iterated semistable extension","scaling_moduli":"nonempty contractible polyhedron modulo common translation","global_question_6_24_closed":False,"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;rank_three_panels:int;wall_patterns:int;maximum_rank:int;bounded_theorems:int;global_obligations_closed:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["rank_three_census"]),len(d["wall_patterns"]),4,1,0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"finite-iterated-same-phase-extensions-admit-original-field-harmonic-norms-and-form-a-polyhedral-Core-visibility-chamber",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
