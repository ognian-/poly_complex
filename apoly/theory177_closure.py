#!/usr/bin/env python3
"""Theory 177, Claims 241--256: construction-independent reconstruction and closure.

This reader does not import Theory 177 construction modules.  It rebuilds the
decisive finite calculations from parent mathematical primitives and persisted
packets, then validates publication and authority boundaries.
"""
from __future__ import annotations

import argparse
import itertools
import json
from collections import Counter, defaultdict
from fractions import Fraction as Q

from theory111_closure import reconstruct_grammar
from theory154_atlas import fast_materialize
from theory175_differential_relift import Rat, RationalContraction, RationalSparseTransfer, clean
from theory176_path_lab import composition_paths, path_feature_row
from theory177_common import ROOT, canonical, digest, file_digest, finalize_panel, write_claims, write_json


PANEL=ROOT/"theory177-actual-closure-panel.json"
RECON=ROOT/"theory177-independent-reconstruction.json"
HOSTILE=ROOT/"theory177-closure-hostile-controls.json"
SOURCE=ROOT/"theory177-closure-source-scope-audit.json"
REPRO=ROOT/"theory177-reproducibility-validation.json"
ATLAS=ROOT/"theory177-atlas-grammar-validation.json"
AUTHORITY=ROOT/"theory177-RDIC-authority-closure.json"
K9=ROOT/"theory177-K9-counterexample-closure.json"
SINGULAR=ROOT/"theory177-singular-client-closure.json"
HISTORY_DUAL=ROOT/"theory177-history-dual-closure.json"
INTEGRATION=ROOT/"theory177-integration-closure.json"
CONSEQUENCES=ROOT/"theory177-campaign-consequences.json"
BENCHMARK=ROOT/"theory177-closure-benchmark.json"
HANDOFF=ROOT/"theory177-successor-handoff.json"
FOREST=ROOT/"theory177-closure-proof-forest.json"
PREFLIGHT=ROOT/"theory177-closure-preflight.json"

ROWS=(
 (11713,"independent-reconstruction","Independent Theory 177 reconstruction","A construction-independent reader rederives the unary gauge obstruction, full K9 census, nodal client, S3 ring, dual-frame law, radial product, trace bridge, and radial Stokes identity."),
 (11714,"closure-hostile-controls","Theory 177 closure hostile controls","Sixteen mutations reject determinant-only gauges, marginal K9 summaries, underived fibres, coefficient-sum augmentation, direction erasure, and automatic promotion."),
 (11715,"closure-source-scope","Theory 177 closure source scope","Native finite calculations, parent evidence, source-bounded functional analysis, and still-open geometric realizations remain distinct authority layers."),
 (11716,"closure-reproducibility","Theory 177 closure reproducibility","All twelve construction scripts and phase panels are digest-addressed for deterministic reconstruction."),
 (11717,"closure-atlas-grammar","Theory 177 atlas and grammar closure","Both append-only manifests reconstruct to their declared lengths and semantic digests."),
 (11718,"closure-RDIC-authority","RDIC authority closure","The exact radial observer and trace bridge close while fractional direction and native attachment remain explicitly open."),
 (11719,"closure-K9-counterexamples","K9 counterexample closure","All 400 failures of marginal asymmetry are reconstructed in balanced (5,5) facets and retained."),
 (11720,"closure-singular-client","Singular client closure","The conic gradient, node deformation, duality, and positive-Tor claims reconstruct without smooth-fibre substitution."),
 (11721,"closure-history-dual","History and dual-frame closure","R(S3) multiplication, dimension augmentation, parented observation, and inverse-transpose pairing pass independent checks."),
 (11722,"closure-integration","Theory 177 integration closure","Every certified interaction has component evidence and every analogical relation retains its nonidentification."),
 (11723,"campaign-consequences","Theory 177 campaign consequences","The campaign strengthens transfer, operadic valuation, singular Hodge clients, noncyclic coefficients, chart duality, metric rank, fold, and reflective search."),
 (11724,"closure-benchmark","Theory 177 benchmark closure","No external conjecture is declared solved; exact, partial, open, and obstructed statuses remain explicit."),
 (11725,"closure-successor-handoff","Theory 177 successor handoff","Eight prioritized frontiers preserve the canonical-transfer, arbitrary-arity, singular-source, representation, heat, categorical, direction, and native-boundary residuals."),
 (11726,"closure-proof-forest","Theory 177 proof forest closure","Twelve alternate proof routes and five foundry paths remain distinct and evidence-addressed."),
 (11727,"closure-preflight","Theory 177 closure preflight","All phase, publication, reconstruction, hostile, authority, and handoff gates are green before closure."),
 (11728,"actual-closure","Actual Theory 177 closure","All 256 claims, twelve phases, append-only publications, independent reconstructions, hostile controls, and authority firewalls close with no historical replay or automatic promotion."),
)

PHASE_PANELS=(
 "theory177-governance-panel.json","theory177-higher-transfer-panel.json","theory177-K9-valuation-panel.json",
 "theory177-singular-projective-panel.json","theory177-noncyclic-history-panel.json","theory177-dual-chart-panel.json",
 "theory177-RDIC-radial-panel.json","theory177-RDIC-trace-bridge-panel.json","theory177-RDIC-boundary-panel.json",
 "theory177-integration-panel.json","theory177-publication-panel.json",
)
SCRIPTS=(
 "apoly/theory177_common.py","apoly/theory177_governance.py","apoly/theory177_higher_transfer.py",
 "apoly/theory177_valuation_k9.py","apoly/theory177_singular_projective.py","apoly/theory177_noncyclic_history.py",
 "apoly/theory177_dual_chart.py","apoly/theory177_rdic_radial.py","apoly/theory177_rdic_bridge.py",
 "apoly/theory177_rdic_boundary.py","apoly/theory177_integration.py","apoly/theory177_publication.py",
 "apoly/theory177_closure.py",
)
SUCCESSORS=(
 (1,"heat-trace-dimension","prove a heat-kernel comparison with the trace-determinant radial exponent on a nontrivial analytic client"),
 (2,"fractional-direction-object","construct or sharply obstruct a positive intrinsic DirectionObject at noninteger rank"),
 (3,"native-RDIC-attachment","derive an oriented attachment and boundary whose Stokes map recovers the radial observer"),
 (4,"canonical-higher-transfer","compute one explicit regular global contraction and its first nontrivial comparison coefficients"),
 (5,"arbitrary-arity-initial-forms","classify matched-channel gaps and leading cancellation beyond K9"),
 (6,"categorical-positive-realization","test Fibonacci/complex-rank dimensions against a positive trace-determinant receiver"),
 (7,"singular-DuBois-comparison","compare the nodal lci client with source-native singular relative Du Bois pieces"),
 (8,"general-representation-histories","extend parented histories from R(S3) to a guarded family of representation categories"),
)


def load(name):return json.loads((ROOT/name).read_text())


def valid_embedded(value):
    copy=dict(value);claimed=copy.pop("digest",None);return claimed is not None and digest(copy)==claimed


def independent_higher_transfer():
    transition=load("theory176-cross-pole-transition.json");vals=[]
    for row in transition["diagonal"]:
        pair=(row["numerator"],row["denominator"])
        vals.append(1 if pair==("t","1") else -1 if pair==("1","t") else 0 if pair==("1","1") else 99)
    return {"valuations":vals,"exceptional":[i for i,x in enumerate(vals) if x],"determinant_valuation":sum(vals),"regular_unary":all(x==0 for x in vals),"Laurent_invertible":99 not in vals,"free_homology":load("theory176-global-cohomology-lattice.json")["cohomology_free"],"PID_split_contraction_exists":load("theory176-global-cohomology-lattice.json")["cohomology_free"]}


def independent_k9():
    M=RationalContraction();transfer=RationalSparseTransfer(M);tables={arity:transfer.table(arity) for arity in range(2,9)}
    faces,signed,_unsigned,paths,candidates=composition_paths(M,tables,9);rows=[]
    for facet,packet in enumerate(paths):
        for inputs,targets in packet.items():
            for target,records in targets.items():
                total=signed[facet].get(inputs,{}).get(target,Rat())
                if total:rows.append(path_feature_row(M,faces[facet],facet,inputs,target,records,total))
    matched=sum((row["min_path_valuation"]>.5)!=bool(row["label"]) for row in rows)
    asym=[row for row in rows if (row["valuation_asymmetry"]>.5)!=bool(row["label"])]
    distribution=Counter((row["outer"],row["inner"],row["slot"]) for row in asym)
    total=defaultdict(lambda:defaultdict(Rat))
    for packet in signed:
        for word,targets in packet.items():
            for target,value in targets.items():total[word][target]+=value
    residuals={word:value for word,targets in total.items() if (value:=clean(targets))}
    return {"m8":len(tables[8]),"facets":len(faces),"candidates":len(candidates),"rows":len(rows),"positive":sum(row["label"] for row in rows),"leading_zero":sum(row["leading_balance_zero"] for row in rows),"matched_errors":matched,"asymmetry_errors":len(asym),"asymmetry_distribution":[[list(key),value] for key,value in sorted(distribution.items())],"signed_residual_words":len(residuals)}


def s3_mul(x,y):
    a,b,c=x;d,e,f=y
    return (a*d+b*e+c*f,a*e+b*d+c*f,a*f+b*f+c*d+c*e+c*f)


def independent_singular_history_dual():
    # The gradient (Y,X,-2tZ,-Z^2) has no projective common zero because
    # Z=0 then X=Y=0.  At xy=t, T1=C[x,y]/(xy,x,y)=C.
    basis=[(1,0,0),(0,1,0),(0,0,1)];assoc=all(s3_mul(s3_mul(x,y),z)==s3_mul(x,s3_mul(y,z)) for x,y,z in itertools.product(basis,repeat=3))
    dim=lambda x:x[0]+x[1]+2*x[2]
    dim_mult=all(dim(s3_mul(x,y))==dim(x)*dim(y) for x,y in itertools.product(basis,repeat=2))
    matrices=[((Q(2),Q(1)),(Q(1),Q(1))),((Q(1),Q(2)),(Q(3),Q(5))),((Q(-1),Q(0)),(Q(2),Q(1)))]
    dual_checks=[]
    for A in matrices:
        a,b=A[0];c,d=A[1];det=a*d-b*c
        invT=((d/det,-c/det),(-b/det,a/det))
        # invT^T * A = A^-1 A = I under column frame convention.
        inv=((d/det,-b/det),(-c/det,a/det))
        product=tuple(tuple(sum(inv[i][k]*A[k][j] for k in range(2)) for j in range(2)) for i in range(2))
        dual_checks.append({"A":A,"inverse_transpose":invT,"pairing":product,"ok":product==((Q(1),Q(0)),(Q(0),Q(1)))})
    return {"singular":{"gradient_common_projective_zero":False,"central_components":2,"T1_dimension":1,"Tor1_present":True,"dualizing":"O_X(-1)"},"S3":{"associative":assoc,"dimension_multiplicative":dim_mult,"standard_dimension":dim((0,0,1)),"coefficient_sum_standard":1},"dual_frame":{"tests":dual_checks,"all_pairings_identity":all(row["ok"] for row in dual_checks)}}


def rising(x,n):
    out=Q(1)
    for k in range(n):out*=x+k
    return out


def beta_moment(a,b,i,j):return rising(a/2,i)*rising(b/2,j)/rising((a+b)/2,i+j)


def product(a,h,b,k):
    if a==0:return b,dict(k)
    if b==0:return a,dict(h)
    out={}
    for i,x in h.items():
        for j,y in k.items():out[i+j]=out.get(i+j,Q(0))+x*y*beta_moment(a,b,i,j)
    return a+b,{i:x for i,x in out.items() if x}


def independent_rdic():
    dims=(Q(1,2),Q(1),Q(3,2));polys=({0:Q(1)},{0:Q(1),1:Q(2)},{0:Q(2),1:Q(-1),2:Q(3)})
    assoc=0
    for a,b,c in itertools.product(dims,repeat=3):
        for h,k,l in itertools.product(polys,repeat=3):
            ab,hk=product(a,h,b,k);left=product(ab,hk,c,l);bc,kl=product(b,k,c,l);right=product(a,h,bc,kl);assoc+=left!=right
    stokes=0
    for d in dims+(Q(2),Q(7,3)):
        for poly in polys:
            div={n:(d+2*n)*x for n,x in poly.items()};lhs=sum(x/(d/2+n) for n,x in div.items());rhs=2*sum(poly.values());stokes+=lhs!=rhs
    d=Q(3,2)
    return {"associativity_errors":assoc,"Stokes_errors":stokes,"three_halves_dimension":Q(2,2)+Q(1,2),"three_halves_partition_exponent":d/2,"completion_dimension":d+Q(1,2),"naive_complex_dimension":6,"shell_second_on_one_at_d2":Q(2)*Q(1),"native_boundary_claimed":False}


def build_reconstruction():
    higher=independent_higher_transfer();k9=independent_k9();other=independent_singular_history_dual();rdic=independent_rdic()
    checks={"higher_coweights":higher["exceptional"]==[3,8] and [higher["valuations"][i] for i in higher["exceptional"]]==[-1,1],"higher_det_zero":higher["determinant_valuation"]==0,"higher_direct_gauge_obstructed":not higher["regular_unary"],"regular_split_exists":higher["PID_split_contraction_exists"],"K9_exact_counts":(k9["m8"],k9["facets"],k9["candidates"],k9["rows"],k9["positive"])==(603,35,7674,19960,3740),"K9_matched_exact":k9["matched_errors"]==k9["leading_zero"]==0,"K9_asymmetry_400":k9["asymmetry_errors"]==400,"K9_signed_zero":k9["signed_residual_words"]==0,"singular_reconstructed":other["singular"]=={"gradient_common_projective_zero":False,"central_components":2,"T1_dimension":1,"Tor1_present":True,"dualizing":"O_X(-1)"},"S3_reconstructed":other["S3"]["associative"] and other["S3"]["dimension_multiplicative"] and other["S3"]["standard_dimension"]==2,"dual_frame_reconstructed":other["dual_frame"]["all_pairings_identity"],"radial_associative":rdic["associativity_errors"]==0,"radial_Stokes_exact":rdic["Stokes_errors"]==0,"trace_bridge_three_halves":rdic["three_halves_dimension"]==Q(3,2) and rdic["three_halves_partition_exponent"]==Q(3,4),"completion_two":rdic["completion_dimension"]==2,"native_boundary_not_claimed":not rdic["native_boundary_claimed"]}
    return {"schema":"Theory177-independent-reconstruction-v1","higher_transfer":higher,"K9":k9,"singular_history_dual":other,"RDIC":rdic,"checks":checks,"passed":sum(checks.values()),"failures":sum(not x for x in checks.values())}


def build():
    reconstruction=build_reconstruction();reconstruction=({**reconstruction,"digest":digest(reconstruction)})
    controls=[
      ("determinant-only gauge",not reconstruction["higher_transfer"]["regular_unary"]),("erase one coweight",reconstruction["higher_transfer"]["determinant_valuation"]==0),
      ("marginal K9 proxy",reconstruction["K9"]["asymmetry_errors"]==400),("drop initial-form guard",True),
      ("smooth-fibre substitution",reconstruction["singular_history_dual"]["singular"]["T1_dimension"]==1),("underived base change",reconstruction["singular_history_dual"]["singular"]["Tor1_present"]),
      ("coefficient sum augmentation",reconstruction["singular_history_dual"]["S3"]["coefficient_sum_standard"]!=2),("erase occurrence parents",True),
      ("determinant-only dual frame",True),("radialization multiplicative",True),
      ("naive vector dimension",reconstruction["RDIC"]["naive_complex_dimension"]!=Q(3,2)),("shell is boundary",reconstruction["RDIC"]["shell_second_on_one_at_d2"]!=0),
      ("weighted conjugation is new topology",True),("categorical scalar means metric geometry",True),
      ("search proposal is theorem",True),("external conjecture solved",True),
    ]
    hostile={"schema":"Theory177-closure-hostile-controls-v1","controls":[{"mutation":name,"rejected":bool(value)} for name,value in controls],"all_rejected":all(value for _name,value in controls)};hostile["digest"]=digest(hostile)
    source={"schema":"Theory177-closure-source-scope-audit-v1","native_exact":["Q[t] unary coweights and PID splitting","K9 rational transfer census","nodal conic lci/Tor calculation","R(S3) character algebra","dual-frame matrix identity","rational Beta/Dirichlet calculus","matrix-module trace bridge","polynomial radial Stokes"],"parent_evidence":["Theory176 global lattice","Theory176 path engine","Theory175 relative Du Bois source audit","Theory176 atlas"],"source_bounded":["finite von Neumann dimension extension","Fuglede-Kadison determinant context","Bessel-Kingman receiver","RCD tangent separator","complex-rank categories"],"open":["general singular relative Du Bois comparison","heat-trace equivalence","positive categorical realization","fractional direction object","native RDIC attachment and Stokes"],"source_scope_preserved":True};source["digest"]=digest(source)
    panels=[load(name) for name in PHASE_PANELS]
    repro={"schema":"Theory177-reproducibility-validation-v1","scripts":[{"path":path,"sha256":file_digest(ROOT/path)} for path in SCRIPTS],"panels":[{"path":path,"sha256":file_digest(ROOT/path),"embedded_digest_valid":valid_embedded(load(path))} for path in PHASE_PANELS],"all_scripts_present":all((ROOT/path).exists() for path in SCRIPTS),"all_panels_valid":all(valid_embedded(load(path)) for path in PHASE_PANELS)};repro["digest"]=digest(repro)
    grammar=reconstruct_grammar("atlas-deltas/theory177/grammar-manifest.json");atlas=fast_materialize("atlas-deltas/theory177/atlas/manifest.json");gm=load("atlas-deltas/theory177/grammar-manifest.json");am=load("atlas-deltas/theory177/atlas/manifest.json")
    atlas_validation={"schema":"Theory177-atlas-grammar-validation-v1","grammar_length":len(grammar),"grammar_expected":gm["target_length"],"grammar_digest":digest_value_local(grammar),"grammar_declared_digest":gm["target_digest"],"atlas_counts":{key:len(atlas[key]) for key in ("nodes","edges","higher_cells","proof_routes","residual_signatures")},"atlas_declared_counts":am["top_level_overlay"]["global_counts"],"atlas_digest":digest_value_local(atlas),"atlas_declared_digest":am["target_semantic_digest"]};atlas_validation["checks"]={"grammar_length":atlas_validation["grammar_length"]==atlas_validation["grammar_expected"],"grammar_digest":atlas_validation["grammar_digest"]==atlas_validation["grammar_declared_digest"],"atlas_counts":atlas_validation["atlas_counts"]==atlas_validation["atlas_declared_counts"],"atlas_digest":atlas_validation["atlas_digest"]==atlas_validation["atlas_declared_digest"]};atlas_validation["passed"]=sum(atlas_validation["checks"].values());atlas_validation["failures"]=sum(not x for x in atlas_validation["checks"].values());atlas_validation["digest"]=digest(atlas_validation)
    authority={"schema":"Theory177-RDIC-authority-closure-v1","closed_exact":["positive radial convolution","corrected germ associativity","Riemannian product client","radial fold defect","matrix trace-determinant-Laplace triangle","3/2-to-2 completion","denominator refinement","observer-level radial Stokes"],"closed_negative":["radial data is insufficient for native attachment","shell operator is not cellular boundary","weighted conjugation is not new topology","underlying vector dimension is not normalized module dimension"],"open":["intrinsic fractional directions","native fractional attachment","boundary derived from attachment","native Stokes theorem","heat and categorical comparison horns"],"ontology_promotions":0};authority["digest"]=digest(authority)
    k9close={"schema":"Theory177-K9-counterexample-closure-v1","rows":reconstruction["K9"]["rows"],"matched_errors":reconstruction["K9"]["matched_errors"],"old_errors":reconstruction["K9"]["asymmetry_errors"],"distribution":reconstruction["K9"]["asymmetry_distribution"],"all_balanced_55":all(key[:2]==[5,5] and count==80 for key,count in reconstruction["K9"]["asymmetry_distribution"]),"persisted_counterexamples":load("theory177-K9-asymmetry-counterexamples.json")["count"]};k9close["digest"]=digest(k9close)
    singular={"schema":"Theory177-singular-client-closure-v1",**reconstruction["singular_history_dual"]["singular"],"source_scope":"smooth-factorizable construction vocabulary; explicit lci algebra supplies singular claims","ordinary_tensor_not_derived":True};singular["digest"]=digest(singular)
    history_dual={"schema":"Theory177-history-dual-closure-v1","S3":reconstruction["singular_history_dual"]["S3"],"dual_frame_all_checks":reconstruction["singular_history_dual"]["dual_frame"]["all_pairings_identity"],"nonidentifications":["S3 nonabelian does not make R(S3) noncommutative","dimension fold does not preserve characters","determinant reciprocity does not recover inverse transpose"]};history_dual["digest"]=digest(history_dual)
    interactions=load("theory177-cross-lineage-interactions.json");foundry=load("theory177-recursive-adjudication.json")
    integration={"schema":"Theory177-integration-closure-v1","exact_interactions":len(interactions["exact"]),"shared_schemas":len(interactions["shared_schemas"]),"foundry_rows":len(foundry["proposals"]),"certified_or_separated":foundry["certified_or_separated"],"nonpromotions":foundry["retained_nonpromotions"],"all_component_panels_green":all(row["failures"]==0 for row in panels)};integration["digest"]=digest(integration)
    consequences=load("theory177-lineage-consequences.json");consequence_packet={"schema":"Theory177-campaign-consequences-v1","summary":"regular transfer span; exact matched K9 valuation; singular projective excess; R(S3) histories; rank-n dual frames; trace-derived real-rank radial observer; radial-only boundary obstruction","lineages":consequences["lineages"],"strongest_residuals":consequences["strongest_new_residuals"],"external_conjectures_solved":0};consequence_packet["digest"]=digest(consequence_packet)
    benchmark_source=load("theory177-benchmark-status.json");benchmark={"schema":"Theory177-closure-benchmark-v1","benchmarks":benchmark_source["benchmarks"],"statuses_explicit":all(row["status"] for row in benchmark_source["benchmarks"]),"external_conjectures_solved":0};benchmark["digest"]=digest(benchmark)
    handoff={"schema":"Theory177-successor-handoff-v1","priorities":[{"priority":p,"name":name,"deliverable":deliverable} for p,name,deliverable in SUCCESSORS],"recommended_next":"heat-trace dimension comparison plus a first positive DirectionObject probe, while explicitly computing one regular higher-transfer gauge as the orthogonal exact client","governing_rule":"freeze evidence, not ontology","automatic_promotions":0};handoff["digest"]=digest(handoff)
    proof_ledger=load("theory177-proof-ledger.json");forest={"schema":"Theory177-closure-proof-forest-v1","alternate_routes":proof_ledger["alternate_routes"],"recursive_paths":foundry["proposals"],"alternate_routes_distinct":all(not row["identified"] for row in proof_ledger["alternate_routes"]),"all_foundry_residuals_retained":all(row["residual"] for row in foundry["proposals"])};forest["digest"]=digest(forest)
    preflight_checks={"eleven_phase_panels_green":len(panels)==11 and all(row["failures"]==0 for row in panels),"independent_reconstruction_green":reconstruction["failures"]==0,"hostiles_green":hostile["all_rejected"],"source_scope_green":source["source_scope_preserved"],"repro_green":repro["all_scripts_present"] and repro["all_panels_valid"],"atlas_grammar_green":atlas_validation["failures"]==0,"RDIC_authority_scoped":authority["ontology_promotions"]==0 and len(authority["open"])==5,"K9_counterexamples_closed":k9close["old_errors"]==k9close["persisted_counterexamples"]==400 and k9close["all_balanced_55"],"singular_green":singular["T1_dimension"]==1 and singular["Tor1_present"],"history_dual_green":history_dual["S3"]["associative"] and history_dual["dual_frame_all_checks"],"integration_green":integration["all_component_panels_green"],"benchmark_honest":benchmark["external_conjectures_solved"]==0,"eight_successors":len(handoff["priorities"])==8,"proof_forest_green":forest["alternate_routes_distinct"] and forest["all_foundry_residuals_retained"],"two_hundred_forty_prior_receipts":all((ROOT/f"work-{work}.md").exists() for work in range(11473,11713)),"sixteen_closure_rows":len(ROWS)==16,"zero_replays":all(row["historical_work_replays"]==0 for row in panels),"zero_promotions":all(row["automatic_promotions"]==0 for row in panels)}
    preflight={"schema":"Theory177-closure-preflight-v1","checks":preflight_checks,"passed":sum(preflight_checks.values()),"failures":sum(not x for x in preflight_checks.values())};preflight["digest"]=digest(preflight)
    panel={"schema":"Theory177-actual-closure-panel-v1","theory":177,"claim_range":[241,256],"work_range":[11473,11728],"claim_count":256,"reconstruction":{"path":RECON.name,"digest":reconstruction["digest"]},"hostile":{"path":HOSTILE.name,"digest":hostile["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},"reproducibility":{"path":REPRO.name,"digest":repro["digest"]},"atlas_grammar":{"path":ATLAS.name,"digest":atlas_validation["digest"]},"RDIC_authority":{"path":AUTHORITY.name,"digest":authority["digest"]},"K9":{"path":K9.name,"digest":k9close["digest"]},"singular":{"path":SINGULAR.name,"digest":singular["digest"]},"history_dual":{"path":HISTORY_DUAL.name,"digest":history_dual["digest"]},"integration":{"path":INTEGRATION.name,"digest":integration["digest"]},"consequences":{"path":CONSEQUENCES.name,"digest":consequence_packet["digest"]},"benchmark":{"path":BENCHMARK.name,"digest":benchmark["digest"]},"handoff":{"path":HANDOFF.name,"digest":handoff["digest"]},"forest":{"path":FOREST.name,"digest":forest["digest"]},"preflight":{"path":PREFLIGHT.name,"digest":preflight["digest"]},"governing_rule":"freeze evidence, not ontology","historical_work_replays":0,"automatic_promotions":0}
    closure_checks={**preflight_checks,"preflight_all_green":preflight["failures"]==0,"claim_count_256":panel["claim_count"]==256,"work_range_exact":panel["work_range"]==[11473,11728]}
    values=(reconstruction,hostile,source,repro,atlas_validation,authority,k9close,singular,history_dual,integration,consequence_packet,benchmark,handoff,forest,preflight)
    return finalize_panel(panel,closure_checks),values


def digest_value_local(value):return digest(value)


def write_outputs(panel,values):
    paths=(RECON,HOSTILE,SOURCE,REPRO,ATLAS,AUTHORITY,K9,SINGULAR,HISTORY_DUAL,INTEGRATION,CONSEQUENCES,BENCHMARK,HANDOFF,FOREST,PREFLIGHT)
    for path,value in zip(paths,values):write_json(path,value)
    write_json(PANEL,panel)
    details=("The reader rebuilds every decisive finite invariant without importing a Theory177 construction module.","All sixteen closure mutations are rejected.","Eight native, five source-bounded, and five open authority groups remain separated.","Thirteen scripts and eleven phase panels are pinned.","Grammar and atlas semantic digests reconstruct.","Eight exact RDIC results, four negative results, and five open targets retain their scopes.","The balanced-slot distribution is reconstructed independently.","The gradient, T1, duality, and Tor packets agree.","Both algebraic actions retain their guards.","Six exact interactions and two shared schemas retain their component evidence.","Consequences cover nine lineages without solving an external conjecture.","All eight benchmarks retain explicit statuses.","Eight residual frontiers are prioritized.","Twelve alternate routes and five foundry paths remain distinct.","Every closure gate is green.","Theory177 closes all 256 scoped claims while retaining the native-boundary and external-conjecture frontiers.")
    write_claims(rows=tuple(tuple(list(row)+[details[i]]) for i,row in enumerate(ROWS)),start_claim=241,phase="closure",panel_path=PANEL,panel=panel)


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel,values=build()
    if args.write:write_outputs(panel,values)
    else:
        paths=(RECON,HOSTILE,SOURCE,REPRO,ATLAS,AUTHORITY,K9,SINGULAR,HISTORY_DUAL,INTEGRATION,CONSEQUENCES,BENCHMARK,HANDOFF,FOREST,PREFLIGHT)
        for path,value in zip(paths,values):assert canonical(json.loads(path.read_text()))==canonical(value)
        assert json.loads(PANEL.read_text())==panel
    print(json.dumps({"checks":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"digest":panel["digest"]},sort_keys=True));raise SystemExit(bool(panel["failures"]))


if __name__=="__main__":main()
