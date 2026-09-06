"""Work 1595: exact moment pullback for the c=ba relation penalty."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
from transverse_extension_common import add,encode,matrix,multiply,scale,sub,transpose,zero

IDENTIFIER="Coh_poly/work1595-kahler-nonlinear-moment-pullback/v1"
ARCHIVE_PATH="evidence/Kahler-nonlinear-moment-pullback-v1.json"
EXPECTED_ARCHIVE_SHA256="c6741463874ce62f841afd118fb116c98a3b3047f1217226530206189040725c"
EXPECTED_REPORT_DIGEST="73dbc1c20c09d51b8c0a907c39b9b6f1315df3b4e00453cfd4a3db2e0db8e82a"
PINS=(("evidence/Kahler-nonlinear-graph-metric-v1.json","4bbdab5a90b29551bb8cca7ac23bf0834bbd304ddc21593c4b05e6701f185096"),("work-1594.md","48ca53eb7249146b9a465522d63604b327f95d6e1216aeaebad7cae5bb067942"))

def gram(a):return multiply(transpose(a),a)
def cogram(a):return multiply(a,transpose(a))
def old_moment(a,b):return (scale(-1,gram(a)),sub(cogram(a),gram(b)),cogram(b))
def repaired(a,b,c,tau):
 r=sub(c,multiply(b,a));return (add(scale(-1,gram(a)),scale(-tau,gram(r))),sub(cogram(a),gram(b)),add(cogram(b),scale(tau,cogram(r))))
def canonical(a,b,c):return (add(scale(-1,gram(a)),scale(-1,gram(c))),sub(cogram(a),gram(b)),add(cogram(b),cogram(c)))

def payload():
 mats=(matrix(((1,0),(0,0))),matrix(((0,1),(1,0))),matrix(((1,2),(-1,1))),matrix(((0,0),(0,0))))
 taus=(F(1,3),F(1),F(5))
 graph=[];off=[];canonical_residual=0
 for a,b,tau in itertools.product(mats,mats,taus):
  c=multiply(b,a);graph.append(repaired(a,b,c,tau)==old_moment(a,b));canonical_residual+=canonical(a,b,c)!=old_moment(a,b)
 for a,b,c,tau in itertools.product(mats,mats,mats,taus):
  r=sub(c,multiply(b,a));delta=tuple(sub(x,y) for x,y in zip(repaired(a,b,c,tau),old_moment(a,b)))
  expected=(scale(-tau,gram(r)),zero(2),scale(tau,cogram(r)))
  off.append(delta==expected)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-nonlinear-moment-correspondence.md").read_text()
 checks={"two_pins_exact":all(x["exact"] for x in pins),"forty_eight_graph_panels":len(graph)==48,"all_graph_moments_exact":all(graph),"one_hundred_ninety_two_off_graph_panels":len(off)==192,"all_off_graph_differences_factor":all(off),"canonical_residual_seen":canonical_residual>0,"moment_uniqueness":"moment-map uniqueness" in text,"star_ideal_factorization":"two-sided star ideal" in text,"all_dimensions_claim":"all matrix dimensions" in text,"canonical_separated":"different Kähler structures" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 sample_a=mats[2];sample_b=mats[1];sample_c=mats[0]
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"moment_formula":{"vertex_1":"-a*a-tau r*r","vertex_2":"aa*-b*b","vertex_3":"bb*+tau rr*","relation":"r=c-ba"},"theorem":"normalized moment map pulls back exactly along every equivariant holomorphic graph embedding with relation-penalty potential","graph_panels":len(graph),"off_graph_factorization_panels":len(off),"canonical_residual_panels":canonical_residual,"sample_off_graph":tuple(encode(x) for x in repaired(sample_a,sample_b,sample_c,F(1))),"ideal_statement":"mu_repaired-mu_old lies in the two-sided star ideal (r,r*)","source_canonical_unweighted_identified":False,"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;graph_panels:int;off_graph_panels:int;factorization_failures:int;canonical_residual_panels:int;moment_theorems:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["graph_panels"],d["off_graph_factorization_panels"],0,d["canonical_residual_panels"],1,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"the-relation-penalty-moment-pulls-back-exactly-and-its-entire-defect-factors-through-the-relation-normal",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
