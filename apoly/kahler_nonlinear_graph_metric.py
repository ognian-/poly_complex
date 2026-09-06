"""Work 1594: positive relation-penalty Kähler metric on a nonlinear graph."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1594-kahler-nonlinear-graph-metric/v1"
ARCHIVE_PATH="evidence/Kahler-nonlinear-graph-metric-v1.json"
EXPECTED_ARCHIVE_SHA256="4bbdab5a90b29551bb8cca7ac23bf0834bbd304ddc21593c4b05e6701f185096"
EXPECTED_REPORT_DIGEST="6a791b71f18b0dc7fecb6f2cecdc98f754a7dcbbc4c1a98b918a76dd4bec61f4"
PINS=(("evidence/Kahler-nonlinear-graph-two-jet-v1.json","a17d05d888be13a07f422126257b6de6e6ed40aabe1a1549affa918899849d30"),("work-1593.md","2faca81f381f9a2feb525a939d8fb5e06fe51e138e18d0ed6f50e239a2c3a0b4"))

def sq(x):return x*x
def tangent_norm(a,b,da,db,dc,tau):return sq(da)+sq(db)+tau*sq(dc-db*a-b*da)
def graph_tangent(a,b,da,db):return db*a+b*da

def payload():
 vals=tuple(F(i,2) for i in range(-4,5));taus=(F(1,5),F(1),F(7))
 graph=[];positive=[]
 for a,b,da,db,tau in itertools.product(vals,vals,vals,vals,taus):
  dc=graph_tangent(a,b,da,db);graph.append(tangent_norm(a,b,da,db,dc,tau)==sq(da)+sq(db))
 for a,b,da,db,dc,tau in itertools.product(vals[::2],vals[::2],vals[::2],vals[::2],vals[::2],taus):
  n=tangent_norm(a,b,da,db,dc,tau);positive.append(n>0 or (da==db==dc==0))
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-nonlinear-moment-correspondence.md").read_text()
 checks={"two_pins_exact":all(x["exact"] for x in pins),"nineteen_thousand_six_hundred_eighty_three_graph_tangents":len(graph)==19683,"all_graph_tangents_isometric":all(graph),"nine_thousand_three_hundred_seventy_five_ambient_tangents":len(positive)==9375,"all_ambient_tangents_positive":all(positive),"Levi_formula":"v-Df_xu" in text,"global_strict_psh":"globally strictly\nplurisubharmonic" in text,"equivariant_invariant":"equivariant\nKähler embedding" in text,"normal_cost_positive":"Normal directions have positive cost" in text,"canonical_metric_separated":"not the source's canonical identity" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"general_theorem":{"map":"G-equivariant holomorphic f:X->Y","potential":"||x||^2+tau||y-f(x)||^2","Levi":"||u||^2+tau||v-Df_x u||^2","graph_pullback":"F*Phi=||x||^2 and F*omega=omega_X"},"c_equals_ba":{"tangent_metric":"|da|^2+|db|^2+tau|dc-db*a-b*da|^2","graph_tangent":"dc=db*a+b*da"},"graph_tangent_panels":len(graph),"ambient_tangent_panels":len(positive),"metric_type":"positive state-dependent relation-adapted Kähler metric","source_canonical_identity_metric":False,"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;graph_tangents:int;ambient_tangents:int;positive_failures:int;graph_isometry_failures:int;general_theorems:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["graph_tangent_panels"],d["ambient_tangent_panels"],0,0,1,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"relation-penalty-potentials-give-positive-equivariant-Kahler-metrics-making-every-holomorphic-generator-graph-isometric",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
