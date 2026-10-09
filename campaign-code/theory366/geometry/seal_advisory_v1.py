#!/usr/bin/env python3
from pathlib import Path
import json,gzip,hashlib,datetime
P=Path(__file__).resolve().parent
root=Path.cwd()
scope_path=Path('campaign-code/theory366/execution-scope-v1.json')
scope=json.loads(scope_path.read_text())
cluster=json.loads(Path('campaign-code/theory366/continuity/opening-advisory-packet-v1.json').read_text())['recommended_clusters']['geometry']
queries=Path('campaign-code/theory366/discovery-prep/runs/prospective-v1/queries')
pin=lambda f:{'path':str(f),'bytes':Path(f).stat().st_size,'sha256':hashlib.sha256(Path(f).read_bytes()).hexdigest()}
save=lambda n,x:(P/n).write_text(json.dumps(x,indent=2)+'\n')
parents={q['commitment_id']:q for q in scope['questions']if q['commitment_id']in cluster['primary_parents']}
assert len(parents)==15
payload=json.dumps({'schema':'Theory366GeometryLosslessParents-v1','scope':pin(scope_path),'full_original_parent_records':parents},sort_keys=True).encode()
(P/'complete-inherited-contexts-v1.json.gz').write_bytes(gzip.compress(payload,mtime=0))

N='CM7-nodal-comparison-proof-v1.md';I='integral-middle-choice-proof-v1.md';U='genus2-universal-monodromy-proof-v1.md';T='literal329-diagonal-plane-proof-v1.md';H='hermitian-frobenius-descent-proof-v1.md'
routes={
'hodge-cubic329-producer-growth':([T,I,H],'New literal329 three-parameter graph-plane incidence has integer ideal (2,a-1,b-1,c), so it supplies no characteristiczero surface. The compact Fermat middle Chow projector is now integral with actual point/line choices, and smooth Hermitian gluing is narrowed by conjugation; neither is a329 cycle.','Broader literal329 Grassmannian/surface incidence and marked pairings against Qh²+Q[S]; actual target correspondence from fixed compiler.'),
'hodge-cubic329-target-membership':([T],'The actual extension-valued plane family is empty in characteristiczero, with a vertical F2 member and no mod4 lift. This family cannot produce an independently certified target outside the current span.','An independently certified rational Hodge target on literal329 and a surface/class whose exact coefficients and pairings hit it; no target inferred from rank or another carrier.'),
'compiler-global-retained-choice':([N,I,U],'Actual CM7 ordinary blowup gives nodal nearby-cycle comparison with integral rank6 retained, while its cusp map kills H1. Actual point/line choices give an integral compact middle idempotent and explicit difference from rational hyperplane choice. Genus2 boundary gluing and swap are realized familywise.','Native GL10/74-to10/84 and filtered-chain inverse, actual conic seam chains, retained-choice field/deck/MHS comparison, standing target maps and all separate universal Jacobian obligations.'),
'retained-splitting-parallel-transfer':([I,N],'The actual geometric e3(P,ℓ) provides an integral compact middle choice, with homologicallytrivial choice differences retained. Its fullG81 conjugation transports the choices rather than preserving a fixed Chow projector. CM7 marked cycles have constant integral transport on the explicit nodal receiver.','Integral equivariant or native weight/splitting fibre maps; actual group/local-system/building coefficient adapter remains with the separately assigned original wrap2/truncation guards.'),
'hodge-kuga-satake-tensor':([N,I],'Actual fixed-CM7 graph/divisor surface transport is now supplied through an explicit constant stable receiver; Fermat compact middle choice is integral. Fresh exact-KS sources still require the actual full even Clifford receiver and prescribed correspondence.','Actual S,T,q,W,w,E,A and CH²(S×A²) realizing j_w(v)(a)=vaw; literal CH⁴(X²×S) or another honest source map, coefficient decomposition and Todd/variance guards.'),
'poly-affine-period-compactification':([I,N],'The same-open SNC model has an integral geometric compact middle comparison β*↔β_* and actual integral middle idempotent; this does not mark the native10/84 lattice. CM7 now exhibits a precise contrasting nearby-cycle normalization guard. Fresh motivic-nearby-cycle source equality is not a filtered-period identity.','Actual native84 filtered inverse singular chains, all orientations/periods/weight extensions, five primitive compact mod3 directions plus separate boundary gluing; no change to index3^73 or nonsplit Z9+Z3⁴.'),
'compiler-multi-rees-degeneration':([N],'The actual dependent tripleRees has a proper flat nodal replacement with explicit charts zξ=τ, τ=t1t2²t3³, marked integral H1 and regular frame powers5,3,1. Stabilization is the constant good-reduction curve. No logCY theorem imported.','Independent valuations on an actual logCY receiver, literal other-target degeneration, original conic/SNC marked chain comparison and native/filtered maps remain separate.'),
'compiler-genus2-jacobian-gluing':([U,I],'Fresh original genus2 source yields actual normalized sheaf-gluing kernel, chamber/degree/swap data, unordered boundary H2 invariant rank1 versus fixedfibre rank6, and actual universal z_sep/z_zero codim2 cycle candidates. Fixed CM7/genus4 carriers are not substitutions for this universal stack.','Construct the remaining six unmarked or fifteen marked universal cycle maps, localization relations, exact target pairings and chamber/swap/Leray comparison; candidate independence remains undecided.'),
'compiler-definable-algebraization':([N,U],'The explicit CM7 blowup chart equations and proper graph comparison are honest algebraic incidences; no definable-to-equations existence result is used to assert effectiveness. Fresh definable-Chow source retains closedness/properness and no Hodge cycle implication.','Actual unspecified definable compiler incidence and effective ideal reconstruction/source hypotheses, global target comparison; root closedmoment Floer transport remains separately guarded.'),
'hermitian-integral-saturation':([H,T],'Actual F4/F2 conjugation gives an integral23-matrix,12/11 eigenspaces and swaps two of three gluing cosets. Conjugation stability of the full geometric lattice excludes those two index2 alternatives without parity. Only the explicit fixed halfcoset remains. Singular329 mod2 rejects a smooth Hermitian cast.','Actual surface in fixed coset (square14,h² pairing5), characteristic2 all-cycle parity proof or independent full numerical lattice theorem; no characteristiczero/nativeFermat cast.'),
'compiler-gale-higher-target-cycle-producer':([N,T],'Actual CM7 smooth stable receiver preserves graph/divisor surface producer and rational switch contraction; the original cusp alone loses it. Fresh Gale source still needs a full CM-supplied/tensor-generic actual target, and literal329 diagonal family contributes no characteristiczero cycle.','Literal new higher-target correspondence and certified coefficients; full tensor-genericity, return graph degree/shift and original Gale source hypotheses.'),
'compiler-cm-primitive-field-extension':([N],'The primitive K7 genus3 carrier now has an explicit K7-equivariant nodal comparison, integral marking and graph/divisor transport; its rational field/type is unchanged, and central normalization alone is not the middle receiver.','Broader primitive or degenerate non-Lefschetz CM field/type with actual source maps and divisor kernels; literal329/octic/KS adapters, no genus2 universal substitution.'),
'cubic329-planes-away-directrix':([T],'A concrete away-directrix diagonal graph family is solved over all characteristiczero extensions via exact integer incidence ideal. Its unique F2 point is vertical, fails mod4 lifting and lies on singular reduction. This is a bounded exact parameter-family verdict.','Larger Grassmannian chart or different actual surface family on the pinned characteristiczero polynomial, class trace and marked pairings; full plane/surface question pending.'),
'poly-snc-integral-weight-comparison':([I,H],'Actual β graph pushpull on fullsame-open SNC model transports an integral choice-retaining compact middle projector. Conjugation guards on a separate Hermitian lattice narrow its own gluing question. Neither supplies native affine weight splitting.','Physical compact/native10 and affine84 maps, all actual SNC/conic intersection transport chains, retained splitting fibre and full integral MHS extension; unchanged3-primary affine defects.'),
'affine-pochhammer-full-period-producer':([I,N],'Fresh Pochhammer fullquestion search exposes signed node/orbit and Gale-return mechanisms, whose native seam/character inputs are unsupplied. The new compact integral projector does not generate primitive H3 periods; CM7 normalized nearby cycles offer an actual changed geometric receiver, not a native84 cast.','Actual oriented affine cycles outside exhausted graph-product family, five compact mod3 directions plus boundary direction, all84 physical period/weight/seam comparisons.')}

consumption=[];parent_pass=[]
for cid,q in parents.items():
    raw=queries/'parent'/(cid+'.json.gz');assert raw.exists(),cid
    x=json.loads(gzip.decompress(raw.read_bytes()));assert x['actual_public_source_call']and x['status']=='PASS'
    a=x['actual_query'];libs=[]
    for lib in a.get('literature_candidates',{}).get('libraries',[]):
        libs.append({'library':lib['library'],'returned_mechanisms':lib.get('mechanisms',{}).get('matches',[])})
    consumption.append({'commitment_id':cid,'raw_actual_query':pin(raw),'all_returned_literature_branches':libs,
      'all_branch_names':list(a),'retained_full_original_context':True,'native_checker_calls':0,
      'selected_primary_source_pass':pin(P/'source-selection-v1.json'),'automatic_promotions':0})
    proofs,result,debt=routes[cid]
    parent_pass.append({'commitment_id':cid,'question':q['question'],'completion_test':q['completion_test'],
      'full_original_parent_ref':{'path':str(P/'complete-inherited-contexts-v1.json.gz'),'json_pointer':'/full_original_parent_records/'+cid},
      'new_substantive_pass':result,'proofs':[pin(P/f)for f in proofs],
      'fresh_source_query':pin(raw),'remaining_exact_operand':debt,'original_next_action_retained':q['original_registered_next_action'],
      'full_current_facet_interpretations':q['current_facet_receiver_interpretations'],
      'current_operative_facets_attempted':[z['facet_id']for z in q['current_facet_receiver_interpretations']],
      'authority':'new written receiver-local derivation / finite checks / explicit source-premised guards; root review pending',
      'atlas_disposition_advice':'typed scoped result or guarded residual; no full parent closure','full_parent_closed':False,'automatic_promotions':0})
save('fresh-parent-source-consumption-v2.json',{'schema':'Theory366GeometryFreshSourceConsumption-v2','parents':consumption,'all15_actual_public_parent_queries_consumed':True,'automatic_promotions':0})
save('parent-pass-routing-v1.json',{'schema':'Theory366GeometryFullParentPass-v1','parents':parent_pass,'parent_count':15,'parent_closures':0,'automatic_promotions':0})

facet_pass=[];missing=[]
for q in parents.values():
    for pos,v in enumerate(q['current_facet_receiver_interpretations']):
        fid=v['facet_id'];raw=queries/'facet'/(fid+'.json.gz')
        if not raw.exists():missing.append(fid)
        proofs,result,debt=routes[q['commitment_id']]
        facet_pass.append({'commitment_id':q['commitment_id'],'facet_id':fid,'interpretation_index':pos,
          'full_variant_receiver':v,'new_receiver_attempt':result,'applicability_guard':'Named new carrier and coefficient class retained; no analogy promotes the actual raw variant.',
          'receiver_local_proofs':[pin(P/f)for f in proofs],
          'actual_full_parent_query':pin(queries/'parent'/(q['commitment_id']+'.json.gz')),
          'actual_facet_query':pin(raw)if raw.exists()else None,
          'precise_missing_native_operand':v['current_remaining_operand'],
          'new_producer_does_not_close_parent':True,'automatic_promotions':0})
save('full-facet-pass-v1.json',{'schema':'Theory366GeometryFullFacetPass-v1','all_current_interpretations':facet_pass,
  'current_interpretation_incidence_count':len(facet_pass),'unique_operative_facet_ids':sorted(set(z['facet_id']for z in facet_pass)),
  'facet_specific_queries_not_yet_captured':sorted(set(missing)),'full_parent_query_includes_complete_variant_context':True,'automatic_promotions':0})

results=[
 {'facet_id':'t366-CM7-nodal-middle-comparison','parents':['compiler-multi-rees-degeneration','compiler-cm-primitive-field-extension','compiler-definable-algebraization','compiler-global-retained-choice','compiler-gale-higher-target-cycle-producer','hodge-kuga-satake-tensor'],
  'claim':'Explicit proper CM7 nodal blowup and dependent triplebasechange retain integral H1 rank6 with identity monodromy and regular Hodge frame5,3,1; actual order7 graphs and fixed surface/divisor transport persist. Cusp map still kills H1.',
  'proof':pin(P/N),'checks':pin(P/'exact-geometry-receipt-v1.json'),'authority':'written receiver-local proof with pinned blowup/nodal/constant-family foundations; finite chart checks distinct',
  'debt':'Native marks and other-target correspondence, general independent logCY valuations and non-isotrivial comparison.',
  'guards':['C7 genus3 overQ; graphs overK7','constant stabilized receiver','three valuations dependent','threebase totalspace neednotregular','no smooth Chow motive at cusp','no standing Hodge target']},
 {'facet_id':'t366-Fermat-integral-choice-middle-projector','parents':['compiler-global-retained-choice','retained-splitting-parallel-transfer','poly-snc-integral-weight-comparison','poly-affine-period-compactification','affine-pochhammer-full-period-producer','hodge-cubic329-producer-growth','hodge-kuga-satake-tensor'],
  'claim':'Actual Q point and Q line construct integral orthogonal compact middle Chow projector with degree1 compositions; explicit choice difference from rational hyperplane projector, actual integral pullback to commonSNC model.',
  'proof':pin(P/I),'checks':pin(P/'exact-geometry-receipt-v1.json'),'authority':'written integral Chow composition with foundational pushpull/blowup laws; finite literal line check distinct',
  'debt':'Native physical GL10/84 maps, fullG81 integral invariance, actual primitive H3 cycle realization and affine MHS splitting.',
  'guards':['literal Fermat P4 cubicthreefold','integral compact choice','not fullG81 invariant Chow projector','Artin centres retained','no native weight splitting','no homologicallytrivial Chow equality inferred']},
 {'facet_id':'t366-literal329-vertical-plane-incidence','parents':['cubic329-planes-away-directrix','hodge-cubic329-producer-growth','hodge-cubic329-target-membership','hermitian-integral-saturation','compiler-gale-higher-target-cycle-producer'],
  'claim':'Entire diagonal graph-plane incidence scheme on literal329 is SpecF2 with ideal(2,a−1,b−1,c); no characteristiczero extension-valued member and no mod4 lift. Actual specialplane meets singular reduction at two points.',
  'proof':pin(P/T),'checks':pin(P/'exact-geometry-receipt-v1.json'),'authority':'exact integer coefficient identity plus written finite family interpretation',
  'debt':'Other plane/surface families and actual marked target pairings on characteristiczero cubic329.',
  'guards':['bounded threeparameter family','full polynomial pinned','extension-valued result exact','no global plane exclusion','singular329 mod2 differs smoothHermitian','no new characteristiczero cycle']},
 {'facet_id':'t366-genus2-universal-boundary-monodromy','parents':['compiler-genus2-jacobian-gluing','compiler-global-retained-choice'],
  'claim':'Actual separating universal sheaf gluing with stability/degree/rigidification/swap produces universal boundary cycle candidates; ordered H2 monodromy invariants rank2, unordered rank1, versus fixedfibre H2 rank6.',
  'proof':pin(P/U),'checks':pin(P/'exact-geometry-receipt-v1.json'),'authority':'written receiver-local monodromy argument plus exact sheaf recipe with primary general-stability foundation; universal cycle independence remains candidate',
  'debt':'Allsix unmarked/fifteen marked global cycle maps, localization relations and exact same-stack target pairing certificate; chamber and special-locus graph comparisons.',
  'guards':['universal genus2 DMstack','Qcycles afterfinitequotient','induced degreechamber','same-stack notfixedfibre','z_sep/z_zero independence undecided','noCM7 genus substitution']},
 {'facet_id':'t366-Hermitian-Frobenius-gluing-restriction','parents':['hermitian-integral-saturation','hodge-cubic329-producer-growth','poly-snc-integral-weight-comparison'],
  'claim':'Actual F4/F2 cycle-conjugation integral involution has12/11 eigenspaces,15 fixedplanes; discriminant action fixesone and exchanges2cosets. Fullgeometric lattice stability leavesonlyone possibleindex2gluing, without allcycle parity.',
  'proof':pin(P/H),'checks':pin(P/'hermitian-frobenius-receipt-v1.json'),'authority':'new exact marked fieldaction plus written stable-overlattice argument; prior plane/fullrank foundations explicit',
  'debt':'Actual surface in fixedhalfcoset(square14,h²pair5), allcycle characteristic2parity or independent integralnumerical theorem.',
  'guards':['smoothHermitianchar2receiver','cycleconjugation versusuntwistedFrobenius','fullgeomN stable','invariantcoset notactualcycle','nocharzero/nativeFermat cast','allcycleparity unproved']}
]
for r in results:r.update(automatic_promotions=0,full_parent_closed=False,native_port_admitted=False)
save('new-discoveries-v1.json',{'schema':'Theory366GeometryNewDiscoveries-v1','discoveries':results,'automatic_promotions':0})
save('advisory-packet-v1.json',{'schema':'Theory366GeometryAdvisoryPacket-v1','status':'SEALED_AUTHOR_ADVICE_ROOT_REVIEW_PENDING',
 'sealed_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'ownership':'campaign-code/theory366/geometry only; root solely integrates/promotes/commits',
 'baseline':pin('theory366-baseline.json'),'scope':pin(scope_path),'blind_freeze':pin('campaign-code/theory366/blind/freeze-manifest-v1.json'),
 'complete_parent_records':pin(P/'complete-inherited-contexts-v1.json.gz'),'full_parent_pass':pin(P/'parent-pass-routing-v1.json'),
 'full_facet_pass':pin(P/'full-facet-pass-v1.json'),'actual_source_consumption':pin(P/'fresh-parent-source-consumption-v2.json'),
 'fresh_primary_sources':[pin(P/f)for f in ['source-selection-v1.json','source-selection-projector-addendum-v1.json','source-selection-plane-addendum-v1.json']],
 'results':results,'checks':[pin(P/'exact-geometry-receipt-v1.json'),pin(P/'hermitian-frobenius-receipt-v1.json')],
 'preserved_failed_drafts':[pin(P/f)for f in ['exact-check-failed-v1.json','exact-check-failed-v2.json','exact-check-failed-v3.json']],
 'parent_count':15,'historical_facet_ids':cluster['all_historical_facets'],'operative_facet_ids':cluster['current_operative_facets'],
 'facet_specific_query_pending':sorted(set(missing)),'all_actual_full_parent_queries_executed':True,'automatic_promotions':0,
 'parent_closures':0,'formal_Lean_claims':0,'native_ports_admitted':0,'mirrors_read_only':True,
 'required_root_followup':['fresh independent written-proof reconstruction and hostile checks','verify general induced genus2 degree chamber and optional cycle-candidate independence','consume remaining facet-specific query captures if still running','root manual receiver-local admission and full postchange watcher pass','retain all original fullparent/facet debts in successor']})
print(json.dumps({'status':'SEALED_ADVISORY','parents':len(parents),'operative_facets':len(cluster['current_operative_facets']),'full_interpretation_incidences':len(facet_pass),'new_discoveries':len(results),'pending_specific_facet_queries':len(set(missing))}))
