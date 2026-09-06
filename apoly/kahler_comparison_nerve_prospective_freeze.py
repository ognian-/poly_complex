"""Work 1555: seal outcome-blind Kähler comparison laboratories."""
from __future__ import annotations
import argparse,json
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1555-kahler-comparison-nerve-prospective-freeze/v1"
ARCHIVE_PATH="evidence/Kahler-comparison-nerve-prospective-freeze-v1.json"
EXPECTED_ARCHIVE_SHA256="2e6d3560f1b772a3694331da6df1d380ace7c978e63de3aa347670fcabd47803"
EXPECTED_REPORT_DIGEST="5e4c7fa8d5f92b2999e5e57c3e8cfdda9cf165cae1418242ed28b6bacbc48e2a"
PINS=(("evidence/Kahler-comparison-nerve-source-contract-v1.json","91de396d1645b6f20aff0f1e54e14477398a26992791605ecd181e5d114a3f64"),("work-1554.md","e0b61242e9cdc2fd483247d4ea3f1a6fc042f14f2c957c06a3a728371e98b5b9"),("evidence/admissibility-curvature-promoted-grammar-v1.json","e6adf582fbd16f81b8613a3a5d279a2000c6dab65db1ddc117d4d2415a573e46"))
PRESENTATION_TRAIN=("rename","relation-ideal-regenerator","zero-arrow-star-stabilization","unitary-parallel-frame","generated-composite")
PRESENTATION_HOLDOUT=("nonunitary-parallel-frame","uncorrected-duplicate-arrow","nonlinear-path-substitution","cyclic-pro-Cstar","incompatible-weight")
SATELLITES={"harmonic-path":{"train":"generic-split-rank-two-apartment","holdout":"phase-collision-and-offdiagonal-coupling"},"mass-flow":{"train":"two-by-two-source-block","holdout":"nonnormal-three-by-three-block"},"non-Archimedean":{"train":"finite-split-thin-rank-one-sum","holdout":"nonsplit-extension"},"slicing":{"train":"finite-orthogonal-narrow-phase-generators","holdout":"one-nontrivial-extension"}}
OBSERVER_LADDER=("presented-algebra-and-ideal","star-moment-algebra","positive-representation-cone","universal-seminorm","completion-or-pro-Cstar-topology")
SEARCH_OPS=("typed-compose","section-curvature","Bianchi-coherence","adjoint-polar-transport","representation-pullback","residual-transfer","relative-nested-fold","harmonic-Jacobian-observer","rank-skipping-chart-incidence")

def payload():
 grammar=json.loads((root()/"evidence/admissibility-curvature-promoted-grammar-v1.json").read_text())
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-comparison-nerve-prospective-freeze.md").read_text()
 outcomes={x:"unobserved" for x in ("presentation","conjecture-5.8","conjecture-7.10","question-5.18","question-6.24","conjecture-3.4")}
 checks={"three_pins_exact":all(p["exact"] for p in pins),"baseline_433":len(grammar["productions"])==433,"five_presentation_train":len(PRESENTATION_TRAIN)==5,"five_presentation_holdout":len(PRESENTATION_HOLDOUT)==5,"train_holdout_disjoint":not set(PRESENTATION_TRAIN)&set(PRESENTATION_HOLDOUT),"four_satellites":len(SATELLITES)==4,"five_observer_rungs":len(OBSERVER_LADDER)==5,"nine_search_operations":len(SEARCH_OPS)==9,"all_outcomes_unobserved":set(outcomes.values())=={"unobserved"},"cost_fixed":all(x in text for x in ("one unit per production","two per","three per","five per")),"search_zero_authority":"zero authority" in text,"all_paths_retained":"All proof paths" in text,"no_history_replay":"historical Work is replayed" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"predecessor_grammar":{"path":PINS[2][0],"production_count":len(grammar["productions"]),"terminal_production":grammar["productions"][-1]["id"]},"presentation":{"train":PRESENTATION_TRAIN,"holdout":PRESENTATION_HOLDOUT},"satellites":SATELLITES,"observer_ladder":OBSERVER_LADDER,"search_operations":SEARCH_OPS,"route_cost":{"production":1,"new_guard":2,"completion_or_limit":3,"unsupported_source_jump":5},"ranking":("unsupported_source_jumps","unresolved_guards","route_cost","proof_length"),"outcomes":outcomes,"authority":"candidate-visibility-only-until-independent-proof","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;baseline_productions:int;train_cases:int;holdouts:int;satellites:int;checks:int;passed:int;failures:int;observed_outcomes:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["predecessor_grammar"]["production_count"],len(d["presentation"]["train"]),len(d["presentation"]["holdout"]),len(d["satellites"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),sum(v!="unobserved" for v in d["outcomes"].values()),0,"outcome-blind-presentation-and-four-satellite-laboratories-sealed-against-the-433-production-predecessor-grammar",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures or r.observed_outcomes:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
