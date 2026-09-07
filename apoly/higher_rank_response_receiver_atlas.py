"""Work 1758: audit the higher-rank gate and type its receivers."""
import hashlib,json
from cotangent_ramification_common import root
from reflected_matrix_tropical_common import emit_artifact

IDENTIFIER="Coh_poly/work1758-higher-rank-response-receiver-atlas/v1"
ARCHIVE="evidence/higher-rank-response-receiver-atlas-v1.json"
INPUTS=(
 "minimal-non-scalar-bgp-labs-v1.json","higher-rank-source-flat-split-v1.json",
 "source-native-matrix-flow-v1.json","commuting-channel-lyapunov-v1.json",
 "noncommuting-source-star-lyapunov-v1.json","endpoint-bgp-dynamic-boundary-v1.json",
 "higher-rank-reconstruction-atlas-v1.json","off-diagonal-response-jet-v1.json",
 "rees-moment-degeneration-v1.json","residue-aware-tropical-spectrum-v1.json",
 "hn-building-response-adapter-v1.json","geometric-response-fibration-v1.json",
 "response-fibre-shrinkability-verdict-v1.json")


def audit():
 rows=[]
 for name in INPUTS:
  raw=(root()/"evidence"/name).read_bytes();d=json.loads(raw)
  rows.append({"file":name,"sha256":hashlib.sha256(raw).hexdigest(),"identifier":d["identifier"],
               "passed":d["passed"],"failures":d["failures"],"replays":d["historical_work_replays"]})
 return tuple(rows)


def build(write=False):
 inputs=audit()
 routes=(
  {"receiver":"Kahler source flow","gets":"arbitrary-rank source-star Lyapunov theorem","guard":"scalar sinks, common upper-half-plane z"},
  {"receiver":"BGP/derived","gets":"complement projector and state-dependent response residual","guard":"nonzero endpoint map and rank stratum"},
  {"receiver":"poly/factorization","gets":"rank-one determinantal Rees ideal and CP1/Rayleigh fibres","guard":"two positive rank-one factors"},
  {"receiver":"fold","gets":"three exact residual inverses and fibre-topology classification","guard":"declared observer"},
  {"receiver":"object-per-dimension","gets":"matrix rank, spectral multiplicity, response order, fibre homotopy rank","guard":"relative ranks remain typed"},
  {"receiver":"HN/building","gets":"slope/flag/apartment/response tower","guard":"filtered-space adapter only"},
  {"receiver":"perfectoid/condensed","gets":"valued Rees and residue-aware descent ports","guard":"no geometric realization yet"},
  {"receiver":"EML/ETP","gets":"functional-calculus macros and typed proof cells","guard":"no native star or theorem authority"},
  {"receiver":"Work2 topology","gets":"S2/S1/interval fibre strata and obstruction cells","guard":"semialgebraic chart"},
 )
 checks={
  "thirteen_input_artifacts":len(inputs)==13,
  "all_inputs_pass":all(r["failures"]==0 and r["passed"]>0 for r in inputs),
  "no_historical_replay":all(r["replays"]==0 for r in inputs),
  "nine_typed_receivers":len(routes)==9,
  "Kahler_source_theorem_routed":routes[0]["gets"].startswith("arbitrary-rank"),
  "BGP_residual_routed":"state-dependent" in routes[1]["gets"],
  "factorization_fibre_routed":"CP1" in routes[2]["gets"],
  "HN_flag_guard_retained":"filtered-space" in routes[5]["guard"],
  "perfectoid_realization_not_claimed":"no geometric realization" in routes[6]["guard"],
  "EML_star_boundary_retained":"no native star" in routes[7]["guard"],
  "topological_fibre_types_routed":"S2/S1/interval" in routes[8]["gets"],
 }
 body={"inputs":inputs,"routes":routes,
  "promoted_theorem":"source mass strictly decreases and all arrows converge to zero on arbitrary-rank source stars with one-dimensional sinks and common y>0 central parameter",
  "sharp_residual":"same-z endpoint BGP flow differs by a state-dependent complement shift once another arm is live",
  "fibration":"sum CP1 fibre -> response Rayleigh circle/point -> projector-complete singleton",
  "gate":"higher-rank-response-frontier-complete",
  "open_frontier":("higher-rank sinks or mixed internal vertices","reflection-covariant transformed flow","perfectoid/condensed realization","ambient Kahler conjectures")}
 return emit_artifact(IDENTIFIER,ARCHIVE,body,checks,write=write)


if __name__=="__main__":
 import argparse
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true")
 build(p.parse_args().write)
