"""Work 1681: freeze matrix/reflection/flow/tropical targets."""
from __future__ import annotations
import argparse,re
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work1681-reflected-matrix-tropical-prospective-freeze/v1"
ARCHIVE_PATH="evidence/reflected-matrix-tropical-prospective-freeze-v1.json"
PINS=(("evidence/reflected-matrix-tropical-incidence-charter-v1.json","35c489e0b150fc0e4c520098ce23d74de37e9f6b64761b7c1099c662708e69a7"),("evidence/reflected-matrix-tropical-source-model-contract-v1.json","7c7e02c10bbffdf10347e3cf824a374c2d9d383b7f7f4c3fd20fa603b0583a64"),("work-1680.md","70b7fc2ec3b2c1ede3949ff4b06d4046348d51e678f2762300f38e8f92957765"),("evidence/coxeter-lyapunov-incidence-promoted-grammar-v1.json","7eb2c8a6dc0bdb9cb86f3baf7222a35efdb6456948cba9119ca12d4802836840"),("evidence/coxeter-lyapunov-incidence-promoted-atlas-v1.json","92f5f50ad019751c21c3363f1d2414b403786f02d739762a4b0ae896bbd9b9a8"))
TARGET_CODES=tuple(f"M{i}" for i in range(1,8))+tuple(f"R{i}" for i in range(1,9))+tuple(f"L{i}" for i in range(1,10))+tuple(f"T{i}" for i in range(1,10))+tuple(f"X{i}" for i in range(1,6))+tuple(f"A{i}" for i in range(1,4))+tuple(f"S{i}" for i in range(1,6))
HOSTILES=("chain-right","chain-left","fork-source","fork-sink","one-live-arm","two-live-arms","same-norm-different-phase","same-spectrum-different-eigenline","same-diagonal-different-residual","sum-before-versus-after-commutator","middle-sink","middle-source","endpoint-sink","endpoint-source","zero-incoming-map","nonsurjective-BGP","changed-dimension-vector","negative-root-shift","Coxeter-square","braid-word","pure-braid-history","common-z","unequal-z","diagonal-metric-tangent","nondiagonal-metric-tangent","large-metric-ratio","small-metric-ratio","trivial-valuation","nontrivial-valuation","unique-initial","tied-initial","residue-cancellation","same-Newton-different-initial-ideals","balanced-fan","unbalanced-fan","tree-matroid","triangle-matroid","chain-ba","fork-conj-a-b","y-to-zero","three-arm-star")
QUERIES=("source-flat-cross-residual","orientation-BGP-root-derived","spectrum-projector-phase","source-mass-incidence-matrix","Rees-Groebner-tropical-characteristic","fork-interference-chain-composite","tropical-flow-HN-building","residual-fold-object-dimension","lineage-transfer","packet-Kahler-boundary")
OPERATIONS=("relative-fold","residual-transfer","idempotent-splitting","adjacency-flattening","matrix-functional-calculus","spectral-projection","response-jet","Rees-degeneration","coefficient-valuation","initial-ideal","Groebner-cone","Newton-polygon","tropical-balancing","Bergman-fan","BGP-kernel-cokernel","root-reflection","derived-lift","Coxeter-filler","braid-history-lift","incidence-boundary","Lyapunov-comparison","guarded-lineage-adapter")
def payload():
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);text=(root()/"reflected-matrix-tropical-prospective-freeze.md").read_text();rows=tuple(m.group(1) for line in text.splitlines() if (m:=re.match(r"\| ([MRLTXAS]\d+) \|",line)))
 checks={"five_pins_exact":all(x["exact"] for x in pins),"forty_six_targets":len(TARGET_CODES)==46,"target_rows_exact":rows==TARGET_CODES,"forty_one_hostiles":len(HOSTILES)==41,"ten_queries":len(QUERIES)==10,"twenty_two_operations":len(OPERATIONS)==22,"immutable":"immutable" in text and "no target may be\nedited" in text,"sharp_obstruction_closes":"sharp obstruction closes" in text,"search_zero_authority":"zero theorem authority" in text,"alternatives_retained":"not just a shortest path" in text,"no_history_replay":"No historical Work is replayed" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"targets":TARGET_CODES,"hostile_controls":HOSTILES,"queries":QUERIES,"allowed_search_operations":OPERATIONS,"grammar_size_at_freeze":561,"atlas_at_freeze":{"nodes":535,"edges":1092,"higher_cells":306,"residuals":253},"authority":"search ranks and retains; named proof or sharp scoped obstruction promotes","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})
@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;targets:int;hostiles:int;queries:int;operations:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);t=root()/ARCHIVE_PATH;c=not check_committed or(t.exists() and t.read_bytes()==raw);return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["targets"]),len(d["hostile_controls"]),len(d["queries"]),len(d["allowed_search_operations"]),d["check_count"]+1,d["passed"]+int(c),d["failures"]+int(not c),0,"forty-six-targets-frozen-before-native-matrix-tropical-outcomes",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
if __name__=="__main__":main()
