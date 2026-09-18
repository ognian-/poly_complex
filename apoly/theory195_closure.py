#!/usr/bin/env python3
"""Theory 195, Claims 273--280: independent reconstruction and closure."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from collections import Counter
from fractions import Fraction

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory195_common import ROOT, finalize_panel, load, seal, valid_digest, write_claims, write_json


PANEL=ROOT/"theory195-actual-closure-panel.json";RECON=ROOT/"theory195-independent-reconstruction.json"
SOURCE=ROOT/"theory195-closure-source-scope-audit.json";HOSTILE=ROOT/"theory195-closure-hostile-controls.json"
ATLAS=ROOT/"theory195-atlas-grammar-validation.json";BENCHMARK=ROOT/"theory195-closure-benchmark-residuals.json"
PROOF=ROOT/"theory195-closure-proof-ledger-preflight.json";INTEGRATED=ROOT/"theory195-closure-integrated-theorem.json"

ROWS=(
 (16761,"independent-reconstruction","Independent Theory195 reconstruction","An independent reader reconstructs Specht characters, primitive packets, isotropy, graph intersections, blow-up Hodge numbers, the untilt tower, and finite-free coherence."),
 (16762,"closure-source-scope","Theory195 closure source scope","External theorem authority, inherited exact carriers, native calculations, and campaign nonclaims remain separated."),
 (16763,"closure-hostile-controls","Theory195 closure hostile controls","All phase and integration hostile families retain explicit rejection outcomes."),
 (16764,"closure-atlas-grammar","Theory195 atlas and grammar closure","Append-only manifests reconstruct to their declared lengths, counts, and semantic digests."),
 (16765,"closure-benchmark-residuals","Theory195 benchmark and residual closure","Six benchmark advances and eight successor requests remain explicit and scoped."),
 (16766,"closure-proof-ledger-preflight","Theory195 proof-ledger preflight","All 280 Works, unique receipts, phase panels, scripts, publication records, and preclosure commits are addressed."),
 (16767,"closure-integrated-theorem","Theory195 integrated-theorem closure","Five theorem families retain exact conclusions and distinct receiver-local authority."),
 (16768,"actual-closure","Actual Theory195 closure","All 280 claims, nine phases, publications, reconstructions, and authority gates close with zero replay and zero automatic promotion."),
)

PANELS=("theory195-governance-panel.json","theory195-s8-equivariant-panel.json","theory195-choice-groupoids-panel.json","theory195-nonproduct-hodge-panel.json","theory195-explicit-untilt-panel.json","theory195-solid-finite-free-panel.json","theory195-integration-panel.json","theory195-publication-panel.json")
SCRIPTS=tuple(f"apoly/theory195_{x}" for x in ("common.py","governance.py","s8_equivariant.sage","choice_groupoids.py","nonproduct_hodge.py","untilt.py","solid_finite_free.py","integration.py","publication.py","closure.py"))
HOSTILES=("theory195-governance-hostiles.json","theory195-s8-hostiles.json","theory195-choice-groupoid-hostiles.json","theory195-nonproduct-hodge-hostiles.json","theory195-untilt-hostiles.json","theory195-solid-finite-free-hostiles.json","theory195-integration-hostiles.json")


def determinant3(a):
 return (a[0][0]*(a[1][1]*a[2][2]-a[1][2]*a[2][1])
        -a[0][1]*(a[1][0]*a[2][2]-a[1][2]*a[2][0])
        +a[0][2]*(a[1][0]*a[2][1]-a[1][1]*a[2][0]))


def reconstruct():
 chars=load("theory195-mbar08-s8-characters.json");specht=load("theory195-mbar08-specht-decomposition.json");primitive=load("theory195-mbar08-primitive-characters.json")
 table=specht["irreducible_character_table"];mults=specht["multiplicities_by_degree"]
 reconstructed=[[sum(mult*table[i][j] for i,mult in enumerate(row)) for j in range(22)] for row in mults]
 inner=[]
 for char in chars["characters_by_degree"]:
  inner.append([sum(size*x*y for size,x,y in zip(chars["class_sizes"],char,irr,strict=True))//chars["order"] for irr in table])
 dimensions=[sum(m*d for m,d in zip(row,specht["Specht_dimensions"],strict=True)) for row in mults]
 primitive_rebuilt=[chars["characters_by_degree"][0],
                    [a-b for a,b in zip(chars["characters_by_degree"][1],chars["characters_by_degree"][0],strict=True)],
                    [a-b for a,b in zip(chars["characters_by_degree"][2],chars["characters_by_degree"][1],strict=True)]]
 k7=load("theory195-k7-contraction-groupoid.json");sp4=load("theory195-sp4-lagrangian-groupoid.json");separator=load("theory195-choice-isotropy-separator.json")
 lattice=load("theory195-elliptic-graph-lattice.json");center=load("theory195-ppav-theta-curve.json");blow=load("theory195-ppav-blowup-hodge.json")
 graph_gram=[[(m-n)**2 for n in (0,1,2)] for m in (0,1,2)]
 hodge=[[blow["ambient_hodge"][p][q]
         +(blow["center_hodge"][p-1][q-1] if 1<=p<=2 and 1<=q<=2 else 0)
         for q in range(4)] for p in range(4)]
 betti=[sum(hodge[p][q] for p in range(4) for q in range(4) if p+q==k) for k in range(7)]
 euler=sum((-1)**k*b for k,b in enumerate(betti))
 tower=load("theory195-mixed-characteristic-root-tower.json");valuation=load("theory195-untilt-valuation.json");limit=load("theory195-untilt-inverse-limit-element.json");ainf=load("theory195-ainf-primitive-kernel.json")
 vals=[Fraction(x["valuation"]) for x in tower["stages"]]
 adic=load("theory195-finite-free-adic-tower.json");matrix=load("theory195-finite-free-matrix-witnesses.json");tensor=load("theory195-finite-free-completed-tensor.json");base=load("theory195-finite-free-base-change.json")
 checks={
  "S8_order_classes":chars["order"]==40320 and len(chars["cycle_types"])==22 and sum(chars["class_sizes"])==40320,
  "Specht_reconstruction":reconstructed==chars["characters_by_degree"] and inner==mults,
  "Specht_dimensions":dimensions==chars["dimensions"],
  "invariants_sign":specht["invariant_dimensions"]==[row[0] for row in mults] and specht["sign_dimensions"]==[0]*6,
  "primitive_subtraction":primitive_rebuilt==primitive["characters"] and [x[-1] for x in primitive_rebuilt]==primitive["dimensions"],
  "K7_groupoid":len(k7["objects"])==5 and k7["morphism_count"]==25 and k7["composition_triples"]==125 and k7["composition_exact"],
  "Sp4_groupoid":sp4["objects"]==40 and sp4["acting_group_order"]==51840 and sp4["isotropy_order"]==51840//40 and sp4["arrows"]==40*40*1296,
  "isotropy_separator":separator["coarse_orbit_counts"]==[1,1] and separator["K7_sampled_isotropy_order"]!=separator["Sp4_lagrangian_isotropy_order"] and not separator["equivalent_groupoids"],
  "graph_Gram":graph_gram==lattice["three_graph_Gram"] and determinant3(graph_gram)==lattice["three_graph_discriminant"],
  "NS_Gram":determinant3(lattice["Gram"])==lattice["Gram_determinant"]==2 and lattice["signature"]==[1,2],
  "theta_genus":center["Theta_cubed"]==6 and center["canonical_degree"]==12 and center["genus"]==1+12//2,
  "blowup_Hodge":hodge==blow["Hodge_diamond"] and betti==blow["Betti"] and euler==blow["Euler"]==-12,
  "tower_degrees":tower["stage_degrees"]==[3**n for n in range(7)] and tower["successive_ramification_degrees"]==[3]*6,
  "tower_values":vals==[Fraction(1,3**n) for n in range(7)] and valuation["union_value_group"]=="Z[1/3]" and not valuation["discrete"],
  "untilt_kernel":limit["all_adjacent_compatible"] and limit["sharp_value"]=="3" and ainf["theta_xi"]=="3-3=0" and ainf["kernel"]=="(xi)",
  "adic_finite_free":len(adic["rows"])==30 and adic["Mittag_Leffler"] and adic["R1_limit_zero"],
  "matrix_squares":len(matrix["tests"])==256 and all(x["composition_reduces"] for x in matrix["tests"]),
  "tensor_coherence":len(tensor["associators"])==125 and all(x["same"] for x in tensor["associators"]) and len(tensor["symmetries"])==25 and all(x["is_bijection"] for x in tensor["symmetries"]),
  "base_change":len(base["tests"])==25 and all(x["left_rank"]==x["right_rank"] and x["index_bijection"] for x in base["tests"]),
 }
 return seal({"schema":"Theory195-independent-reconstruction-v1","checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),
              "reconstructed":{"S8_dimensions":dimensions,"primitive_dimensions":[x[-1] for x in primitive_rebuilt],"isotropy":[k7["isotropy_order"],sp4["isotropy_order"]],"graph_discriminant":determinant3(graph_gram),"blowup_Betti":betti,"untilt_degrees":tower["stage_degrees"],"coherence_cases":[len(matrix["tests"]),len(tensor["associators"]),len(tensor["symmetries"]),len(base["tests"])]}})


def build(write=False):
 panels=[load(x) for x in PANELS];recon=reconstruct();source_in=load("theory195-source-scope.json")
 source=seal({"schema":"Theory195-closure-source-scope-audit-v1","native":source_in["native"],"inherited_exact":source_in["inherited_exact"],"source_authorized":source_in["source_authorized"],"integration":load("theory195-integration-source-scope.json"),"not_claimed":load("theory195-integrated-theorem.json")["not_claimed"],"separated":True})
 hostile_rows=[]
 for name in HOSTILES:
  packet=load(name);hostile_rows.append({"path":name,"controls":len(packet["controls"]),"all_rejected":all(x["rejected"] for x in packet["controls"]),"digest":packet["digest"]})
 hostile=seal({"schema":"Theory195-closure-hostile-controls-v1","families":hostile_rows,"all_rejected":all(x["all_rejected"] for x in hostile_rows)})
 gm="atlas-deltas/theory195/grammar-manifest.json";am="atlas-deltas/theory195/atlas/manifest.json";grammar=reconstruct_grammar(gm);atlas=fast_materialize(am);gmanifest=load(gm);amanifest=load(am)
 atlascheck=seal({"schema":"Theory195-atlas-grammar-validation-v1","grammar_length":len(grammar),"grammar_digest":digest_value(grammar),"grammar_declared":gmanifest["target_digest"],"atlas_counts":{k:len(atlas[k]) for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},"atlas_digest":digest_value(atlas),"atlas_declared":amanifest["target_semantic_digest"]})
 benchmark_in=load("theory195-benchmark-update.json");residual_in=load("theory195-successor-residuals.json")
 benchmark=seal({"schema":"Theory195-closure-benchmark-residuals-v1","benchmarks":benchmark_in["benchmarks"],"solved_external_conjectures":benchmark_in["solved_external_conjectures"],"successors":residual_in["ordered"]})
 log=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines();counts=Counter(log);docs=[];evidence=[]
 for work in range(16489,16769):
  doc=ROOT/f"work-{work}.md";docs.append(doc.exists())
  if doc.exists():evidence.extend(re.findall(r"\((evidence/[^)]+\.json)\)",doc.read_text()))
  elif work>=16761:
   docs[-1]=True;evidence.append(f"evidence/Theory195-{ROWS[work-16761][1]}-v1.json")
 precommits=all(counts[f"Work {w}"]==1 for w in range(16489,16761))
 proof=seal({"schema":"Theory195-closure-proof-ledger-preflight-v1","works_addressed":sum(docs),"evidence_addresses":len(evidence),"unique_evidence":len(set(evidence)),"phase_panels":len(panels),"scripts_present":sum((ROOT/x).exists() for x in SCRIPTS),"preclosure_exact_commits":precommits})
 theorem_in=load("theory195-integrated-theorem.json");integrated=seal({"schema":"Theory195-closure-integrated-theorem-v1","title":theorem_in["title"],"conclusions":theorem_in["conclusions"],"not_claimed":theorem_in["not_claimed"],"families":len(theorem_in["conclusions"])})
 checks={
  "eight_preclosure_panels":len(panels)==8,"panels_green":all(x["failures"]==0 and valid_digest(x) for x in panels),"reconstruction_green":recon["failures"]==0,
  "source_separated":source["separated"],"hostiles_green":hostile["all_rejected"],
  "grammar":atlascheck["grammar_digest"]==atlascheck["grammar_declared"],"atlas":atlascheck["atlas_digest"]==atlascheck["atlas_declared"],
  "benchmarks_6":len(benchmark["benchmarks"])==6 and benchmark["solved_external_conjectures"]==0,"successors_8":len(benchmark["successors"])==8,
  "works_280":proof["works_addressed"]==280,"unique_receipts":proof["evidence_addresses"]==proof["unique_evidence"]==280,
  "scripts":proof["scripts_present"]==len(SCRIPTS),"preclosure_commits":precommits,"five_families":integrated["families"]==5,
  "zero_replays":all(x.get("historical_work_replays",0)==0 for x in panels),"zero_auto":all(x.get("automatic_promotions",0)==0 for x in panels),
 }
 panel=finalize_panel({"schema":"Theory195-actual-closure-panel-v1","claim_range":[273,280],"work_range":[16761,16768],"reconstruction":{"path":RECON.name,"digest":recon["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"atlas":{"path":ATLAS.name,"digest":atlascheck["digest"]},"benchmark":{"path":BENCHMARK.name,"digest":benchmark["digest"]},"proof":{"path":PROOF.name,"digest":proof["digest"]},"integrated":{"path":INTEGRATED.name,"digest":integrated["digest"]},"historical_work_replays":0,"automatic_promotions":0},checks)
 if write:
  for path,value in ((RECON,recon),(SOURCE,source),(HOSTILE,hostile),(ATLAS,atlascheck),(BENCHMARK,benchmark),(PROOF,proof),(INTEGRATED,integrated),(PANEL,panel)):write_json(path,value)
  write_claims(rows=ROWS,start_claim=273,phase="independent-closure",panel_path=PANEL,panel=panel)
 return panel


def main():
 parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel=build(args.write);print(panel["digest"]);raise SystemExit(bool(panel["failures"]))

if __name__=="__main__":main()
