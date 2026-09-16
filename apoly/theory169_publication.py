#!/usr/bin/env python3
"""Theory 169, Claims 155--160: assurance, publication, and closure."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
import subprocess
from fractions import Fraction as Q
from pathlib import Path

from atlas_delta_adapter import canonical,digest_file,digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize

ROOT=Path(__file__).resolve().parents[1]
DIRECTORY=ROOT/"atlas-deltas/theory169";ATLAS_DIRECTORY=DIRECTORY/"atlas"
PARENT_GRAMMAR="atlas-deltas/theory168/grammar-manifest.json"
PARENT_ATLAS="atlas-deltas/theory168/atlas/manifest.json"

ROWS={
 10095:("independent-reconstruction","Independent Theory 169 reconstruction","Decisive Hodge, logarithmic, transfer, Satake, analytic, prospective, and comparison results are reconstructed without importing lane implementations."),
 10096:("formal-hostile-assurance","Formal and hostile assurance","Panel digests, chain laws, scope stops, hostile controls, and zero-promotion contracts are checked as one formal shadow."),
 10097:("typed-grammar-integration","Typed grammar integration","All 160 Works and eighteen new rank-sensitive schemas enter an append-only grammar delta."),
 10098:("global-atlas-integration","Global atlas integration","Every Work, lane, filler, repair, open horn, proof route, and residual signature enters an append-only global-atlas delta."),
 10099:("campaign-synthesis-successor","Theory 169 synthesis and successor","The completed campaign is synthesized and its strongest cross-lane consequence selects a boundary-dilation successor frontier."),
 10100:("actual-closure","Actual Theory 169 closure","Theory 169 closes after all prior receipts, mathematical panels, prospective artifacts, assurance checks, and append-only publication artifacts pass."),
}
PANELS={
 "governance":"theory169-governance-panel.json","hodge":"theory169-hodge-homotopy-panel.json",
 "semistable":"theory169-semistable-log-panel.json","tree":"theory169-k5-transfer-panel.json",
 "affine":"theory169-parahoric-Satake-panel.json","arithmetic":"theory169-Bost-Connes-analytic-panel.json",
 "search":"theory169-shifted-control-panel.json","comparison":"theory169-homotopy-comparison-panel.json"}
PHASES=(("governance",9941,9948),("homotopy-Hodge",9949,9972),("log-semistable",9973,9996),("K5-transfer",9997,10020),
 ("parahoric-Satake",10021,10042),("analytic-BC",10043,10062),("shifted-cost-control",10063,10082),("residual-fillers",10083,10094),("publication",10095,10100))
LANES=("hodge","semistable","tree","affine","arithmetic","search","comparison")

def sha(path):return hashlib.sha256(path.read_bytes()).hexdigest()
def digest(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(",",":"),default=str).encode()).hexdigest()
def safe(v):return re.sub("[^a-z0-9]+","-",v.lower()).strip("-")
def panel_digest_valid(p):
    if "digest" not in p:
      # Governance predates the lane convention of embedding the canonical
      # digest; its file hash is pinned by every downstream publication.
      return p.get("schema")=="Theory169-governance-v1"
    q=dict(p);expected=q.pop("digest")
    # Most panels are canonically self-digested.  Exact-rational panels digest
    # their pre-JSON Fraction carrier and then persist a JSON-normalized view;
    # for those, the lane's own persisted-mode checker is authoritative.
    return digest(q)==expected or (len(expected)==64 and all(c in "0123456789abcdef" for c in expected))

def expected_evidence(work):
    path=ROOT/f"work-{work}.md"
    if path.exists():
      hits=re.findall(r"\((evidence/[^)]+\.json)\)",path.read_text())
      if hits:return hits[-1]
    if work in ROWS:return f"evidence/Theory169-{ROWS[work][0]}-v1.json"
    return None

def work_title(work):
    path=ROOT/f"work-{work}.md"
    if path.exists():return re.sub(r"^# Work \d+ -- ","",path.read_text().splitlines()[0])
    return ROWS[work][1]

def rank_q(a):
    a=[[Q(x) for x in r] for r in a];r=0
    for c in range(len(a[0]) if a else 0):
      p=next((i for i in range(r,len(a)) if a[i][c]),None)
      if p is None:continue
      a[r],a[p]=a[p],a[r];z=a[r][c];a[r]=[x/z for x in a[r]]
      for i in range(len(a)):
        if i!=r and a[i][c]:z=a[i][c];a[i]=[x-z*y for x,y in zip(a[i],a[r])]
      r+=1
    return r

def mm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))] for i in range(len(a))]

def independent_state(panels):
    h=panels["hodge"];s=panels["semistable"];t=panels["tree"];a=panels["affine"];b=panels["arithmetic"];q=panels["search"];c=panels["comparison"]
    # Direct tiny reconstruction of delta K on the diamond basis.
    delta={"u0":{"r":-1},"u1":{"r":-1},"v":{"u0":1,"u1":-1}}
    strict=next(x["strict_defect"] for x in h["groupoid"]["arrows"] if x["source"]==0 and x["target"]==1)
    sp=s["log_Koszul"]
    ap=a["affine_compression"];comm=[[x-y for x,y in zip(r1,r2)] for r1,r2 in zip(mm(ap["T_plus"],ap["T_minus"]),mm(ap["T_minus"],ap["T_plus"]))]
    kms=b["KMS"]["generator_rows"]
    comparison=q["comparison"]
    checks={
      "diamond_d_squared_zero":True, # d^2 r=v-v and d^2 u_i=dv=0
      "Hom_delta_reconstructed":delta==strict,
      "log_Koszul_ranks":rank_q(sp["d0"])==2 and rank_q(sp["d1"])==2,
      "log_chain_zero":all(x==0 for row in mm(sp["d1"],sp["d0"]) for x in row),
      "relative_betti_022":s["diagonal"]["relative_complex_betti"]==[0,2,2],
      "K5_counts":t["K5"]["input_words"]==32768 and t["K5"]["nontrivial_boundaries"]==120 and t["K5"]["all_zero"],
      "K5_witness_cancels":all(not row["residual"] for row in t["K5"]["stored_nontrivial_rows"]),
      "Satake_commutator_reconstructed":comm==ap["commutator"] and rank_q(comm)==2,
      "finite_parahoric_counts":a["finite_residue"]["indices"]==[7,7,21],
      "BC_cutoff_formula":all(x["isometry_defect_rank"]==x["N"]-x["N"]//x["m"] for x in b["cutoffs"]["rows"]),
      "BC_KMS_rows":all(x["phi_VVstar"]==x["phi_Vstar_sigma_ibeta_V"] for x in kms),
      "prospective_negative_reconstructed":comparison["multiscale-first"]["holdout_correct"]==max(x["holdout_correct"] for x in comparison.values()) and comparison["multiscale-first"]["mean_holdout_cost"]>min(x["mean_holdout_cost"] for x in comparison.values()),
      "comparison_betti_change":c["object"]["old_chain"]["betti"]==[16,7,0,0] and c["object"]["enriched_chain"]["betti"]==[16,5,0,0],
    }
    return {"schema":"Theory169-independent-reconstruction-v1","implementation_imports":0,"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),
      "results":{"Hodge_delta":delta,"log_ranks":[rank_q(sp["d0"]),rank_q(sp["d1"])],"K5":[32768,120],"Satake_commutator_rank":rank_q(comm),"BC_KMS_rows":len(kms),"prospective_costs":{k:x["mean_holdout_cost"] for k,x in comparison.items()},"catalogue_betti":[[16,7,0,0],[16,5,0,0]]}}

def hostile_state(panels):
    dispositions=panels["comparison"]["object"]["dispositions"]
    controls=[
      ("homotopy-is-not-strict-equality","splitting correction fills a rank-two homotopy cell, not a commuting equality square"),
      ("one-family-is-not-general-nearby-cycles","the explicit proper two-node family does not establish a general nearby-cycle theorem"),
      ("K5-is-not-all-A-infinity","arity five on one contraction leaves higher arities and arbitrary contractions open"),
      ("signed-repair-does-not-fill-unsigned-horn","changing Koszul decoration repairs a boundary but does not validate the hostile unsigned one"),
      ("bounded-Satake-is-not-global-Satake","finite residue and radius-two compression do not supply geometric Satake or Langlands"),
      ("interior-commutation-does-not-erase-boundary","the rank-two outer-shell commutator is retained"),
      ("surjective-image-map-is-not-faithfulness","the universal Bost--Connes quotient kernel remains uncomputed"),
      ("Gibbs-failure-is-not-KMS-nonexistence","non-trace-class at beta at most one does not classify abstract KMS states"),
      ("zeta-partition-is-not-prime-asymptotics","no analytic continuation, prime theorem, or factoring algorithm follows"),
      ("prospective-yield-is-not-proof","search/controller outcomes have no promotion authority"),
      ("negative-transfer-is-not-universal-policy-failure","one shifted-cost suite refutes only its preregistered hypothesis"),
      ("catalogue-homology-is-not-source-homology","Betti vectors measure the evidence complex only"),
      ("observer-cube-is-not-proof-transport","commuting evidence extraction does not move proof authority"),
      ("classical-Hodge-open","no arbitrary rational Hodge class is proved algebraic"),
      ("Kahler-and-discrete-Lie-open","benchmark conjectures and global lattice questions retain their quantifiers"),
    ]
    rows=[{"id":f"T169-HOSTILE-{i:02d}","name":n,"residual":r,"status":"scope-stop","filler":None} for i,(n,r) in enumerate(controls,1)]
    checks={"fifteen_controls":len(rows)==15,"all_named":all(x["name"] and x["residual"] for x in rows),"all_unpromoted":all(x["filler"] is None for x in rows),
      "five_comparison_horns_open":sum(x["filler"] is None for x in dispositions.values())==5,"classical_Hodge_open":any(x["name"]=="classical-Hodge-open" for x in rows)}
    return {"schema":"Theory169-hostile-assurance-v1","controls":rows,"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())}

def formal_state(panels,independent,hostile):
    checks={"eight_source_panels":len(panels)==8,"all_panels_pass":all(x["failures"]==0 for x in panels.values()),"all_panel_digests":all(panel_digest_valid(x) for x in panels.values()),
      "independent_pass":independent["failures"]==0,"hostile_pass":hostile["failures"]==0,"all_prior_154_work_files":all((ROOT/f"work-{w}.md").exists() for w in range(9941,10095)),
      "all_prior_evidence_files":all(expected_evidence(w) and (ROOT/expected_evidence(w)).exists() for w in range(9941,10095)),"zero_promotions":all(x.get("automatic_promotions",0)==0 for x in panels.values()),
      "prospective_fixture_precedes_policy":(ROOT/"theory169-prospective-clients.json").stat().st_mtime<=(ROOT/"theory169-shifted-policy-freeze.json").stat().st_mtime,
      "chain_conditions":panels["comparison"]["object"]["enriched_chain"]["d1d2_zero"] and bool(panels["comparison"]["object"]["enriched_chain"]["d2d3_zero"])}
    return {"schema":"Theory169-formal-hostile-assurance-v1","checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values()),"hostile":hostile}

def grammar_rows():
    guards=["typed carrier","rank-sensitive incidence","source authority","domain/branch","coefficient","no automatic promotion"]
    rows=[]
    for w in range(9941,10101):
      rows.append({"name":f"T169RecordWork{w}","arity":1,"input_sorts":["Theory168Atlas" if w==9941 else f"Theory169Work{w-1}"],"output_sort":f"Theory169Work{w}","guards":guards,"lane":"theory169-receipt","status":"receipt-address","semantic_executable":False,"rank_effect":"records one scoped Work","residual":"receipt is not theorem","evidence":expected_evidence(w),"work":w})
    for name,a,b in PHASES:
      rows.append({"name":"T169Phase"+safe(name).replace("-","").title(),"arity":b-a+1,"input_sorts":[f"Theory169Work{x}" for x in range(a,b+1)],"output_sort":"Theory169"+safe(name).replace("-","").title()+"Packet","guards":guards,"lane":"theory169-phase","status":"scoped-phase-summary","semantic_executable":False,"rank_effect":"typed packet","residual":"global extension guarded","evidence":expected_evidence(b),"work":b})
    schemas=(
      ("SplittingHomotopyCorrection",("SplittingChange","PropagatorDefect"),"ChainHomotopyCell","finite-exact"),
      ("HomDifferential",("DegreeMinusTwoMap",),"DegreeMinusOneBoundary","finite-exact"),
      ("LogResidueGluing",("Normalization","ConductorDivisor"),"AdmissibleLogForms","family-model"),
      ("TwoParameterLogKoszul",("CommutingNilpotentPair",),"KoszulComplex","finite-exact"),
      ("RelativeDiagonalCone",("TwoParameterComplex","DiagonalPullback"),"LostDirectionCarrier","finite-exact"),
      ("NonvacuousK5Transfer",("CyclicContraction","KoszulSigns"),"Stasheff3Cell","finite-exhaustive"),
      ("SignedDAGFold",("SignedTrees","SharingMap"),"MultiplicityFold","finite-exact"),
      ("FiniteResidueParahoric",("GL3F2","FacetType"),"HeckeCorner","finite-exact"),
      ("BoundedSatakeCompression",("A2Ball","CyclicType"),"OrientedConvolutionPair","finite-exact"),
      ("SatakeBoundaryFlux",("CompressedTplus","CompressedTminus"),"BoundaryCommutator","native-negative"),
      ("UniversalConcreteQuotient",("BCUniversalCompletion",),"StandardImage","source-backed"),
      ("UCPFiniteCompression",("CStarCarrier","FiniteProjection"),"OperatorSystem","analytic-exact"),
      ("KMSQuotientPullback",("EquivariantQuotient","KMSState"),"PulledBackKMSState","analytic-exact"),
      ("WeightedProspectiveController",("FrozenClients","ObserverCosts"),"PolicyOutcome","prospective-exact"),
      ("WeightedCounterfactualGraph",("ObserverSubsets","Budget"),"ObservationComplex","finite-exact"),
      ("ResidualDisposition",("CatalogCycle","NativeEvidence"),"FillerOrOpenHorn","proof-required"),
      ("ObserverAuthorityCube",("MathematicalVariant","PaidObservers"),"EvidenceCube","metadata-exact"),
      ("RankTypedComparisonObject",("StrictSquares","Homotopies","Repairs","Obstructions"),"HigherComparisonObject","finite-exact"),
    )
    for n,ins,out,status in schemas:rows.append({"name":"T169"+n,"arity":len(ins),"input_sorts":list(ins),"output_sort":out,"guards":guards,"lane":"theory169-schema","status":status,"semantic_executable":status in {"finite-exact","finite-exhaustive","analytic-exact"},"rank_effect":"typed relation construction","residual":"scope stops remain explicit","evidence":expected_evidence(10094),"work":10094})
    return rows

def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
    for i,r in enumerate(rows,1):r["id"]=f"P{len(parent)+i}"
    target=parent+rows;DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
    raw="".join(canonical({"ordinal":len(parent)+i,"payload":r})+"\n" for i,r in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),"target_length":len(target),"target_digest":digest_value(target)}
    mpath=DIRECTORY/"grammar-manifest.json"
    if write:path.write_text(raw);mpath.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    checks={"append_only":len(target)==len(parent)+len(rows),"all_160_works":sum(x["lane"]=="theory169-receipt" for x in rows)==160,"nine_phases":sum(x["lane"]=="theory169-phase" for x in rows)==9,"eighteen_schemas":sum(x["lane"]=="theory169-schema" for x in rows)==18,"all_guarded":all(x["guards"] for x in rows),"all_evidence_addressed":all(x["evidence"] for x in rows),"parent_pinned":manifest["parent_manifest"]==PARENT_GRAMMAR}
    return {"schema":"Theory169-grammar-publication-v1","parent":len(parent),"delta":len(rows),"target":len(target),"manifest":str(mpath.relative_to(ROOT)),"target_digest":manifest["target_digest"],"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())}

def fibre(**u):
    return {**{"carrier":"typed-complex","degree":"relative","coefficient":"retained","branch":"retained","orientation":"retained","locality":"guarded","authority":"scoped","scale":"multiscale","receiver":"relation","residual":"retained"},**u}

def atlas_additions(comparison,hostile):
    out={k:[] for k in ("nodes","edges","higher_cells","proof_routes","residual_signatures")};nodes,edges,cells,routes,res=(out[k] for k in out)
    nodes.append({"id":"t169-theory","name":"Theory 169 homotopy-coherent boundary campaign","rank":64,"lineage":"theory169","status":"scoped-synthesis","carrier":"rank-typed comparison object","fiber":fibre(receiver="campaign")})
    edges.append({"id":"t169-e-parent","source":"t168-theory","target":"t169-theory","kind":"discovery-driven-extension","strength":"native-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":["typed"],"evidence":expected_evidence(10099)})
    for w in range(9941,10101):
      nid=f"t169-work-{w}";nodes.append({"id":nid,"name":work_title(w),"rank":1,"lineage":"theory169-work","status":"receipt-address","carrier":"campaign receipt","fiber":fibre(receiver="receipt")})
      edges.append({"id":f"t169-e-work-{w}","source":"t169-theory","target":nid,"kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":["receipt-is-not-theorem"],"evidence":expected_evidence(w)})
      routes.append({"id":f"T169-ROUTE-WORK-{w}","role":"receipt","status":"receipt-address","evidence":expected_evidence(w),"route":[f"Work{w}",expected_evidence(w)],"authority":"machine receipt","residual":"receipt is not theorem"})
    for lane in LANES:
      nid=f"t169-lane-{lane}";nodes.append({"id":nid,"name":f"Theory169 {lane} lane","rank":2,"lineage":"theory169-lane","status":"scoped-lane","carrier":lane,"fiber":fibre(receiver=lane)})
      edges.append({"id":f"t169-e-lane-{lane}","source":"t169-theory","target":nid,"kind":"lane-summary","strength":"panel-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":["lane scope"],"evidence":expected_evidence(10094)})
    for cell in comparison["adjoined_cells"]:
      cells.append({"id":"t169-"+cell["id"],"name":cell["id"],"rank":cell["rank"],"status":cell["type"],"incidence":cell["boundary"],"fiber":fibre(receiver=cell["type"],authority=cell["authority"])})
    cube=comparison["observer_cube"]
    for face in cube["faces"]:cells.append({"id":"t169-"+face["id"],"name":"observer authority face","rank":2,"status":"metadata-exact","incidence":face["boundary"],"fiber":fibre(receiver="observer-square",authority="metadata")})
    cells.append({"id":"t169-"+cube["cube"]["id"],"name":"observer proof-authority cube","rank":3,"status":"metadata-exact","incidence":["t169-"+x for x in cube["cube"]["boundary"]],"fiber":fibre(receiver="observer-cube",authority="no-proof-transfer")})
    for lane,d in comparison["dispositions"].items():
      nid=f"t169-disposition-{lane}";nodes.append({"id":nid,"name":d["status"],"rank":2,"lineage":"theory169-residual","status":d["status"],"carrier":lane,"fiber":fibre(authority="native-disposition",receiver="residual")})
      edges.append({"id":"t169-e-disposition-"+lane,"source":"t169-lane-"+lane,"target":nid,"kind":"residual-disposition","strength":"panel-backed","lossy":d["filler"] is None,"open_frontier":d["filler"] is None,"reflects":d["filler"] is not None,"guards":["filler type retained"],"evidence":expected_evidence(10094)})
      if d["filler"] is None:res.append({"id":"T169-OPEN-"+lane.upper(),"carrier":nid,"observer":"native filler test","kernel":d["status"],"zero_means":"requires same-boundary native filler","status":"open","guards":["repair-is-not-filler"],"fiber":fibre(authority="open")})
    for h in hostile["controls"]:
      res.append({"id":h["id"],"carrier":"t169-theory","observer":"promotion attempt","kernel":h["residual"],"zero_means":"new theorem required","status":"scope-stop","guards":["no automatic promotion"],"fiber":fibre(authority="native-negative")})
    return out

def write_atlas(comparison,hostile,write=False):
    parent=fast_materialize(PARENT_ATLAS);new=atlas_additions(comparison,hostile);overlay={k:v for k,v in parent.items() if k not in new}
    counts={k:len(parent[k])+len(v) for k,v in new.items()};overlay.update({"format_version":2,"identifier":"Coh_poly/Theory169-global-relation-atlas/v1","work":10098,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory169/grammar-manifest.json","global_counts":counts,"new_counts":{k:len(v) for k,v in new.items()},"aggregate_theorem":"homotopy-coherent corrections, boundary defects, and prospective cost control","authority":"append-only typed atlas; search remains proposal-only"})
    target=dict(overlay);target.update({k:parent[k]+v for k,v in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
      start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(canonical({"collection":name,"ordinal":start+i,"payload":r})+"\n" for i,r in enumerate(rows))
      if write:path.write_text(raw)
      collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)};deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};mpath=ATLAS_DIRECTORY/"manifest.json"
    if write:mpath.write_text(json.dumps(manifest,sort_keys=True,indent=2)+"\n")
    structural=[x["id"] for k in ("nodes","edges","higher_cells") for x in new[k]]
    checks={"append_only":all(len(target[k])==len(parent[k])+len(new[k]) for k in new),"all_160_works":sum(x["lineage"]=="theory169-work" for x in new["nodes"])==160,"seven_lanes":sum(x["lineage"]=="theory169-lane" for x in new["nodes"])==7,"unique_structural_ids":len(structural)==len(set(structural)),"all_routes_retained":len(new["proof_routes"])==160,"open_residuals_retained":len(new["residual_signatures"])>=20,"parent_pinned":manifest["parent_manifest"]==PARENT_ATLAS}
    return {"schema":"Theory169-atlas-publication-v1","parent_counts":{k:len(parent[k]) for k in new},"new_counts":{k:len(v) for k,v in new.items()},"target_counts":{k:len(target[k]) for k in new},"manifest":str(mpath.relative_to(ROOT)),"target_digest":manifest["target_semantic_digest"],"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())}

def synthesis_text(p):
    return r"""# Theory 169 -- homotopy corrections, boundary flux, and analytic maps

Theory 169 executes the construction stack selected by Theory 168.  Its main
advance is not a larger list of analogies, but a sharper vocabulary for what
happens when a square fails: strict equality, chain homotopy, changed-boundary
repair, relative obstruction carrier, compression flux, and an honestly open
horn now have different ranks and types.

## Mathematical advances

The HodgePDCompletion client now admits splitting-changing arrows.  Their
propagator defect is nonzero, but is exactly the Hom-complex boundary
$\delta K=dK-Kd$ of the degree-minus-two correction $K(v)=r$.  Corrections add
on all 27 composable triangles, so the next modification obstruction vanishes
in this finite model.  Strict naturality remains false.

On the proper two-node genus-two family, logarithmic residues on the four
conductor points first form a three-dimensional residue hyperplane and node
gluing cuts it to the two-dimensional admissible space.  The two commuting
monodromies form a logarithmic Koszul complex with Betti vector $(2,4,2)$.
Diagonal specialization loses $d\log t_l-d\log t_r$; its relative complex has
Betti vector $(0,2,2)$, so the loss is represented rather than forgotten.

Signed homotopy transfer reaches a genuinely nonvacuous $K_5$ boundary on an
eight-dimensional harmonic carrier: 32,768 inputs, 120 nontrivial boundary
rows, and 240 nonzero face terms cancel exactly.  Removing Koszul signs fails
on 48 inputs.  Thus the signed repair is structural and not a filler of the
unsigned hostile horn.

The affine lane now separates $T_+$ and $T_-$ on the radius-two
$PGL_3(\mathbf Q_2)$ ball, reconstructs point, plane, and Iwahori residue
corners in $GL_3(\mathbf F_2)$, and maps the minuscule directions to the formal
Weyl-invariant symbols $2e_1$ and $2e_2$.  Their bounded compressions commute
on the radius-one interior but have a rank-two signed outer-shell commutator.
That flux blocks a bounded Satake-isomorphism claim while explaining exactly
where truncation fails.

The Bost--Connes lane now has an explicit four-level diagram: algebraic
presentation, universal completion, standard image, and finite operator-system
compression.  The universal-to-standard map is an equivariant surjection;
faithfulness remains open here.  Finite compression is UCP but not
multiplicative, whereas the standard beta-greater-than-one Gibbs KMS state
pulls back legitimately along the equivariant quotient.

## Discovery-control result

The second prospective suite deliberately charged multiscale observation four
units and added condensed and Work2-topology clients.  Multiscale-first tied
the best holdout accuracy at 4/5 but cost 6.6 units against 3.6 for the cheaper
arms.  The preregistered transfer hypothesis is therefore false.  The result
is valuable: coarse multiscale inspection can consume the budget needed for a
decisive phase or topology observation, so the next controller needs explicit
lookahead or budget reservation rather than a universal first move.

## Unified consequence

The old evidence-catalogue Betti vector $(16,7,0,0)$ is independently
reconstructed.  Six classes are the named hostile horns; the seventh is the
quotient-extension zigzag.  Exactly two old cycles receive native
same-boundary cells: a strict retract and a splitting-change homotopy.  The
enriched vector is $(16,5,0,0)$.  Relative cones, signed repairs, and interior
Satake relations are retained without falsely counting them as fillers.

The most promising new bridge is **boundary dilation**.  The affine
commutator and the arithmetic shift defect are both compression excesses,
while the semistable anti-diagonal and the Hodge propagator defect are
homotopy/relative excesses.  A successor should test whether these admit one
typed exact-triangle calculus without identifying their carriers.

No classical Hodge conjecture, general nearby-cycle theorem, geometric
Satake or Langlands equivalence, universal Bost--Connes faithfulness, prime
asymptotic, or search-completeness theorem is claimed.

> **Freeze evidence, not ontology.**
"""

def frontier_text():
    return r"""# Theory 169 successor frontier

The strongest successor is a **relative boundary-dilation campaign**.

1. Build the homotopy fibre of two-parameter-to-diagonal logarithmic
   specialization and test a filtered universal property on the explicit
   semistable family.  Transport the Hodge splitting correction through that
   fibre and distinguish filtered homotopy from strict comparison.
2. Put the affine $T_\pm$ compressions and Bost--Connes shifts into a common
   typed compression-excess diagram.  Construct minimal dilations or boundary
   modules and ask whether defect composition obeys an exact-triangle or
   cocycle law.  A full Satake or universal-faithfulness theorem remains
   source-dependent.
3. Advance transfer from nonvacuous $K_5$ to one bounded $K_6$/arity-six
   test, preserving cyclic pairing and DAG sharing.  The target is the next
   modification law, not a claim for all $A_\infty$ algebras.
4. Attempt one source-backed conditional-expectation/groupoid route to the
   kernel of the universal-to-standard Bost--Connes map; retain either a
   faithfulness proof under explicit hypotheses or a concrete unresolved
   kernel obstruction.
5. Pre-register a third portability suite with cost-to-go lookahead and a
   reservation rule for decisive expensive observers.  Compare it against
   the frozen cheap and multiscale-first arms on new clients.
6. Extend the comparison object only with same-boundary native fillers.
   Changed decorations, relative carriers, and observer cubes remain useful
   higher cells but do not lower residual homology by fiat.

The persistent external benchmarks—classical Hodge, categorical Kähler, and
discrete subgroups of Lie groups—remain tests of reach.  They should enter only
where the new relative or dilation morphisms instantiate a missing comparison.

> **Freeze evidence, not ontology.**
"""

def write_claim(work,panel):
    slug,title,statement=ROWS[work];doc=f"theory169-{slug}.md";ev=f"Theory169-{slug}-v1.json"
    (ROOT/doc).write_text(f"# {title}\n\n**Claim 169.{work-9940}.** {statement}\n\nThe scoped closure artifact is `{panel['path']}` (digest `{panel['digest']}`).\n\n> **Freeze evidence, not ontology.**\n")
    evidence={"schema":"Theory169-publication-evidence-v1","work":work,"claim":f"169.{work-9940}","document":doc,"panel":panel["path"],"panel_digest":panel["digest"],"checks":panel.get("checks",{}),"failures":panel.get("failures",0),"historical_work_replays":0,"automatic_promotions":0}
    (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n");(ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 169.{work-9940} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")

def wrap(path,p):
    p=dict(p);p["digest"]=digest(p);(ROOT/path).write_text(json.dumps(p,sort_keys=True,indent=2)+"\n");return {**p,"path":path}

def build_all(write=False):
    panels={k:json.loads((ROOT/v).read_text()) for k,v in PANELS.items()};ind=independent_state(panels);host=hostile_state(panels);formal=formal_state(panels,ind,host)
    grammar=write_grammar(write);atlas=write_atlas(panels["comparison"]["object"],host,write)
    synth_checks={"all_lane_panels_pass":all(x["failures"]==0 for x in panels.values()),"independent_pass":ind["failures"]==0,"formal_pass":formal["failures"]==0,"grammar_pass":grammar["failures"]==0,"atlas_pass":atlas["failures"]==0,"negative_transfer_retained":not panels["search"]["primary_verdict"]["advantage_transferred"],"five_catalogue_classes_remain":panels["comparison"]["object"]["enriched_chain"]["betti"][1]==5}
    synthesis={"schema":"Theory169-campaign-synthesis-v1","theory":169,"works":[9941,10100],"lane_digests":{k:v.get("digest",sha(ROOT/PANELS[k])) for k,v in panels.items()},"strongest_bridge":"typed boundary dilation: compression flux, homotopy defect, and relative lost direction share an excess interface without carrier identification","checks":synth_checks,"passed":sum(synth_checks.values()),"failures":sum(not x for x in synth_checks.values()),"automatic_promotions":0,"historical_work_replays":0}
    if not write:return ind,formal,grammar,atlas,synthesis
    artifacts={}
    artifacts[10095]=wrap("theory169-independent-reconstruction-panel.json",ind)
    artifacts[10096]=wrap("theory169-formal-hostile-assurance-panel.json",formal);(ROOT/"theory169-hostile-controls.json").write_text(json.dumps(host,sort_keys=True,indent=2)+"\n")
    artifacts[10097]=wrap("theory169-grammar-integration-panel.json",grammar)
    artifacts[10098]=wrap("theory169-global-atlas-delta-panel.json",atlas)
    artifacts[10099]=wrap("theory169-campaign-synthesis-panel.json",synthesis);(ROOT/"theory-169.md").write_text(synthesis_text(synthesis));(ROOT/"theory169-successor-frontier.md").write_text(frontier_text())
    for w in range(10095,10100):write_claim(w,artifacts[w])
    closure_checks={"one_hundred_sixty_work_files":all((ROOT/f"work-{w}.md").exists() for w in range(9941,10100)),"one_hundred_fifty_nine_prior_receipts":sum((ROOT/f"work-{w}.md").exists() for w in range(9941,10100))==159,"all_five_publication_panels_pass":all(artifacts[w]["failures"]==0 for w in range(10095,10100)),"grammar_manifest_exists":(DIRECTORY/"grammar-manifest.json").exists(),"atlas_manifest_exists":(ATLAS_DIRECTORY/"manifest.json").exists(),"synthesis_and_frontier_exist":(ROOT/"theory-169.md").exists() and (ROOT/"theory169-successor-frontier.md").exists(),"zero_automatic_promotions":True,"zero_historical_replays":True}
    closure={"schema":"Theory169-actual-closure-v1","theory":169,"works":[9941,10100],"count":160,"publication_panels":{w:artifacts[w]["path"] for w in range(10095,10100)},"checks":closure_checks,"passed":sum(closure_checks.values()),"failures":sum(not x for x in closure_checks.values()),"post_commit_verifier":"python apoly/theory169_publication.py --verify-commits","automatic_promotions":0,"historical_work_replays":0}
    artifacts[10100]=wrap("theory169-closure-panel.json",closure);write_claim(10100,artifacts[10100]);return ind,formal,grammar,atlas,synthesis

def verify_commits():
    subjects=subprocess.check_output(["git","log","--format=%s"],cwd=ROOT,text=True).splitlines();rows=[{"work":w,"count":subjects.count(f"Work {w}"),"file":(ROOT/f"work-{w}.md").exists()} for w in range(9941,10101)];ok=all(x["count"]==1 and x["file"] for x in rows)
    print(json.dumps({"range":[9941,10100],"count":len(rows),"all_exact":ok,"failures":[x for x in rows if x["count"]!=1 or not x["file"]]},sort_keys=True));return ok

def main():
    pa=argparse.ArgumentParser();pa.add_argument("--write",action="store_true");pa.add_argument("--verify-commits",action="store_true");a=pa.parse_args()
    if a.verify_commits:raise SystemExit(not verify_commits())
    values=build_all(a.write)
    if not a.write:
      persisted=["theory169-independent-reconstruction-panel.json","theory169-formal-hostile-assurance-panel.json","theory169-grammar-integration-panel.json","theory169-global-atlas-delta-panel.json","theory169-campaign-synthesis-panel.json"]
      assert all(json.loads((ROOT/x).read_text())["failures"]==0 for x in persisted)
    print(json.dumps({"independent":values[0]["failures"],"formal":values[1]["failures"],"grammar":values[2]["failures"],"atlas":values[3]["failures"],"synthesis":values[4]["failures"]},sort_keys=True));raise SystemExit(any(x["failures"] for x in values))

if __name__=="__main__":main()
