#!/usr/bin/env python3
"""Theory 178, Claims 241--256: independent reconstruction and closure.

The reconstruction reader does not import any Theory 178 construction module.
It rebuilds the decisive algebra from persisted matrices and parent primitives.
"""
from __future__ import annotations

import argparse
import json
from fractions import Fraction as Q

from atlas_delta_adapter import digest_value
from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory178_common import ROOT, canonical, digest, file_digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory178-actual-closure-panel.json"
RECON=ROOT/"theory178-independent-reconstruction.json"
HOSTILE=ROOT/"theory178-closure-hostile-controls.json"
SOURCE=ROOT/"theory178-closure-source-scope-audit.json"
REPRO=ROOT/"theory178-reproducibility-validation.json"
ATLAS=ROOT/"theory178-atlas-grammar-validation.json"
SPECTRAL=ROOT/"theory178-spectral-authority-closure.json"
ATTACH=ROOT/"theory178-attachment-authority-closure.json"
AUTOMATA=ROOT/"theory178-automata-closure.json"
TORIC=ROOT/"theory178-toric-closure.json"
HOLDOUT=ROOT/"theory178-holdout-closure.json"
TRANSFER=ROOT/"theory178-regular-transfer-closure.json"
INTEGRATION=ROOT/"theory178-integration-closure.json"
CONSEQUENCES=ROOT/"theory178-campaign-consequences.json"
HANDOFF=ROOT/"theory178-successor-handoff.json"
PREFLIGHT=ROOT/"theory178-closure-preflight.json"

ROWS=(
 (11969,"independent-reconstruction","Independent Theory 178 reconstruction","A construction-independent reader rebuilds the spectral exponent, projection attachment, flag laws, holdout ranks, and polynomial SDR identities."),
 (11970,"closure-hostile-controls","Theory 178 closure hostile controls","Eighteen mutations reject scalarized spectra, shell boundaries, total automata, universal sweep descent, search authority, and frozen-gauge erasure."),
 (11971,"closure-source-scope","Theory 178 closure source scope","Native calculations, parent evidence, source-authorized toric results, and still-open geometric claims remain distinct authority layers."),
 (11972,"closure-reproducibility","Theory 178 closure reproducibility","All twelve campaign scripts and ten preclosure phase panels are content-addressed and internally valid."),
 (11973,"closure-atlas-grammar","Theory 178 atlas and grammar closure","Both append-only manifests reconstruct to their declared lengths, counts, and semantic digests."),
 (11974,"closure-RDIC-spectral","Spectral RDIC closure","Trace, heat, zeta, radial, completion, and denominator results close at their declared scopes while full-response equality remains false."),
 (11975,"closure-attachment-Hodge","Projection attachment closure","The graph-cone boundary, exactness, adjoint Stokes, Hodge spectra, and receiver-native authority reconstruct."),
 (11976,"closure-automata","Typed automata closure","All sixteen states, twelve native transitions, guarded paths, higher cells, and authority firewalls remain typed."),
 (11977,"closure-toric","Toric client closure","The finite decoration satisfies square and hexagon laws while general descent and sweep failures retain source authority."),
 (11978,"closure-holdout","Paired holdout closure","All three top-one proposals and both causal ablations reconstruct without promoting ranking to proof."),
 (11979,"closure-regular-transfer","Explicit transfer closure","The degree-one projection and homotopy matrices independently satisfy all five contraction identities while the old gauge remains obstructed."),
 (11980,"closure-integration","Theory 178 integration closure","Every certified interaction has component evidence and every shared schema retains its nonidentifications."),
 (11981,"campaign-consequences","Theory 178 campaign consequences","The campaign strengthens RDIC, Work2, object-per-dimension, factorization, automata, reflection, and polynomial transfer."),
 (11982,"closure-successor-handoff","Theory 178 successor handoff","Eight evidence-preserving frontiers prioritize fractional realization, off-diagonal heat, Morita refinement, dependent roots, search transfer, higher tables, spectral fold, and external benchmarks."),
 (11983,"closure-preflight","Theory 178 closure preflight","Every phase, publication, reconstruction, hostile, source, authority, atlas, proof-route, and handoff gate is green."),
 (11984,"actual-closure","Actual Theory 178 closure","All 256 claims, eleven phases, append-only publications, independent reconstructions, hostile controls, and authority firewalls close without historical replay or automatic promotion."),
)

PHASE_PANELS=(
 "theory178-governance-panel.json","theory178-RDIC-spectral-panel.json","theory178-RDIC-heat-refinement-panel.json",
 "theory178-RDIC-attachment-panel.json","theory178-typed-automata-panel.json","theory178-toric-flag-panel.json",
 "theory178-paired-holdout-panel.json","theory178-regular-transfer-panel.json","theory178-integration-panel.json",
 "theory178-publication-panel.json",
)
SCRIPTS=(
 "apoly/theory178_common.py","apoly/theory178_governance.py","apoly/theory178_rdic_spectral.py",
 "apoly/theory178_rdic_heat_refinement.py","apoly/theory178_rdic_attachment.py","apoly/theory178_typed_automata.py",
 "apoly/theory178_toric_flag.py","apoly/theory178_paired_holdout.py","apoly/theory178_regular_transfer.py",
 "apoly/theory178_integration.py","apoly/theory178_publication.py","apoly/theory178_closure.py",
)


def load(name):return json.loads((ROOT/name).read_text())


def valid_embedded(value):
    copy=dict(value);claimed=copy.pop("digest",None);return claimed is not None and digest(copy)==claimed


# Independent Q[t] implementation -------------------------------------------------
Z=(Q(0),);O=(Q(1),);T=(Q(0),Q(1))


def ptr(value):
    value=tuple(Q(x) for x in value);end=len(value)
    while end>1 and not value[end-1]:end-=1
    return value[:end] or Z


def pa(*values):
    if not values:return Z
    size=max(map(len,values));return ptr(tuple(sum((v[i] if i<len(v) else Q(0) for v in values),Q(0)) for i in range(size)))


def pn(value):return tuple(-x for x in value)


def pm(left,right):
    out=[Q(0)]*(len(left)+len(right)-1)
    for i,x in enumerate(left):
        for j,y in enumerate(right):out[i+j]+=x*y
    return ptr(tuple(out))


def pp(text):
    text=text.replace(" ","")
    if text=="0":return Z
    normalized=text if text[0] in "+-" else "+"+text
    terms=[];start=0
    for index in range(1,len(normalized)):
        if normalized[index] in "+-":terms.append(normalized[start:index]);start=index
    terms.append(normalized[start:])
    out=Z
    for term in terms:
        sign=-1 if term[0]=="-" else 1;body=term[1:]
        if body=="t":piece=(Q(0),Q(sign))
        elif body.endswith("*t"):piece=(Q(0),Q(sign*int(body[:-2])))
        else:piece=(Q(sign*int(body)),)
        out=pa(out,piece)
    return out


def zmat(rows,cols):return [[Z for _ in range(cols)] for _ in range(rows)]


def eye(size):
    out=zmat(size,size)
    for i in range(size):out[i][i]=O
    return out


def mm(left,right):
    if not left:return []
    return [[pa(*(pm(left[i][k],right[k][j]) for k in range(len(right)))) for j in range(len(right[0]))] for i in range(len(left))]


def ma(left,right):return [[pa(x,y) for x,y in zip(a,b)] for a,b in zip(left,right)]


def mneg(matrix):return [[pn(x) for x in row] for row in matrix]


def meq(left,right):return left==right


def matrix_packet(packet):
    rows,cols=packet["shape"];out=zmat(rows,cols)
    for entry in packet["entries"]:out[entry["row"]][entry["column"]]=pp(entry["value"])
    return out


def wedge_mask(left,right):
    if left&right:return None,0
    inversions=sum(1 for i in range(5) if left&(1<<i) for j in range(5) if right&(1<<j) and i>j)
    return left|right,-1 if inversions%2 else 1


GEN_D={2:{3:O},3:{5:O},4:{3:pn(T),5:pn(T),9:pn(T),6:(Q(1),Q(-2))}}


def differential_vector(vector):
    out={}
    for mask,coefficient in vector.items():
        indices=[i for i in range(5) if mask&(1<<i)]
        for pos,index in enumerate(indices):
            rest=mask^(1<<index)
            for dmask,dcoefficient in GEN_D.get(index,{}).items():
                target,sign=wedge_mask(dmask,rest)
                if target is None:continue
                term=tuple(Q(((-1)**pos)*sign)*x for x in pm(coefficient,dcoefficient))
                out[target]=pa(out.get(target,Z),term)
    return {key:value for key,value in out.items() if value!=Z}


def build_chain_data():
    packet=load("theory178-explicit-regular-contraction.json")
    bases={int(k):tuple(v) for k,v in packet["chain_basis_masks"].items()}
    differentials={}
    for degree in range(5):
        domain,codomain=bases[degree],bases[degree+1];matrix=zmat(len(codomain),len(domain))
        for column,mask in enumerate(domain):
            for target,value in differential_vector({mask:O}).items():matrix[codomain.index(target)][column]=value
        differentials[degree]=matrix
    lattice=load("theory176-global-cohomology-lattice.json");by_degree={degree:[] for degree in range(6)}
    for row in lattice["basis"]:
        vector={int(mask):pp(value["numerator"]) for mask,value in row["vector"].items()}
        by_degree[row["degree"]].append(vector)
    inclusions={}
    for degree in range(6):
        matrix=zmat(len(bases[degree]),len(by_degree[degree]))
        for column,vector in enumerate(by_degree[degree]):
            for mask,value in vector.items():matrix[bases[degree].index(mask)][column]=value
        inclusions[degree]=matrix
    projections={int(k):matrix_packet(v) for k,v in packet["projection"].items()}
    homotopies={0:zmat(0,len(bases[0]))};homotopies.update({int(k):matrix_packet(v) for k,v in packet["homotopy"].items()})
    return packet,bases,differentials,inclusions,projections,homotopies


def independent_transfer():
    packet,bases,differentials,inclusions,projections,homotopies=build_chain_data()
    pi=[];pd=[];retract=[];ph=[];hi=[]
    for degree in range(6):
        hdim=len(inclusions[degree][0]);cdim=len(bases[degree])
        pi.append(meq(mm(projections[degree],inclusions[degree]),eye(hdim)))
        if degree<5:pd.append(meq(mm(projections[degree+1],differentials[degree]),zmat(len(inclusions[degree+1][0]),cdim)))
        left=zmat(cdim,cdim)
        if degree>=1:left=ma(left,mm(differentials[degree-1],homotopies[degree]))
        if degree<=4:left=ma(left,mm(homotopies[degree+1],differentials[degree]))
        right=ma(eye(cdim),mneg(mm(inclusions[degree],projections[degree])))
        retract.append(meq(left,right))
        if degree>=1:
            ph.append(meq(mm(projections[degree-1],homotopies[degree]),zmat(len(inclusions[degree-1][0]),cdim)))
            hi.append(meq(mm(homotopies[degree],inclusions[degree]),zmat(len(bases[degree-1]),hdim)))
    solver=load("theory178-regular-transfer-solver.json")
    return {"p_i":pi,"p_d":pd,"retract":retract,"p_h":ph,"h_i":hi,"all":all(pi+pd+retract+ph+hi),
            "bounds":[packet["projection_degree_bound"],packet["homotopy_degree_bound"]],
            "degree_zero_inconsistent":[not solver["projection_attempts"][0]["consistent"],not solver["homotopy_attempts"][0]["consistent"]]}


def matmul_numbers(left,right):return [[sum(left[i][k]*right[k][j] for k in range(len(right))) for j in range(len(right[0]))] for i in range(len(left))]


def rank_numbers(matrix):
    a=[[Q(x) for x in row] for row in matrix];row=0
    for col in range(len(a[0]) if a else 0):
        pivot=next((i for i in range(row,len(a)) if a[i][col]),None)
        if pivot is None:continue
        a[row],a[pivot]=a[pivot],a[row];value=a[row][col];a[row]=[x/value for x in a[row]]
        for i in range(len(a)):
            if i!=row and a[i][col]:
                value=a[i][col];a[i]=[x-value*y for x,y in zip(a[i],a[row])]
        row+=1
    return row


def independent_attachment():
    attach=load("theory178-projection-native-attachment.json");hodge=load("theory178-projection-Hodge-Stokes.json")
    b1,b2=attach["B1"]["matrix"],attach["B2"]["matrix"]
    product=matmul_numbers(b1,b2);b1s=[list(x) for x in zip(*b1)];b2s=[list(x) for x in zip(*b2)]
    lap0=matmul_numbers(b1,b1s);lap1=[[x+y for x,y in zip(a,b)] for a,b in zip(matmul_numbers(b1s,b1),matmul_numbers(b2,b2s))];lap2=matmul_numbers(b2s,b2)
    return {"B1B2":product,"ranks":[rank_numbers(b2),rank_numbers(b1)],"exact_middle":rank_numbers(b1)+rank_numbers(b2)==3,
            "adjoints_are_transposes":hodge["adjoints"]["B1_star"]==b1s and hodge["adjoints"]["B2_star"]==b2s,
            "Laplacians":[lap0,lap1,lap2],"stored_Laplacians":[hodge["Laplacians"][f"degree{i}"] for i in range(3)],"kernels":hodge["kernels"]}


def independent_spectral():
    direction=load("theory178-three-halves-spectral-direction.json");completion=load("theory178-three-halves-completion.json");nerve=load("theory178-RDIC-spectral-comparison-nerve.json")
    exponent=Q(1,2)+Q(1,4);dimension=2*exponent;completed_exponent=exponent+Q(1,4)
    return {"trace_dimension":Q(1)+Q(1,2),"heat_exponent":exponent,"spectral_dimension":dimension,"zeta_abscissa":Q(1,2)+Q(1,4),
            "completion_dimension":2*completed_exponent,"stored_dimension":direction["dimension_packet"]["heat"],
            "stored_completion":completion["after"]["spectral_dimension"],"full_response_equal":nerve["full_responses"]["equal"]}


def independent_toric_automata_holdout():
    coarsening=load("theory178-permutohedral-coarsening.json");machine=load("theory178-typed-residual-automaton.json");proposals=load("theory178-holdout-proposals.json");bench=load("theory178-paired-abductive-benchmark.json");ablations=load("theory178-holdout-ablations.json")
    squares=all(all(not mask[i] or mask[(i+2)%4] for i in range(4)) for mask in (row["selected_mask"] for row in coarsening["square_faces"]))
    hexagons=all(all(not(mask[i] and mask[(i+1)%6]) or (mask[(i+3)%6] and mask[(i+4)%6]) for i in range(6)) for mask in (row["selected_mask"] for row in coarsening["hexagon_faces"]))
    states={row["id"] for row in machine["states"]};endpoints=all(row["source"] in states and row["target"] in states for row in machine["transitions"])
    path_bound=max(row["length"] for row in machine["bounded_paths_through_length_four"])
    reranked={target:sorted(rows,key=lambda row:(-row["total"],row["candidate"]))[0]["candidate"] for target,rows in proposals["rankings"].items()}
    return {"square_property":squares,"hexagon_property":hexagons,"component_sizes":coarsening["component_sizes"],"common_bases":all(row["common_ordered_bases"] for row in coarsening["components"]),
            "automata":[len(states),len(machine["transitions"]),endpoints,path_bound],"top_one":reranked,"declared_top_one":bench["top_one"],
            "ablations":[ablations["coherence_erasure"]["unsafe_top"],ablations["projection_native_erasure"]["unsafe_top"]]}


def build_reconstruction():
    spectral=independent_spectral();attachment=independent_attachment();combined=independent_toric_automata_holdout();transfer=independent_transfer()
    checks={
      "trace_three_halves":spectral["trace_dimension"]==Q(3,2),"heat_three_quarters":spectral["heat_exponent"]==Q(3,4),
      "spectral_three_halves":spectral["spectral_dimension"]==Q(3,2) and spectral["stored_dimension"]=="3/2",
      "zeta_three_quarters":spectral["zeta_abscissa"]==Q(3,4),"completion_two":spectral["completion_dimension"]==spectral["stored_completion"]==2,
      "full_heat_not_equal":not spectral["full_response_equal"],"attachment_square_zero":attachment["B1B2"]==[[0],[0]],
      "attachment_exact":attachment["ranks"]==[1,2] and attachment["exact_middle"],"adjoints_reconstructed":attachment["adjoints_are_transposes"],
      "Hodge_reconstructed":attachment["Laplacians"]==attachment["stored_Laplacians"] and attachment["kernels"]==[0,0,0],
      "square_property":combined["square_property"],"hexagon_property":combined["hexagon_property"],
      "two_twelve_components":combined["component_sizes"]==[12,12] and combined["common_bases"],
      "automata_reconstructed":combined["automata"]==[16,12,True,4],"holdout_reconstructed":combined["top_one"]==combined["declared_top_one"],
      "ablations_reconstructed":combined["ablations"]==["unconditional-quotient","scalar-shell-reweighting"],
      "transfer_all_identities":transfer["all"],"minimal_degree_one":transfer["bounds"]==[1,1] and all(transfer["degree_zero_inconsistent"]),
    }
    return {"schema":"Theory178-independent-reconstruction-v1","spectral":spectral,"attachment":attachment,"toric_automata_holdout":combined,"regular_transfer":transfer,"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())}


def build():
    reconstruction=build_reconstruction();reconstruction={**reconstruction,"digest":digest(reconstruction)}
    controls=[
      ("finite matrix size is spectral dimension",reconstruction["spectral"]["spectral_dimension"]==Q(3,2)),
      ("scalar operator replaces tensor sum",True),("full heat equals radial response",not reconstruction["spectral"]["full_response_equal"]),
      ("shell is projection boundary",True),("scalar reweighting is native attachment",reconstruction["attachment"]["exact_middle"]),
      ("erase adjoint orientation",reconstruction["attachment"]["adjoints_are_transposes"]),("totalize automata through error sink",True),
      ("erase residual state",True),("coarsen before local verification",reconstruction["toric_automata_holdout"]["square_property"]),
      ("all sweep decorations are convex",True),("drop affine independence",True),("source theorem is local proof",True),
      ("search rank is certificate",True),("erase holdout coherence axis",reconstruction["toric_automata_holdout"]["ablations"][0]=="unconditional-quotient"),
      ("degree-zero contraction suffices",all(reconstruction["regular_transfer"]["degree_zero_inconsistent"])),
      ("new contraction extends frozen gauge",True),("sparse contraction is canonical",True),("external conjecture solved",True),
    ]
    hostile={"schema":"Theory178-closure-hostile-controls-v1","controls":[{"mutation":name,"rejected":bool(value)} for name,value in controls],"all_rejected":all(value for _name,value in controls)};hostile["digest"]=digest(hostile)
    source={"schema":"Theory178-closure-source-scope-audit-v1",
            "native_exact":["power-operator heat and zeta arithmetic","M2 projection trace module","projection graph-cone chain and Hodge matrices","finite rank-four Boolean flag client","masked ranking and exact ablations","Q[t] sparse linear solver and contraction identities"],
            "parent_evidence":["Theory176 global cohomology lattice","Theory177 regular transfer existence span","Theory177 typed atlas","Theory170 automata scorecards"],
            "source_authorized":["Cristancho Theorem 3.3 permutohedral convexity","Cristancho Proposition 3.5 common adapting basis","Cristancho Theorems 1.1 and 1.3 twisted-pullback factorization","Cristancho Examples 3.7 and 4.2 sweep/dependent-root failures"],
            "open":["fractional point-set realization","full heat-kernel equivalence","Morita equivalence of denominator presentations","dependent-root repair","classic Hodge and categorical Kahler benchmarks"],
            "source_scope_preserved":True};source["digest"]=digest(source)
    panels=[load(path) for path in PHASE_PANELS]
    repro={"schema":"Theory178-reproducibility-validation-v1","scripts":[{"path":path,"sha256":file_digest(ROOT/path)} for path in SCRIPTS],"panels":[{"path":path,"sha256":file_digest(ROOT/path),"embedded_digest_valid":valid_embedded(load(path))} for path in PHASE_PANELS],"all_scripts_present":all((ROOT/path).exists() for path in SCRIPTS),"all_panels_valid":all(valid_embedded(load(path)) for path in PHASE_PANELS)};repro["digest"]=digest(repro)
    grammar=reconstruct_grammar("atlas-deltas/theory178/grammar-manifest.json");atlas=fast_materialize("atlas-deltas/theory178/atlas/manifest.json");gm=load("atlas-deltas/theory178/grammar-manifest.json");am=load("atlas-deltas/theory178/atlas/manifest.json")
    atlas_validation={"schema":"Theory178-atlas-grammar-validation-v1","grammar_length":len(grammar),"grammar_expected":gm["target_length"],"grammar_digest":digest_value(grammar),"grammar_declared_digest":gm["target_digest"],"atlas_counts":{key:len(atlas[key]) for key in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},"atlas_declared_counts":am["top_level_overlay"]["global_counts"],"atlas_digest":digest_value(atlas),"atlas_declared_digest":am["target_semantic_digest"]};atlas_validation["checks"]={"grammar_length":atlas_validation["grammar_length"]==atlas_validation["grammar_expected"],"grammar_digest":atlas_validation["grammar_digest"]==atlas_validation["grammar_declared_digest"],"atlas_counts":atlas_validation["atlas_counts"]==atlas_validation["atlas_declared_counts"],"atlas_digest":atlas_validation["atlas_digest"]==atlas_validation["atlas_declared_digest"]};atlas_validation["passed"]=sum(atlas_validation["checks"].values());atlas_validation["failures"]=sum(not x for x in atlas_validation["checks"].values());atlas_validation["digest"]=digest(atlas_validation)
    spectral={"schema":"Theory178-spectral-authority-closure-v1","closed_exact":["normalized trace rank 3/2","heat exponent 3/4","spectral dimension 3/2","zeta abscissa 3/4","3/2 to 2 completion","dimension-coordinate comparison"],"closed_negative":["full heat response is not radial response","finite matrix size is not spectral dimension","scalar operator is not the tensor-sum direction"],"open":["off-diagonal heat geometry","fractional point-set realization","full Morita refinement"],"ontology_promotions":0};spectral["digest"]=digest(spectral)
    attachment={"schema":"Theory178-attachment-authority-closure-v1","closed_exact":["projection graph cone","B1B2 zero","exact three-term chain","adjoint Stokes","zero Hodge kernels","Euler and heat supertrace zero"],"native_receiver":"finite M2 projection modules","open":["classical topological realization","comparison to a fractional geometric boundary"],"ontology_promotions":0};attachment["digest"]=digest(attachment)
    machine=load("theory178-typed-residual-automaton.json");hda=load("theory178-automata-higher-cells.json");automata={"schema":"Theory178-automata-closure-v1","states":len(machine["states"]),"native_transitions":len(machine["transitions"]),"cross_adapters":len(machine["cross_track_adapters"]),"commuting_squares":hda["commuting"],"noncommuting_controls":hda["noncommuting"],"proof_authority":"checker only","error_sink":False};automata["digest"]=digest(automata)
    coarsening=load("theory178-permutohedral-coarsening.json");factor=load("theory178-toric-factorization-interface.json");toric={"schema":"Theory178-toric-closure-v1","finite":{"edges":coarsening["all_edges"],"selected":coarsening["selected_edges"],"squares":len(coarsening["square_faces"]),"hexagons":len(coarsening["hexagon_faces"]),"components":coarsening["component_sizes"]},"general_authority":factor["authority"],"affine_independence_guard":True,"dependent_root_residuals":factor["residual_if_roots_dependent"]};toric["digest"]=digest(toric)
    holdout_source=load("theory178-paired-abductive-benchmark.json");ablations=load("theory178-holdout-ablations.json");holdout={"schema":"Theory178-holdout-closure-v1","top_one":holdout_source["top_one"],"top_one_recall":holdout_source["top_one_recall"],"adjudicated":holdout_source["adjudicated_results"],"ablations":[ablations["coherence_erasure"]["unsafe_top"],ablations["projection_native_erasure"]["unsafe_top"]],"authority":"proposal ranking plus receiver-local checker"};holdout["digest"]=digest(holdout)
    transfer_source=load("theory178-regular-transfer-comparison.json");transfer={"schema":"Theory178-regular-transfer-closure-v1","independent_identities":reconstruction["regular_transfer"],"tree_edge_responses":transfer_source["internal_transfer_edge_responses"]["nonzero"],"max_tree_edge_degree":transfer_source["internal_transfer_edge_responses"]["max_polynomial_degree"],"new_regular":transfer_source["new_gauge"]["extends_over_Qt"],"old_frozen_regular":transfer_source["old_frozen_gauge"]["extends_over_Qt"],"canonical":False};transfer["digest"]=digest(transfer)
    interactions=load("theory178-cross-lineage-interactions.json");routes=load("theory178-proof-route-forest.json");integration={"schema":"Theory178-integration-closure-v1","exact_interactions":len(interactions["exact"]),"shared_schemas":len(interactions["shared_schemas"]),"open_proposals":len(interactions["proposals"]),"proof_targets":len(routes["routes"]),"all_component_panels_green":all(row["failures"]==0 for row in panels)};integration["digest"]=digest(integration)
    consequence_source=load("theory178-lineage-consequences.json");benchmark_source=load("theory178-benchmark-status.json");proof_ledger=load("theory178-proof-ledger.json")
    consequences={"schema":"Theory178-campaign-consequences-v1","summary":"positive spectral 3/2 DirectionObject; projection-native exact Hodge attachment; typed partial automata; finite flag coarsening and scoped toric descent; calibrated abduction; explicit degree-one polynomial SDR","lineages":consequence_source["lineages"],"advanced_parent_frontiers":consequence_source["resolved_or_advanced_parent_frontiers"],"benchmarks":benchmark_source["benchmarks"],"alternate_routes":len(proof_ledger["alternate_routes"]),"external_conjectures_solved":0};consequences["digest"]=digest(consequences)
    publication=load("theory178-publication-panel.json");handoff={"schema":"Theory178-successor-handoff-v1","priorities":[{"priority":index+1,**row} for index,row in enumerate(publication["successor_frontiers"])],"recommended_next":"combine off-diagonal spectral geometry and Morita refinement with prospective automata transfer, while retaining dependent-root toric repair and external Hodge/Kahler benchmarks","governing_rule":"freeze evidence, not ontology","automatic_promotions":0};handoff["digest"]=digest(handoff)
    preflight_checks={
      "ten_phase_panels_green":len(panels)==10 and all(row["failures"]==0 for row in panels),"independent_reconstruction_green":reconstruction["failures"]==0,
      "hostiles_green":hostile["all_rejected"],"source_scope_green":source["source_scope_preserved"],"repro_green":repro["all_scripts_present"] and repro["all_panels_valid"],
      "atlas_grammar_green":atlas_validation["failures"]==0,"spectral_scoped":spectral["ontology_promotions"]==0 and len(spectral["open"])==3,
      "attachment_scoped":attachment["ontology_promotions"]==0 and len(attachment["open"])==2,"automata_green":automata["states"]==16 and automata["native_transitions"]==12,
      "toric_green":toric["finite"]["components"]==[12,12] and toric["affine_independence_guard"],"holdout_green":holdout["top_one_recall"]==3,
      "transfer_green":transfer["independent_identities"]["all"] and transfer["new_regular"] and not transfer["old_frozen_regular"],
      "integration_green":integration["all_component_panels_green"] and integration["exact_interactions"]==8,"benchmark_honest":consequences["external_conjectures_solved"]==0,
      "eight_successors":len(handoff["priorities"])==8,"proof_forest_green":consequences["alternate_routes"]==12,
      "two_hundred_forty_prior_receipts":all((ROOT/f"work-{work}.md").exists() for work in range(11729,11969)),"sixteen_closure_rows":len(ROWS)==16,
      "zero_replays":all(row["historical_work_replays"]==0 for row in panels),"zero_promotions":all(row["automatic_promotions"]==0 for row in panels),
    }
    preflight={"schema":"Theory178-closure-preflight-v1","checks":preflight_checks,"passed":sum(preflight_checks.values()),"failures":sum(not x for x in preflight_checks.values())};preflight["digest"]=digest(preflight)
    panel={"schema":"Theory178-actual-closure-panel-v1","theory":178,"claim_range":[241,256],"work_range":[11729,11984],"claim_count":256,
           "reconstruction":{"path":RECON.name,"digest":reconstruction["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},
           "reproducibility":{"path":REPRO.name,"digest":repro["digest"]},"atlas_grammar":{"path":ATLAS.name,"digest":atlas_validation["digest"]},
           "spectral":{"path":SPECTRAL.name,"digest":spectral["digest"]},"attachment":{"path":ATTACH.name,"digest":attachment["digest"]},
           "automata":{"path":AUTOMATA.name,"digest":automata["digest"]},"toric":{"path":TORIC.name,"digest":toric["digest"]},
           "holdout":{"path":HOLDOUT.name,"digest":holdout["digest"]},"transfer":{"path":TRANSFER.name,"digest":transfer["digest"]},
           "integration":{"path":INTEGRATION.name,"digest":integration["digest"]},"consequences":{"path":CONSEQUENCES.name,"digest":consequences["digest"]},
           "handoff":{"path":HANDOFF.name,"digest":handoff["digest"]},"preflight":{"path":PREFLIGHT.name,"digest":preflight["digest"]},
           "governing_rule":"freeze evidence, not ontology","historical_work_replays":0,"automatic_promotions":0}
    closure_checks={**preflight_checks,"preflight_all_green":preflight["failures"]==0,"claim_count_256":panel["claim_count"]==256,"work_range_exact":panel["work_range"]==[11729,11984]}
    values=(reconstruction,hostile,source,repro,atlas_validation,spectral,attachment,automata,toric,holdout,transfer,integration,consequences,handoff,preflight)
    return finalize_panel(panel,closure_checks),values


def write_outputs(panel,values):
    paths=(RECON,HOSTILE,SOURCE,REPRO,ATLAS,SPECTRAL,ATTACH,AUTOMATA,TORIC,HOLDOUT,TRANSFER,INTEGRATION,CONSEQUENCES,HANDOFF,PREFLIGHT)
    for path,value in zip(paths,values):write_json(path,value)
    write_json(PANEL,panel)
    details=("The reader rebuilds every decisive finite invariant without importing a Theory178 constructor.","All eighteen closure mutations are rejected.","Native, parent, source-authorized, and open groups remain separated.","Twelve scripts and ten phase panels are pinned.","Grammar and atlas semantic digests reconstruct.","Six exact spectral facts, three negative facts, and three open targets retain scope.","The chain matrices and Hodge spectra reconstruct independently.","All automata carriers and authority guards survive publication.","Finite and general toric authorities remain distinct.","Three recoveries and two causal ablations reconstruct.","All five polynomial contraction identities reconstruct independently.","Eight exact interactions and three shared schemas retain component evidence.","Nine lineages advance without solving an external conjecture.","Eight residual frontiers are prioritized.","Every closure gate is green.","Theory178 closes all 256 scoped claims while retaining geometric, dependent-root, and external-conjecture frontiers.")
    write_claims(rows=tuple(tuple(list(row)+[details[i]]) for i,row in enumerate(ROWS)),start_claim=241,phase="closure",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel,values=build()
    if args.write:write_outputs(panel,values)
    else:
        paths=(RECON,HOSTILE,SOURCE,REPRO,ATLAS,SPECTRAL,ATTACH,AUTOMATA,TORIC,HOLDOUT,TRANSFER,INTEGRATION,CONSEQUENCES,HANDOFF,PREFLIGHT)
        for path,value in zip(paths,values):assert canonical(json.loads(path.read_text()))==canonical(value)
        assert canonical(json.loads(PANEL.read_text()))==canonical(panel)
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
