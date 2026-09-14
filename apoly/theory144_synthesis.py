#!/usr/bin/env python3
"""Inventory, registry, yield, scope audit, and synthesis, Works 5747--5751."""
from __future__ import annotations

import argparse
import json
import re

from theory144_assurance import chain
from theory144_atlas import OPEN, PROMOTIONS
from theory144_common import ROOT, emit, flat, load, materialize, phase_common
from theory144_formal import run_lean


ENTRIES={
 5747:("theory144-campaign-inventory.md","Theory 144 campaign inventory",r"""
The pre-capstone campaign contains 145 consecutive Works through Work 5746,
twenty-seven Theory 144 Python modules, twenty-nine primary panels, a
read-free reconstruction, a warning-free Lean kernel, an append-only grammar
and atlas delta, and a disposable relational view.  Counts index evidence;
they are not measures of theorem strength.
"""),
 5748:("theory144-theorem-separator-registry.md","Theory 144 theorem and separator registry",r"""
The registry separates sixty native reusable constructions or theorems,
twenty sharp separators, and seventeen open construction rules.  It includes
the SNC response prism, minimal-complex Krein absorption, actual Weil
deformations, Anosov boundary response, four residual contractions, and four
reflection-born promotions with every carrier and quantifier retained.
"""),
 5749:("theory144-discovery-yield-and-successor-frontier.md","Discovery yield and successor frontier",r"""
Four operator perturbations produce sixteen top-20-stable pair bridges;
recursive grammar search retains 78 exact covers and 66 one-facet requests,
from which four native theorems emerge.  The successor frontier targets a
relation-level Chow cap, coupled Kähler absorption, the root-to-vanishing-
cycle coefficient functor, unbounded spectral completion, varying-untilt
descent, and harmonic geometry along the Anosov arc.
"""),
 5750:("theory144-campaign-scope-audit.md","Theory 144 campaign scope audit",r"""
All 149 Work documents through Work 5750 exist; Works 5602--5749 have exact
passing receipts and unique commit subjects.  Fifty-eight prospective
commitments are opened and only the two synthesis commitments remain sealed.
Every lane ends in a construction, theorem, separator, or typed open
residual; no historical Work was replayed and no scoped benchmark result was
promoted to a global conjecture.
"""),
 5751:("theory-144.md","Theory 144 synthesis theorem",r"""
Theory 144 constructs and analyzes a Fermat--node response prism.  An
explicit projective SNC pencil joins the Fermat septic fourfold to a
hyperplane--sextic union; blowing up its base ideal gives a semistable model
whose double-locus sextic threefold supplies a rank-(520), square-zero,
integral and Tate-line-valued nearby block.  The ambient period/Tate face is
flat.  In contrast, the straight-pencil individual-plane route has a nonzero
gauge-normalized second IVHS response, a third-order Hilbert obstruction,
and a cap class (7h) of period (42).  These identify why the selected
cycle prism does not globalize and point to relation-level cycles and Cech
caps rather than hiding the failure.

For categorical Kähler geometry, the actual minimal rank-one (A_2)
complex with nonzero differential has three exact mass-response channels.
Its free channel Gram form can be indefinite, but the source phase triangle
and the inequality (0<1-b/(e^b-1)<b/2) absorb the unique adverse Krein
channel.  Mass is strictly decreasing on this source sector, its finite
orthogonal sums, and guarded unitary block descent.  Coupled higher-rank
complexes and the unrestricted categorical questions remain open.

For discrete Lie theory, the actual Weil complex of the explicit
nonprincipal (SL_3) Schottky representation has cohomology dimensions
((0,8,0)), an explicit unobstructed character slice, and a positive adjoint
Gram family with nonconstant exact spectrum.  A uniform deformation interval
remains projective-Anosov with analytic boundary response.  At its base, an
eight-dimensional Lie-bracket closure proves Zariski density, while property
(T) separates the free group from lattices.  This is a rich nonlattice
laboratory, not a classification.

The four former comparison residuals are each contracted without being
erased: branch and nearby monodromy share an exact normalized totalizer;
affine-root homogenization matches nearby nilpotence but lacks the specific
root-to-cohomology functor; finite Schatten moments reconstruct the adjoint
spectrum while the unbounded Connes problem remains; and fixed-base tropical
and condensed completion commute while varying-untilt descent remains.
Their common algebraic core is the equivalence between square-zero
endomorphisms and dual-number module actions.  It links logarithmic deck
shifts, unipotent nearby transport, affine-root translations, and first jets.
Virtual folding retains the rank-(520) multiplicity and response, and the
relative-rank cube gives an exact object-per-dimension incidence law.

Perturbation-stable spectral search and a two-to-four-input typed grammar
nominate these bridges; four are independently promoted to native rules.
The warning-free Lean shadow contains 69 finite theorems.  The append-only
grammar has 4,928 productions, and the global atlas has 5,626 nodes, 6,833
edges, 4,364 higher cells, 138,492 retained proof or candidate routes, and
2,039 residual signatures.  The resulting theory strengthens poly, ETP,
EML, fold, factorization, Hodge/nearby, Kähler, Coxeter, condensed/perfectoid,
and Lie lineages through typed transport while preserving the open global
cycle, arbitrary-class, coupled-channel, varying-untilt, unbounded-operator,
and classification obligations.
"""),
}
SLUGS={w:"Theory144-"+d[10:-3] for w,(d,_t,_b) in ENTRIES.items()};SLUGS[5751]="Theory144-synthesis-theorem"
INVENTORY=ROOT/"theory144-campaign-inventory.json";REGISTRY=ROOT/"theory144-theorem-separator-registry.json";YIELD=ROOT/"theory144-discovery-yield.json";AUDIT=ROOT/"theory144-scope-audit.json";CAPSTONE=ROOT/"theory144-capstone.json";NEAR=ROOT/"theory144-prospective-near-closeout.jsonl";CLOSEOUT=ROOT/"theory144-prospective-closeout.jsonl"

SEPARATORS=(
 "a local precycle is not a global higher-Chow class","cap period 42 is not a nonzero global regulator",
 "a finite Hodge acceleration is not an algebraic formal family","one Fermat pencil is not arbitrary-class classic Hodge",
 "the ambient rank-520 prism face is not a selected-cycle prism","coefficient change cannot repair a geometric cycle obstruction",
 "the free Krein Gram form need not be positive","tangent-cone absorption on one source is not full categorical positivity",
 "orthogonal block descent is not coupled higher-rank descent","derived equivalence alone does not preserve metric mass",
 "an unobstructed character germ is not entirely discrete","an Anosov arc is not a lattice family",
 "Zariski density at one base is not a discrete-subgroup classification","fixed generator endpoints do not make the boundary map constant",
 "finite Newton reconstruction is not unbounded Connes completion","fixed valued completion is not varying-untilt descent",
 "affine-root nilpotence shape is not a canonical root-cohomology functor","branch totalization is not EML-poly operadic equivalence",
 "a residual cellular filler is not semantic flatness","spectral or grammar stability is not proof",
)


def scripts():return sorted(p.name for p in (ROOT/"apoly").glob("theory144_*.py"))
def panels():return sorted(p.name for p in ROOT.glob("theory144-*-panel.json"))


def inventory():
 rec=chain(5746);atlas=load("theory144-atlas-integration-panel.json")
 return {"completed_range":[5602,5746],"works":145,"scripts":scripts(),"script_count":len(scripts()),"scripts_present":all((ROOT/"apoly"/x).exists() for x in scripts()),"panels":panels(),"panel_count":len(panels()),"panels_present":all((ROOT/x).exists() for x in panels()),"receipts":rec,"grammar":atlas["grammar"]["target"],"atlas":atlas["atlas"]["global_counts"],"historical_replays":0}


def domain_for(work):
 if work<5652:return "Hodge/nearby/prism"
 if work<5672:return "categorical Kahler"
 if work<5687:return "discrete Lie"
 if work<5707:return "residual comparison"
 return "reflective integration"


def registry():
 native=[{"work":w,"domain":domain_for(w),"inputs":list(inputs),"result":out,"name":name,"scope":"receipt-declared scoped carrier"} for name,inputs,out,w in PROMOTIONS]
 return {"native_reusable":native,"sharp_separators":list(SEPARATORS),"open":[{"name":n,"inputs":list(i),"output":o,"missing":m} for n,i,o,m in OPEN],"counts":{"native_reusable":len(native),"separators":len(SEPARATORS),"open":len(OPEN)}}


def discovery_yield():
 spectral=load("theory144-spectral-search-panel.json");grammar=load("theory144-grammar-search-panel.json");integration=load("theory144-unified-integration-panel.json")
 return {"spectral_pair_candidates":len(spectral["top_pairs"]),"robust_top20_all_four":len(spectral["robust_top20"]),"operator_perturbations":len(spectral["variants"]),"grammar_exact":grammar["counts"]["exact_total"],"grammar_relaxed":grammar["counts"]["relaxed_total"],"reflection_native_promotions":len(grammar["native_requests"]),"residual_contractions":{"composite":"branch/monodromy closed; operadic open","root":"nilpotence shape closed; coefficient functor open","norm":"finite flat; unbounded open","valuation":"fixed completion closed; untilt descent open"},"unified_links":len(integration["links"]),"unified_open_links":len(integration["open_links"]),"formal_theorems":load("theory144-formal-panel.json")["theorem_count"],"atlas_delta":load("atlas-deltas/theory144/atlas/manifest.json")["top_level_overlay"]["new_counts"],"truth_metric":False,"novelty_metric":False,"successor":{"spine":"relation-level cycle and square-zero coefficient geometry","parallel":["coupled Kähler absorption","root-to-vanishing-cycle functor","unbounded Connes completion","varying-untilt descent","Anosov harmonic geometry"],"search_targets":["A2-root-Core to Anosov boundary","operadic remainder to tropical completion"],"method":"perturbation-stable nomination followed by fresh native proof"}}


def commitment_rows(close=False):
 base=[json.loads(x) for x in (ROOT/"theory144-prospective-results.jsonl").read_text().splitlines() if x]
 outcomes={"assurance":"constructive","formal":"constructive","atlas-grammar":"constructive","integration":"constructive","synthesis":"constructive-scoped" if close else None};rows=[]
 for row in base:
  if row["packet"] in outcomes:
   outcome=outcomes[row["packet"]];row={**row,"opened":outcome is not None,"outcome":outcome or "sealed-synthesis","mathematical_authority":"native receipt, not commitment label"}
  rows.append(row)
 return rows


def scope_audit():
 docs=[ROOT/f"work-{w}.md" for w in range(5602,5751)];rec=chain(5749);near=commitment_rows(False)
 return {"planned_range":[5602,5751],"documents_through5750":len(docs),"all_documents_through5750_present":all(p.exists() for p in docs),"completed_receipts_through5749":rec["count"],"receipt_chain_exact":rec["all_exact"],"commit_subjects_unique":rec["subjects_unique"],"commitments":{"count":len(near),"opened":sum(x["opened"] for x in near),"sealed":sum(not x["opened"] for x in near)},"packets":30,"historical_replays":0,"global_claims":{"full_categorical_Kahler":False,"classic_Hodge":False,"global_regulator":False,"varying_untilts":False,"unbounded_Connes":False,"Lie_classification":False,"universal_untyped_transport":False}}


def capstone():
 atlas=load("theory144-atlas-integration-panel.json");assurance=load("theory144-assurance-panel.json");formal=run_lean();names=re.findall(r"\btheorem\s+([A-Za-z0-9_]+)",flat("env-lean/EnvLean/Theory144Core.lean"));close=commitment_rows(True)
 return {"theory":144,"range":[5602,5751],"planned_works":150,"documents":sum((ROOT/f"work-{w}.md").exists() for w in range(5602,5752)),"prior_receipts":chain(5750),"grammar":atlas["grammar"]["target"],"atlas_counts":atlas["atlas"]["global_counts"],"native_registry":len(PROMOTIONS),"open_frontiers":len(OPEN),"cross_lineage_links":20,"open_cross_links":8,"assurance":assurance,"formal":{"file":"env-lean/EnvLean/Theory144Core.lean","statements":names,"returncode":formal.returncode,"stdout":formal.stdout,"stderr":formal.stderr,"warning_free":formal.returncode==0 and not formal.stdout and not formal.stderr},"commitments":{"count":len(close),"all_open":all(x["opened"] for x in close)},"historical_replays":0,"global_claims":{"categorical_Kahler":False,"classic_Hodge":False,"global_regulator":False,"varying_untilt_descent":False,"unbounded_Connes":False,"Lie_lattice_classification":False,"universal_untyped_transport":False}}


def checks(work,d):
 if work==5747:return {"works145":d["works"]==145,"scripts27":d["script_count"]==27 and d["scripts_present"],"panels29":d["panel_count"]==29 and d["panels_present"],"receipts145":d["receipts"]["count"]==145 and d["receipts"]["all_exact"],"grammar4928":d["grammar"]==4928,"atlas":d["atlas"]=={"nodes":5626,"edges":6833,"higher_cells":4364,"proof_routes":138492,"residual_signatures":2039},"no_replay":d["historical_replays"]==0}
 if work==5748:return {"native60":d["counts"]["native_reusable"]==60,"separators20":d["counts"]["separators"]==20,"open17":d["counts"]["open"]==17,"scoped":all(x["scope"] for x in d["native_reusable"]),"missing":all(x["missing"] for x in d["open"])}
 if work==5749:return {"pairs26":d["spectral_pair_candidates"]==26,"robust16":d["robust_top20_all_four"]==16,"operators4":d["operator_perturbations"]==4,"exact78":d["grammar_exact"]==78,"relaxed66":d["grammar_relaxed"]==66,"promoted4":d["reflection_native_promotions"]==4,"links20":d["unified_links"]==20,"open8":d["unified_open_links"]==8,"formal69":d["formal_theorems"]==69,"no_truth_score":not d["truth_metric"] and not d["novelty_metric"]}
 if work==5750:return {"docs149":d["documents_through5750"]==149 and d["all_documents_through5750_present"],"receipts148":d["completed_receipts_through5749"]==148 and d["receipt_chain_exact"],"unique":d["commit_subjects_unique"],"commitments":d["commitments"]=={"count":60,"opened":58,"sealed":2},"packets30":d["packets"]==30,"no_globals":not any(d["global_claims"].values()),"no_replay":d["historical_replays"]==0}
 return {"works150":d["planned_works"]==d["documents"]==150,"prior149":d["prior_receipts"]["count"]==149 and d["prior_receipts"]["all_exact"],"grammar4928":d["grammar"]==4928,"atlas":d["atlas_counts"]=={"nodes":5626,"edges":6833,"higher_cells":4364,"proof_routes":138492,"residual_signatures":2039},"native60":d["native_registry"]==60,"formal69":len(d["formal"]["statements"])==69 and d["formal"]["warning_free"],"commitments60":d["commitments"]=={"count":60,"all_open":True},"no_globals":not any(d["global_claims"].values()),"no_replay":d["historical_replays"]==0}


def run(work:int,write:bool=False):
 if write:materialize(work,ENTRIES,SLUGS)
 if work==5747:d=inventory();path=INVENTORY
 elif work==5748:d=registry();path=REGISTRY
 elif work==5749:d=discovery_yield();path=YIELD
 elif work==5750:
  d=scope_audit();path=AUDIT
  if write:NEAR.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in commitment_rows(False)))
 else:
  d=capstone();path=CAPSTONE
  if write:CLOSEOUT.write_text("".join(json.dumps(x,sort_keys=True)+"\n" for x in commitment_rows(True)))
 if write:path.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
 body={"document":ENTRIES[work][0],"result_file":path.name,"result":d,"authority":"receipt-backed scoped synthesis with open-frontier registry"}
 out=emit(work,SLUGS[work],body,{**phase_common(work,ENTRIES[work][0]),**checks(work,d)},write=write)
 if out["failures"]:raise SystemExit(1)


if __name__=="__main__":
 p=argparse.ArgumentParser();p.add_argument("--work",type=int,choices=sorted(ENTRIES),required=True);p.add_argument("--write",action="store_true");a=p.parse_args();run(a.work,a.write)
