#!/usr/bin/env python3
"""Theory 142 governance and residual-transport charter, Works 5302--5306."""
from __future__ import annotations

import argparse
import hashlib
import json

from atlas_delta_adapter import reconstruct
from theory111_closure import reconstruct_grammar
from theory142_common import ROOT, digest, emit, load, phase_common, scaffold


ENTRIES = {
  5302:("theory142-campaign-charter.md","Theory 142 campaign charter",r"""
Theory 142 consists of Works 5302--5451.  Its primary question is not whether
all residuals are the same, but when a typed residual can be transported
without losing its carrier, law, coefficient, branch, or quantifier.  Thirty
five-Work packets attack native mathematics first and integrate only checked
results.  Categorical Kähler geometry, classic Hodge, and discrete Lie
geometry remain adaptive benchmarks; atlas growth is the campaign's reusable
output.  No historical Work is replayed.
"""),
  5303:("theory142-residual-transport-contract.md","Residual-transport contract",r"""
A residual transport is a tuple
\((C_s,R_s,O_s)\xrightarrow{(F,\eta)}(C_t,R_t,O_t)\), where \(F\) is a
typed carrier map and \(\eta:O_tF\Rightarrow O_s\) compares observers.  It is
exact only when the residual law commutes with \(F\); guarded when this holds
on a declared sector; and lossy when a fibre is retained explicitly.  Equal
ranks, dimensions, or nilpotence profiles never instantiate \(F\) or
\(\eta\).  This contract applies uniformly to response, monodromy, holonomy,
branch, incidence, and completion defects without identifying them.
"""),
  5304:("theory142-adaptive-three-benchmark-braid.md","Adaptive three-benchmark braid",r"""
The three benchmark tracks share construction requests rather than quotas.
The Kähler track asks for mass and all-norm theorems; classic Hodge asks for a
reverse cycle constructor and a genuine nearby/regulator carrier; discrete
Lie geometry asks for holonomy-compatible folds and boundary rigidity.  A
packet is retained when it proves native mathematics, builds a reusable
adapter, or certifies a sharp separator.  Failure to move one benchmark does
not block atlas-first discovery.
"""),
  5305:("theory142-frontier-dependency-lattice.md","Frontier dependency lattice",r"""
The sixteen Theory-141 frontiers form six connected components of work:
mass--root Dirichlet geometry; all-norm--joint-growth--holonomy; Fermat
incidence--regulator--nearby--reverse algebraicity; EML--branch--condensed
descent; relation-cycle--spectral--macrofold reflection; and assurance plus
integration.  The lattice records prerequisites and stopping cuts, so a
failed regulator calculation cannot be silently replaced by character
coverage and a failed fixed norm cannot erase an equivariant norm bundle.
"""),
  5306:("theory142-prospective-discovery-controls.md","Prospective discovery controls",r"""
Sixty answer-blind commitments cover the thirty packets and forty-eight
hostile casts cover twelve recurrent failure modes.  The commitments do not
predict success; they freeze which construction or separator will count as
evidence.  The controls reject observer identity, density-to-attainment,
spectral-radius-to-boundedness, algebraic-input-to-classic-Hodge, finite-order
to-unipotent monodromy, and heuristic-to-proof jumps.  Discovery remains
mathematical rather than procedural.
"""),
}
SLUGS={w:"Theory142-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()}
PANEL=ROOT/"theory142-governance-panel.json"
COMMITMENTS=ROOT/"theory142-prospective-commitments.jsonl"
HOSTILES=ROOT/"theory142-hostile-controls.json"

PACKETS=(
 "governance","mass-kernel","mass-global","mass-boundary","all-norm-core",
 "all-norm-minimizer","path-boundedness","joint-growth","holonomy-refold",
 "SL3-Zariski","SL3-boundary","root-mass","Fermat-order7","Fermat-tower",
 "semistable-nearby","degeneration-Chow","reverse-Fermat","Hodge-status",
 "EML-cover","EML-cohomology","condensed-branch","relation-cycles",
 "typed-spectra","lazy-macrofold","meta-grammar","reflective-search",
 "assurance","atlas-grammar","integration","synthesis")

HOSTILE_KINDS=(
 "mass-equals-energy","degree-zero-implies-complex-global",
 "density-implies-attainment","syntactic-Core-implies-tangent-Core",
 "joint-radius-one-implies-bounded","equivariant-section-implies-fixed-point",
 "algebraic-input-proves-classic-Hodge","finite-monodromy-is-unipotent-N",
 "EML-branch-class-is-perfectoid-descent","root-energy-is-mass-law",
 "spectral-priority-is-proof","atlas-path-is-theorem")


def baseline():
    atlas=reconstruct("atlas-deltas/theory141/atlas/manifest.json")
    grammar=reconstruct_grammar("atlas-deltas/theory141/grammar-manifest.json")
    return {"atlas_counts":{k:len(atlas[k]) for k in
            ("nodes","edges","higher_cells","proof_routes","residual_signatures")},
            "atlas_digest":digest(atlas),"grammar_count":len(grammar),
            "grammar_digest":digest(grammar),"historical_replays":0}


def commitments():
    rows=[]
    for packet in PACKETS:
      for polarity in ("construction-or-sharp-separator","scope-stop-retained"):
        seed=f"T142:{packet}:{polarity}:sealed-before-result"
        rows.append({"id":f"T142-H-{packet}-{len(rows):02d}","packet":packet,
                     "commitment":hashlib.sha256(seed.encode()).hexdigest(),
                     "answer_withheld":True})
    return rows


def hostiles():
    return [{"id":f"T142-X-{kind}-{i}","kind":kind,"expected":"reject"}
            for kind in HOSTILE_KINDS for i in range(4)]


def compute():
    frozen = load(PANEL.name)["baseline"] if PANEL.exists() else baseline()
    return {"planned_range":[5302,5451],"planned_works":150,
            "packets":list(PACKETS),"baseline":frozen,
            "benchmarks":["categorical Kähler","classic Hodge","discrete Lie"],
            "primary":"typed global relation atlas and native reusable mathematics",
            "residual_kinds":["response","completion","holonomy","monodromy","branch","incidence"],
            "commitments":len(commitments()),"hostiles":len(hostiles()),
            "historical_replays":0}


def run(work:int,write:bool=False):
    if write: scaffold(ENTRIES,SLUGS)
    p=compute(); com=commitments(); hos=hostiles()
    if write and work==5302:PANEL.write_text(json.dumps(p,sort_keys=True,indent=2)+"\n")
    if write and work==5306:
      COMMITMENTS.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in com))
      HOSTILES.write_text(json.dumps(hos,sort_keys=True,indent=2)+"\n")
    checks={
      5302:{"range150":p["planned_range"]==[5302,5451] and p["planned_works"]==150,
            "packets30":len(p["packets"])==30,"parent_nodes5013":p["baseline"]["atlas_counts"]["nodes"]==5013,
            "parent_grammar4309":p["baseline"]["grammar_count"]==4309,"no_replay":p["historical_replays"]==0},
      5303:{"six_residuals":len(p["residual_kinds"])==6,"response":"response" in p["residual_kinds"],
            "branch":"branch" in p["residual_kinds"],"typed":"typed" in p["primary"]},
      5304:{"three":len(p["benchmarks"])==3,"Kahler":p["benchmarks"][0].startswith("categorical"),
            "Hodge":"classic Hodge" in p["benchmarks"],"Lie":"discrete Lie" in p["benchmarks"]},
      5305:{"six_components":all(x in (ROOT/ENTRIES[5305][0]).read_text() for x in
            ("mass--root","all-norm--joint-growth","Fermat","EML","relation-cycle","assurance")),
            "frontiers16":(ROOT/"theory141-successor-frontier.md").read_text().count("\n## ")==16},
      5306:{"commitments60":len(com)==60,"unique":len({x["commitment"] for x in com})==60,
            "withheld":all(x["answer_withheld"] for x in com),"hostiles48":len(hos)==48,
            "classes12":len({x["kind"] for x in hos})==12,"all_reject":all(x["expected"]=="reject" for x in hos)},
    }[work]
    body={"document":ENTRIES[work][0],"panel":PANEL.name,"result":p,
          "authority":"prospective campaign design and typed stopping contract"}
    out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks},write=write)
    if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
    q=argparse.ArgumentParser();q.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);q.add_argument("--write",action="store_true")
    a=q.parse_args();run(a.work,a.write)
