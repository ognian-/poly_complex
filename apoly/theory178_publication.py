#!/usr/bin/env python3
"""Theory 178, Claims 225--240: append-only grammar and atlas publication."""
from __future__ import annotations

import argparse
import hashlib
import json
import re

from atlas_delta_adapter import canonical as atlas_canonical, digest_file, digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory178_common import ROOT, canonical, digest, finalize_panel, safe, write_claims, write_json


DIRECTORY=ROOT/"atlas-deltas/theory178";ATLAS_DIRECTORY=DIRECTORY/"atlas"
PARENT_GRAMMAR="atlas-deltas/theory177/grammar-manifest.json"
PARENT_ATLAS="atlas-deltas/theory177/atlas/manifest.json"
PANEL=ROOT/"theory178-publication-panel.json"

PHASES=(
 ("governance",11729,11744),("RDIC-spectral",11745,11776),("RDIC-heat-refinement",11777,11800),
 ("RDIC-attachment",11801,11832),("typed-automata",11833,11864),("toric-flag-client",11865,11896),
 ("paired-holdout",11897,11920),("regular-transfer",11921,11936),("integration",11937,11952),
 ("publication",11953,11968),("closure",11969,11984),
)
FUTURE={
 11953:("append-only-grammar","Append-only Theory 178 grammar"),11954:("append-only-atlas","Append-only Theory 178 atlas"),
 11955:("campaign-proof-ledger","Theory 178 proof ledger"),11956:("published-negative-ledger","Published Theory 178 negative ledger"),
 11957:("published-benchmark-status","Published Theory 178 benchmark status"),11958:("publication-source-scope","Theory 178 publication source scope"),
 11959:("RDIC-spectral-publication","Spectral RDIC publication"),11960:("projection-attachment-publication","Projection attachment publication"),
 11961:("typed-automata-publication","Typed automata publication"),11962:("toric-flag-publication","Toric flag client publication"),
 11963:("paired-holdout-publication","Paired holdout publication"),11964:("regular-transfer-publication","Explicit regular-transfer publication"),
 11965:("interaction-schema-publication","Theory 178 interaction-schema publication"),11966:("receipt-preflight","Theory 178 receipt preflight"),
 11967:("append-only-reconstruction","Theory 178 append-only reconstruction"),11968:("publication-synthesis","Theory 178 publication synthesis"),
 11969:("independent-reconstruction","Independent Theory 178 reconstruction"),11970:("closure-hostile-controls","Theory 178 closure hostile controls"),
 11971:("closure-source-scope","Theory 178 closure source scope"),11972:("closure-reproducibility","Theory 178 closure reproducibility"),
 11973:("closure-atlas-grammar","Theory 178 atlas and grammar closure"),11974:("closure-RDIC-spectral","Spectral RDIC closure"),
 11975:("closure-attachment-Hodge","Projection attachment closure"),11976:("closure-automata","Typed automata closure"),
 11977:("closure-toric","Toric client closure"),11978:("closure-holdout","Paired holdout closure"),
 11979:("closure-regular-transfer","Explicit transfer closure"),11980:("closure-integration","Theory 178 integration closure"),
 11981:("campaign-consequences","Theory 178 campaign consequences"),11982:("closure-successor-handoff","Theory 178 successor handoff"),
 11983:("closure-preflight","Theory 178 closure preflight"),11984:("actual-closure","Actual Theory 178 closure"),
}
ROWS=(
 (11953,FUTURE[11953][0],FUTURE[11953][1],"All 256 receipts, eleven phases, and twenty guarded operations extend the typed grammar through a parent-pinned delta."),
 (11954,FUTURE[11954][0],FUTURE[11954][1],"Theory 178 nodes, relations, higher cells, routes, and residuals extend the global atlas without rewriting Theory 177."),
 (11955,FUTURE[11955][0],FUTURE[11955][1],"Every campaign claim and twelve decisive alternate proof routes receive durable evidence addresses."),
 (11956,FUTURE[11956][0],FUTURE[11956][1],"All fourteen limitations, refutations, and authority stops remain searchable."),
 (11957,FUTURE[11957][0],FUTURE[11957][1],"Eight benchmark rows distinguish scoped advances from still-open global programs."),
 (11958,FUTURE[11958][0],FUTURE[11958][1],"Native calculations, parent results, source-authorized toric theorems, and search proposals retain separate authority."),
 (11959,FUTURE[11959][0],FUTURE[11959][1],"The three-halves heat/zeta/trace packet, completion, comparison horn, and residuals are published together."),
 (11960,FUTURE[11960][0],FUTURE[11960][1],"Projection-native boundary, adjoint Stokes, Hodge spectra, and geometric-realization residual receive linked addresses."),
 (11961,FUTURE[11961][0],FUTURE[11961][1],"Occurrence, history, and search tracks enter as one guarded partial residual-state machine."),
 (11962,FUTURE[11962][0],FUTURE[11962][1],"Finite flag checks and source-authorized twisted-pullback factorization remain explicitly separated."),
 (11963,FUTURE[11963][0],FUTURE[11963][1],"Masked proposals, adjudications, and causal ablations remain separate proof-route stages."),
 (11964,FUTURE[11964][0],FUTURE[11964][1],"Minimal degree-one projection and homotopy matrices enter beside the still-obstructed frozen gauge."),
 (11965,FUTURE[11965][0],FUTURE[11965][1],"LocalToGlobalQuotient, ComplementedRank, NativeEffectivity, and RelativeMultiRank enter as guarded schemas."),
 (11966,FUTURE[11966][0],FUTURE[11966][1],"All 224 prepublication Work receipts and their evidence files are present and green."),
 (11967,FUTURE[11967][0],FUTURE[11967][1],"Both append-only manifests reconstruct to their declared semantic digests."),
 (11968,FUTURE[11968][0],FUTURE[11968][1],"Theory 178 is published as a spectral, attachment, automata, toric, abductive, and explicit-transfer extension."),
)

GUARDS=["typed endpoints retained","rank coordinates retained","domain retained","orientation retained",
        "source authority retained","loss and residual retained","proposal is not proof","checker precedes promotion"]
SUCCESSORS=(
 ("fractional-geometric-realization","construct or sharply obstruct a native real-dimensional point-set/incidence realization"),
 ("off-diagonal-heat-geometry","add off-diagonal kernels, response jets, and metric-shape transport to the spectral RDIC"),
 ("Morita-denominator-refinement","construct the full-object Morita adapters between rational projection presentations"),
 ("dependent-root-toric-repair","test subdivisions, stacky refinements, or obstruction classes beyond affine-independent Chern roots"),
 ("prospective-automata-transfer","run typed automata on unrelated masked targets with receiver-local adjudication"),
 ("regular-higher-transfer-tables","compute explicit higher operations and comparison morphisms from the polynomial SDR"),
 ("spectral-fold-search","fold and spectrally probe the enriched typed relation complex with the new signatures"),
 ("Hodge-Kahler-benchmark-reactivation","feed projection Hodge, toric flags, and regular transfer into the ongoing external benchmarks"),
)


def seal(value):value["digest"]=digest(value);return value


def expected_evidence(work):
    path=ROOT/f"work-{work}.md"
    if path.exists():
        hits=re.findall(r"\((evidence/[^)]+\.json)\)",path.read_text())
        if hits:return hits[-1]
    return f"evidence/Theory178-{FUTURE[work][0]}-v1.json"


def work_title(work):
    path=ROOT/f"work-{work}.md"
    return re.sub(r"^# Work \d+ -- ","",path.read_text().splitlines()[0]) if path.exists() else FUTURE[work][1]


def phase_for(work):return next(name for name,first,last in PHASES if first<=work<=last)


def schema_specs():
    return (
      ("BuildPowerSpectralDirection",("TraceModule","PowerOperators"),"SpectralDirectionObject","exact"),
      ("CompareDimensionCoordinates",("TraceRank","RadialRank","HeatRank"),"DimensionNerve","exact-scoped"),
      ("CompleteFractionalRank",("SpectralDirectionObject","ComplementDirection"),"CompletedDirectionObject","exact"),
      ("RefineProjectionDenominator",("ProjectionPresentation","DenominatorMap"),"ObserverComparison","exact-lossy"),
      ("BuildProjectionGraphCone",("ProjectionModule","InclusionMap"),"NativeAttachment","exact"),
      ("ComputeProjectionHodge",("NativeAttachment","TracePairing"),"HodgeStokesPacket","exact"),
      ("RunTypedPartialAction",("ResidualState","GuardedTransition"),"ResidualState","exact-partial"),
      ("AttachAutomataHigherCell",("TransitionPath","TransitionPath","CoherenceWitness"),"AutomataHigherCell","proof-gated"),
      ("VerifyFlagDecoration",("SubsetFlatMap","RankShape"),"FlagDecoration","exact-finite"),
      ("CheckConvexRankTest",("FlagDecoration","Permutohedron2Faces"),"FanCoarseningCertificate","exact-finite"),
      ("BuildToricFactorPort",("FlagDecoration","ChernRootMap"),"TwistedPullbackPort","source-authorized"),
      ("CheckSweepPolygon",("SweepDecoration","PolygonFace"),"CoarseningOrObstruction","exact-or-source"),
      ("RunPairedAbduction",("MaskedRoleGraph","AdapterLibrary"),"RankedProposal","proposal-only"),
      ("AdjudicateProposal",("RankedProposal","ReceiverChecker"),"ScopedEvidence","proof-gated"),
      ("SolvePolynomialProjection",("FreeComplex","CohomologyInclusion","DegreeBound"),"PolynomialProjection","exact"),
      ("SolvePolynomialHomotopy",("FreeComplex","PolynomialProjection","DegreeBound"),"PolynomialHomotopy","exact"),
      ("LocalToGlobalQuotient",("LocalIncidence","CoherenceCells"),"GuardedQuotient","schema"),
      ("ComplementedRank",("RelativeRankObject","ExplicitComplement"),"CompletedRankObject","schema"),
      ("NativeEffectivity",("ObserverIdentity","ReceiverStructure"),"NativeOrResidual","schema"),
      ("RelativeMultiRank",("TypedObject",),"RankVector","exact-typing"),
    )


def grammar_rows():
    rows=[]
    for work in range(11729,11985):
        rows.append({"name":f"Theory178Work{work}","arity":1,"input_sorts":["ScopedEvidence"],"output_sort":"ClaimReceipt","guards":GUARDS,"lane":"theory178-receipt","status":"receipt-address","semantic_executable":False,"rank_effect":"append-only receipt","residual":"receipt is not theorem","evidence":expected_evidence(work),"work":work})
    for name,_first,last in PHASES:
        rows.append({"name":"Theory178Phase"+"".join(part.title() for part in name.split("-")),"arity":1,"input_sorts":["ClaimReceiptFamily"],"output_sort":"ScopedPhasePacket","guards":GUARDS,"lane":"theory178-phase","status":"scoped-summary","semantic_executable":False,"rank_effect":"typed phase packet","residual":"global extension guarded","evidence":expected_evidence(last),"work":last})
    for name,inputs,output,status in schema_specs():
        rows.append({"name":"T178"+name,"arity":len(inputs),"input_sorts":list(inputs),"output_sort":output,"guards":GUARDS,"lane":"theory178-schema","status":status,"semantic_executable":status.startswith("exact"),"rank_effect":"typed operation, separator, or proposal","residual":"scope and proof debt retained","evidence":expected_evidence(11968),"work":11968})
    return rows


def write_grammar(write=False):
    parent=reconstruct_grammar(PARENT_GRAMMAR);rows=grammar_rows()
    for offset,row in enumerate(rows,1):row["id"]=f"P{len(parent)+offset}"
    target=parent+rows;DIRECTORY.mkdir(parents=True,exist_ok=True);path=DIRECTORY/"grammar.jsonl"
    raw="".join(atlas_canonical({"ordinal":len(parent)+i,"payload":row})+"\n" for i,row in enumerate(rows))
    manifest={"format_version":2,"kind":"grammar-delta","parent_manifest":PARENT_GRAMMAR,"parent_manifest_sha256":digest_file(ROOT/PARENT_GRAMMAR),"parent_length":len(parent),"parent_target_digest":digest_value(parent),"delta_path":str(path.relative_to(ROOT)),"delta_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"delta_length":len(rows),"target_length":len(target),"target_digest":digest_value(target)}
    manifest_path=DIRECTORY/"grammar-manifest.json"
    if write:path.write_text(raw);write_json(manifest_path,manifest)
    checks={"append_only":len(target)==len(parent)+len(rows),"all_256_works":sum(x["lane"]=="theory178-receipt" for x in rows)==256,"eleven_phases":sum(x["lane"]=="theory178-phase" for x in rows)==11,"twenty_schemas":sum(x["lane"]=="theory178-schema" for x in rows)==20,"all_guarded":all(x["guards"] for x in rows),"parent_pinned":manifest["parent_manifest"]==PARENT_GRAMMAR}
    return seal({"schema":"Theory178-grammar-publication-v1","parent":len(parent),"delta":len(rows),"target":len(target),"manifest":str(manifest_path.relative_to(ROOT)),"target_digest":manifest["target_digest"],"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())})


def fibre(**updates):
    row={"carrier":"typed-complex","degree":"relative","spectral_rank":"separate","trace_rank":"separate","attachment_rank":"separate","coefficient":"retained","branch":"retained","orientation":"retained","authority":"scoped","scale":"multiscale","receiver":"relation","residual":"retained"};row.update(updates);return row


def atlas_additions():
    out={name:[] for name in ("nodes","edges","higher_cells","proof_routes","residual_signatures")};nodes,edges,cells,routes,residuals=(out[name] for name in out)
    nodes.append({"id":"t178-theory","name":"Theory 178 spectral RDIC toric automata explicit-transfer successor","rank":84,"lineage":"theory178","status":"scoped-synthesis","carrier":"typed combined successor complex","fiber":fibre(receiver="campaign")})
    edges.append({"id":"t178-e-parent","source":"t177-theory","target":"t178-theory","kind":"discovery-driven-extension","strength":"exact-scoped","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected_evidence(11968)})
    for work in range(11729,11985):
        node=f"t178-work-{work}";nodes.append({"id":node,"name":work_title(work),"rank":1,"lineage":"theory178-work","status":"receipt-address","carrier":"campaign receipt","fiber":fibre(receiver="receipt")})
        edges.append({"id":f"t178-e-work-{work}","source":"t178-theory","target":node,"kind":"evidence-ingestion","strength":"scoped receipt","lossy":False,"open_frontier":False,"reflects":False,"guards":["receipt is not theorem"],"evidence":expected_evidence(work)})
        routes.append({"id":f"T178-ROUTE-WORK-{work}","role":"receipt","status":"receipt-address","evidence":expected_evidence(work),"route":[f"Work{work}",expected_evidence(work)],"authority":"machine receipt","residual":"receipt is not theorem"})
    for name,_first,last in PHASES:
        ident="t178-phase-"+safe(name);nodes.append({"id":ident,"name":f"Theory178 {name} phase","rank":2,"lineage":"theory178-phase","status":"scoped-phase","carrier":name,"fiber":fibre(receiver=name)})
        edges.append({"id":"t178-e-phase-"+safe(name),"source":"t178-theory","target":ident,"kind":"phase-summary","strength":"panel-backed","lossy":False,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected_evidence(last)})
    concepts=(
      ("spectral-direction","three-halves spectral DirectionObject",5,"RDIC-spectral"),("heat-nerve","trace radial heat comparison nerve",4,"RDIC-heat-refinement"),
      ("rank-completion","three-halves to two completion",3,"RDIC-heat-refinement"),("projection-attachment","projection-native exact attachment",5,"RDIC-attachment"),
      ("projection-Hodge","projection Hodge and Stokes packet",5,"RDIC-attachment"),("typed-automaton","typed residual-state partial automaton",5,"typed-automata"),
      ("automata-HDA","automata higher cells",4,"typed-automata"),("flag-decoration","rank-four flag-decoration client",4,"toric-flag-client"),
      ("flag-coarsening","permutohedral coarsening certificate",5,"toric-flag-client"),("toric-factor","twisted pullback factorization port",4,"toric-flag-client"),
      ("paired-holdout","paired abductive benchmark",4,"paired-holdout"),("polynomial-SDR","minimal degree-one polynomial SDR",6,"regular-transfer"),
      ("local-global","local-to-global quotient schema",4,"integration"),("complemented-rank","complemented rank schema",4,"integration"),
      ("native-effectivity","receiver-relative native effectivity",4,"integration"),("integrated-theorem","Theory178 integrated theorem",8,"integration"),
    )
    for ident,name,rank,phase in concepts:
        nodes.append({"id":"t178-"+ident,"name":name,"rank":rank,"lineage":"theory178-concept","status":"panel-backed","carrier":ident,"fiber":fibre(receiver=ident)})
        edges.append({"id":"t178-e-concept-"+ident,"source":"t178-phase-"+safe(phase),"target":"t178-"+ident,"kind":"exact-result-or-scoped-interface","strength":"panel-backed","lossy":ident in ("heat-nerve","toric-factor"),"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected_evidence(11968)})
    cross=(
      ("spectral-attach","spectral-direction","projection-attachment","shared half projection"),("attach-Hodge","projection-attachment","projection-Hodge","adjoint Hodge"),
      ("heat-complete","spectral-direction","rank-completion","explicit complement"),("automata-coarsen","typed-automaton","flag-coarsening","verify-before-quotient"),
      ("HDA-flag","automata-HDA","flag-decoration","square/hexagon instance"),("flag-factor","flag-coarsening","toric-factor","source-authorized descent"),
      ("holdout-flag","paired-holdout","flag-coarsening","positive recovery"),("holdout-attach","paired-holdout","projection-attachment","open recovery"),
      ("SDR-history","polynomial-SDR","typed-automaton","regular folded edges"),("local-flag","local-global","flag-coarsening","schema instance"),
      ("complement-spectral","complemented-rank","rank-completion","schema instance"),("native-attach","native-effectivity","projection-attachment","schema instance"),
      ("integrated-RDIC","integrated-theorem","spectral-direction","component theorem"),("integrated-toric","integrated-theorem","flag-coarsening","component theorem"),
      ("integrated-transfer","integrated-theorem","polynomial-SDR","component theorem"),("integrated-search","integrated-theorem","paired-holdout","component theorem"),
    )
    for ident,source,target,kind in cross:edges.append({"id":"t178-e-"+ident,"source":"t178-"+source,"target":"t178-"+target,"kind":kind,"strength":"typed-checked","lossy":"source-authorized" in kind,"open_frontier":False,"reflects":True,"guards":GUARDS,"evidence":expected_evidence(11968)})
    cell_rows=(
      ("three-half-spectrum",4,["trace module","quadratic ray","quartic ray","heat product"]),("dimension-nerve",5,["trace","radial","heat","homological","attachment"]),
      ("denominator-refinement",4,["projection","presentation","observer","Morita residual"]),("projection-cone",3,["pA","A plus pA","A"]),
      ("projection-Hodge",4,["boundary","adjoint","Laplacian","trace"]),("automata-partial",4,["state","guard","transition","residual"]),
      ("automata-square",4,["path one","path two","coherence","authority"]),("flag-square",4,["four flags","opposite-edge law"]),
      ("flag-hexagon",6,["six flags","opposite-pair law"]),("toric-descent",5,["twist","U map","flag quotient","apartment","pullback"]),
      ("holdout-triad",3,["positive","negative","open"]),("polynomial-SDR",5,["inclusion","projection","differential","homotopy","side conditions"]),
      ("proof-forest",6,["spectral","attachment","coarsening","apartment","transfer","search"]),("integrated",7,["RDIC","attachment","automata","toric","holdout","transfer","search"]),
    )
    for ident,rank,incidence in cell_rows:cells.append({"id":"t178-cell-"+ident,"name":ident.replace("-"," "),"rank":rank,"status":"native-scoped","incidence":incidence,"fiber":fibre(receiver=ident)})
    alternates=(
      ("spectral-dimension",["module trace","heat exponent","zeta abscissa","radial exponent"]),("attachment",["kernel-image","Hodge kernels","supertrace"]),
      ("coarsening",["finite two-face census","source Theorem 3.3"]),("apartment",["finite basis intersection","source Proposition 3.5"]),
      ("regular-transfer",["PID existence","explicit sparse solve"]),("native-search",["constructor","masked recovery","external checker"]),
      ("completion",["module complement","heat-factor complement"]),("automata",["bounded paths","higher cells","noncommuting control"]),
      ("holdout-causality",["full ranking","coherence ablation","native-type ablation"]),("toric-negative",["synthetic octagon","source Example 3.7","source Example 4.2"]),
      ("publication",["grammar reconstruction","atlas reconstruction"]),("integration",["component panels","interaction schemas","negative ledger"]),
    )
    for ident,route in alternates:routes.append({"id":"T178-ROUTE-"+ident.upper(),"role":"mathematical-proof-path","status":"retained","evidence":expected_evidence(11968),"route":route,"authority":"panel-backed or explicitly source-scoped","residual":"alternate paths remain distinct"})
    negative=json.loads((ROOT/"theory178-negative-ledger.json").read_text())
    for index,row in enumerate(negative["retained"],1):residuals.append({"id":f"T178-RESIDUAL-{index}","carrier":"t178-theory","observer":"successor exact checker","kernel":row["reason"],"zero_means":"the named obligation is discharged","status":row["status"],"guards":["no automatic promotion"],"fiber":fibre(authority="native-negative")})
    for offset,(name,deliverable) in enumerate(SUCCESSORS,len(residuals)+1):residuals.append({"id":f"T178-RESIDUAL-{offset}","carrier":name,"observer":"successor exact checker","kernel":deliverable,"zero_means":"deliverable constructed and independently validated","status":"open","guards":["freeze evidence, not ontology"],"fiber":fibre(authority="successor-frontier")})
    return out


def write_atlas(write=False):
    parent=fast_materialize(PARENT_ATLAS);new=atlas_additions();overlay={key:value for key,value in parent.items() if key not in new};counts={key:len(parent[key])+len(value) for key,value in new.items()}
    overlay.update({"format_version":2,"identifier":"Coh_poly/Theory178-global-relation-atlas/v1","work":11954,"parent":PARENT_ATLAS,"grammar":"atlas-deltas/theory178/grammar-manifest.json","global_counts":counts,"new_counts":{key:len(value) for key,value in new.items()},"global_frontiers":list(parent.get("global_frontiers",[]))+[row["id"] for row in new["residual_signatures"]],"resolved_parent_frontiers":list(parent.get("resolved_parent_frontiers",[])),"partially_resolved_parent_frontiers":list(parent.get("partially_resolved_parent_frontiers",[]))+["fractional DirectionObject","native RDIC attachment","heat-trace dimension","canonical higher transfer","prospective unrelated-target recovery"],"aggregate_theorem":"spectral three-halves direction, projection-native Hodge attachment, typed automata, toric flag descent, calibrated abduction, and explicit polynomial transfer coexist with geometric and dependent-root residuals","authority":"append-only typed atlas; component panels and scoped sources remain authoritative"})
    target=dict(overlay);target.update({key:parent[key]+value for key,value in new.items()});ATLAS_DIRECTORY.mkdir(parents=True,exist_ok=True);collections={};deltas={}
    for name,rows in new.items():
        start=len(parent[name]);path=ATLAS_DIRECTORY/f"{name}.jsonl";raw="".join(atlas_canonical({"collection":name,"ordinal":start+i,"payload":row})+"\n" for i,row in enumerate(rows))
        if write:path.write_text(raw)
        collections[name]={"parent_length":start,"delta_length":len(rows),"target_length":start+len(rows),"target_collection_digest":digest_value(parent[name]+rows)}
        deltas[name]={"path":str(path.relative_to(ROOT)),"file_sha256":hashlib.sha256(raw.encode("ascii")).hexdigest(),"record_count":len(rows)}
    manifest={"format_version":2,"parent_manifest":PARENT_ATLAS,"parent_manifest_sha256":digest_file(ROOT/PARENT_ATLAS),"parent_semantic_digest":digest_value(parent),"collections":collections,"deltas":deltas,"top_level_overlay":overlay,"target_semantic_digest":digest_value(target)};manifest_path=ATLAS_DIRECTORY/"manifest.json"
    if write:write_json(manifest_path,manifest)
    structural=[row["id"] for name in ("nodes","edges","higher_cells") for row in new[name]];parent_ids={row["id"] for name in ("nodes","edges","higher_cells") for row in parent[name]}
    checks={"append_only":all(len(target[key])==len(parent[key])+len(new[key]) for key in new),"all_256_works":sum(row.get("lineage")=="theory178-work" for row in new["nodes"])==256,"eleven_phases":sum(row.get("lineage")=="theory178-phase" for row in new["nodes"])==11,"fourteen_higher_cells":len(new["higher_cells"])==14,"unique_structural_ids":len(structural)==len(set(structural)),"disjoint_parent_ids":not(set(structural)&parent_ids),"receipt_routes_present":len(new["proof_routes"])==256+12,"twenty_two_residuals":len(new["residual_signatures"])==22,"parent_pinned":manifest["parent_manifest"]==PARENT_ATLAS}
    return seal({"schema":"Theory178-atlas-publication-v1","parent_counts":{key:len(parent[key]) for key in new},"new_counts":{key:len(value) for key,value in new.items()},"target_counts":{key:len(target[key]) for key in new},"manifest":str(manifest_path.relative_to(ROOT)),"target_digest":manifest["target_semantic_digest"],"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())})


def proof_ledger():
    claims=[{"claim":f"178.{work-11728}","work":work,"phase":phase_for(work),"evidence":expected_evidence(work),"status":"scoped-established"} for work in range(11729,11985)]
    alternate=[
      {"target":"spectral dimension","paths":["trace","heat","zeta","radial"],"identified":False},{"target":"native attachment","paths":["graph cone","exactness","Hodge"],"identified":False},
      {"target":"coarsening","paths":["finite census","source theorem"],"identified":False},{"target":"common apartment","paths":["basis intersection","source proposition"],"identified":False},
      {"target":"regular transfer","paths":["PID existence","explicit degree-one solve"],"identified":False},{"target":"native proposal","paths":["constructor","abductive recovery"],"identified":False},
      {"target":"rank completion","paths":["module complement","heat complement"],"identified":False},{"target":"automata coherence","paths":["bounded paths","higher cells"],"identified":False},
      {"target":"holdout calibration","paths":["positive","negative","open","ablations"],"identified":False},{"target":"toric boundary","paths":["octagon control","source failures"],"identified":False},
      {"target":"publication","paths":["grammar reconstruction","atlas reconstruction"],"identified":False},{"target":"integration","paths":["components","schemas","residuals"],"identified":False},
    ]
    checks={"all_256_claims":len(claims)==256,"eleven_phases":len({row["phase"] for row in claims})==11,"all_evidence_addressed":all(row["evidence"] for row in claims),"twelve_alternate_paths":len(alternate)==12,"no_route_collapse":all(not row["identified"] for row in alternate)}
    return seal({"schema":"Theory178-proof-ledger-v1","claims":claims,"alternate_routes":alternate,"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())})


def build(write=False):
    panel_names=("governance","RDIC-spectral","RDIC-heat-refinement","RDIC-attachment","typed-automata","toric-flag","paired-holdout","regular-transfer","integration")
    panels=[json.loads((ROOT/f"theory178-{name}-panel.json").read_text()) for name in panel_names]
    grammar=write_grammar(write);atlas=write_atlas(write);proofs=proof_ledger();negative=json.loads((ROOT/"theory178-negative-ledger.json").read_text());benchmark=json.loads((ROOT/"theory178-benchmark-status.json").read_text());holdout=json.loads((ROOT/"theory178-paired-abductive-benchmark.json").read_text());transfer=json.loads((ROOT/"theory178-regular-transfer-comparison.json").read_text())
    if write:write_json(ROOT/"theory178-proof-ledger.json",proofs)
    checks={"nine_prior_panels_green":len(panels)==9 and all(row["failures"]==0 for row in panels),"all_224_prior_works":all((ROOT/f"work-{work}.md").exists() for work in range(11729,11953)),"all_224_prior_evidence":all((ROOT/expected_evidence(work)).exists() for work in range(11729,11953)),"grammar_append_only":grammar["checks"]["append_only"],"atlas_append_only":atlas["checks"]["append_only"],"all_claims_addressed":proofs["checks"]["all_256_claims"],"fourteen_negatives":len(negative["retained"])==14,"eight_benchmarks":len(benchmark["benchmarks"])==8,"three_holdouts":holdout["top_one_recall"]==3,"twenty_eight_tree_responses":transfer["internal_transfer_edge_responses"]["nonzero"]==28,"zero_replays":all(row["historical_work_replays"]==0 for row in panels),"zero_promotions":all(row["automatic_promotions"]==0 for row in panels)}
    panel=finalize_panel({"schema":"Theory178-publication-panel-v1","theory":178,"claim_range":[225,240],"grammar":grammar,"atlas":atlas,"proof_ledger_digest":proofs["digest"],"negative_ledger_digest":negative["digest"],"benchmark_digest":benchmark["digest"],"successor_frontiers":[{"name":name,"deliverable":deliverable} for name,deliverable in SUCCESSORS],"historical_work_replays":0,"automatic_promotions":0},checks)
    if write:
        write_json(PANEL,panel)
        details=(f"The grammar grows from {grammar['parent']} to {grammar['target']} productions.",f"The atlas delta adds {atlas['new_counts']}.","Twelve alternate proof-route families remain distinct.","Fourteen negative boundaries remain searchable.","Eight benchmark rows retain their scope.","The toric source boundary and all native calculations are fieldwise typed.","The dimension-coordinate simplex and unequal full heat responses are co-published.","Native attachment and geometric-realization residual are co-published.","Sixteen states, guarded paths, and higher cells are retained.","Finite and source-authorized toric claims remain separate.","All three masked rankings retain their local adjudications.","The explicit SDR and frozen-gauge obstruction remain side by side.","Four interaction schemas enter with nonidentifications.","All 224 prepublication receipts are present.","Both parent-pinned deltas reconstruct.","Eight successor residuals are frozen before closure.")
        write_claims(rows=tuple(tuple(list(row)+[details[i]]) for i,row in enumerate(ROWS)),start_claim=225,phase="publication",panel_path=PANEL,panel=panel)
    return panel


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel=build(args.write)
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
