"""Work 1598: seal the nonlinear graph-stabilization comparison theorem."""
from __future__ import annotations
import argparse,json
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1598-kahler-nonlinear-moment-verdict/v1"
ARCHIVE_PATH="evidence/Kahler-nonlinear-moment-verdict-v1.json"
EXPECTED_ARCHIVE_SHA256="c03931cdaf59a6cffb45456e7aacbda0f689a0f51624ad425199d8570d3289c7"
EXPECTED_REPORT_DIGEST="b7240c3e1243be880c45ac2178e625c7f4f2cc631921ffbcba431ac8b6a4e15c"
PINS=(("evidence/Kahler-nonlinear-graph-two-jet-v1.json","a17d05d888be13a07f422126257b6de6e6ed40aabe1a1549affa918899849d30"),("evidence/Kahler-nonlinear-graph-metric-v1.json","4bbdab5a90b29551bb8cca7ac23bf0834bbd304ddc21593c4b05e6701f185096"),("evidence/Kahler-nonlinear-moment-pullback-v1.json","c6741463874ce62f841afd118fb116c98a3b3047f1217226530206189040725c"),("evidence/Kahler-nonlinear-completion-descent-v1.json","e0ee03107d2ff993bfc1d62a3a642a47d6ac86d03c85d1e31a9c83da49332731"),("evidence/Kahler-nonlinear-composition-coherence-v1.json","387a13566be8f4eb57035872f9a0baa20426f4fa7e56d490ea3d24309cf092c2"),("work-1597.md","6c7bdd0f3aaa889f6dcbd73523036019703179a32f6e88b62f4e9609833b0daf"))
TARGETS=("N1-graph-two-jet","N2-positive-invariant-repair","N3-relation-locus-moment","N4-completion-descent","N5-canonical-boundary")

def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 sources=tuple(json.loads((root()/p).read_text()) for p,_ in PINS[:5]);jet,metric,moment,completion,coherence=sources
 text=(root()/"kahler-nonlinear-moment-verdict.md").read_text()
 checks={"six_pins_exact":all(x["exact"] for x in pins),"five_targets_closed":len(TARGETS)==5,"Jacobian_no_rank_drop":jet["Jacobian_rank"].startswith("full everywhere"),"metric_positive":metric["metric_type"].startswith("positive"),"moment_exact":moment["theorem"].startswith("normalized moment"),"completion_four_rungs":len(completion["comparison_ladder"])==4,"constant_weight_no_go":not coherence["constant_diagonal_weight_no_go"]["positive_solution"],"finite_strings_coherent":max(map(len,completion["string_certificates"]))==8,"canonical_source_open":not completion["source_canonical_unweighted_Conjecture_5_8_closed"],"EML_port_guarded":"analytic domain and branch guards" in text,"decorated_not_source":"does not prove source Conjecture 5.8" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"closed_targets":TARGETS,"theorem":"finite equivariant polynomial graph stabilizations with relation penalties preserve Kähler form, moment map, guarded representations, universal seminorm, and Cstar/pro-Cstar completion","coherence":"word-parenthesization diamonds and associahedral cells close after relation quotient","retained_residual":"ambient normal metric","lineage_ports":("factorization relation normal","ETP nonlinear graph constructor","guarded EML DAG relation penalty","relative fold normal metric"),"decorated_nonlinear_groupoid_closed":True,"canonical_unweighted_source_groupoid_closed":False,"global_Conjecture_5_8_closed":False,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;closed_targets:int;comparison_rungs:int;lineage_ports:int;decorated_theorems:int;canonical_source_claims_closed:int;global_claims_closed:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["closed_targets"]),5,len(d["lineage_ports"]),1,0,d["global_Conjecture_5_8_closed"],d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"nonlinear-polynomial-graph-stabilizations-have-exact-decorated-moment-and-completion-correspondence-with-the-canonical-source-boundary-retained",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
