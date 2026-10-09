"""Root full successor conservation after actual latest-change queries."""
import json,hashlib
from copy import deepcopy
from pathlib import Path
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def union(*xs):
 out=[];seen=set()
 for seq in xs:
  for v in seq:
   k=json.dumps(v,sort_keys=True)
   if k not in seen:out.append(deepcopy(v));seen.add(k)
 return out
opening=read('campaign-code/theory363/execution-scope-v1.json');adj=read('theory363-commitment-adjudication-v1.json');rows={r['commitment_id']:r for r in adj['rows']};book=read('theory363-discovery-candidates-v7.json');facets=book['facets'];assert len(facets)==13
post=read('campaign-code/theory363/postchange/receipt.json');assert post['status']=='PASS'and post['request_count']==148;by={r['id'][7:]:r for r in post['requests']if r['kind']=='parent'};assert set(by)==set(rows)
ledger=R/'discovery-frontier/commitments-v1.jsonl';raw=ledger.read_bytes();events=[json.loads(s)for s in raw.splitlines()];assert events[-1]['event']=='change'and set(events[-1]['changes']['commitment_ids'])==set(rows);assert hashlib.sha256(raw[:opening['opening_prefix']['bytes']]).hexdigest()==opening['opening_prefix']['sha256']
remaining={f['facet_id']:f['tests'][-1:]for f in facets}
# Current residuals are explicit successors, not a renamed request to replay completed tests.
remaining.update({
 't363-physical-root-conic-coprime-generation':['Produce actual marked native GL10/74-to10 and affine84 comparison matrices, inverse singular chains and retained deck/field action; compact subgroup sum is now an input.'],
 't363-kummer-affine-collar-section-charges':['Compare psi with global SNC boundary and construct joint intersection/cross-family lifts for psi nonzero, including T components; retain native84/MHS choices.'],
 't363-exact-conic-hyperplane-chow-comparison':['Transport exact rational Chow maps into marked/equivariant field and coefficient receivers and construct an actual standing Hodge/KS target correspondence.'],
 't363-work2-balanced-mismatch-global-radius':['Advance unbalanced nonuniform and multi-star phase families, actual broader all-period upper/dual constructions and higher polynomial maps.'],
 't363-rdic-original-clock-complete-reset-minorization':['Certify a quantitative full-metric heat-kernel floor and explicit original-clock lower constant; compare sharp upper bounds and extend to declared unbounded/infinite domains.'],
 't363-noncommuting-two-mode-bkm-surface':['Supply actual native smooth spectral pair/eigenvalue enclosures and explore broader mixed-mode/global Fisher constants with the actual state.'],
 't363-nambu-second-jet-algebraic-eml':['Build actual global/originalpoly object and analytic input maps; investigate corrected tensor grammar, orientation-local-system/boundary and ordered noncommuting extension.'],
 't363-selected-gamma-original-clock-laws':['Find maximal original-selected clock Mellin strip, ordinary density and measure-level Stein characterization; build quantitative law/sampling and native object/FoxH/EML maps.'],
 't363-regular-pbw-fox-filtration-receiver':['Construct missing genuine cells and nilmanifold3cell or higher resolution and compare ordered Fox/PBW to actual cubical Work2 polynomial/higher/exterior receivers, preserving nonflat guards.'],
 't363-halfline-full-neighbor-tail-recorder':['Bind full-tail inverse and affine branches to arbitrary source-machine compiler, native floor/higher chains, swept-prism and actual smooth routing/forcing/observer receiver; keep shrinking precision.'],
 't363-hsi-real-inverse-value-receiver':['Construct richer actual real-function/branch observer congruence compatible with derivative and inverse operations; preserve polynomial summands and separate historyFold.'],
 't363-actual-exponential-eml-log-primitive':['Construct actual primitive native port and wider operation-stable EML law/classification with declared real/analytic producers; no source infinity substitution.'],
 't363-hsi-corrected-prime-grid-separation':['Verify full unital Wilkie argument with its actual signature/field assumptions and relate any richer real-operation quotient through actual maps.']})
updates={
 't362-conic-integral-two-primary-generation':remaining['t363-physical-root-conic-coprime-generation']+remaining['t363-kummer-affine-collar-section-charges'],
 't362-actual-genus4-cm-order-and-parallel-splitting':remaining['t363-exact-conic-hyperplane-chow-comparison'],
 't362-commuting-expectation-relative-factorization':remaining['t363-rdic-original-clock-complete-reset-minorization'],
 't362-smooth-chiral-original-clock-entropy':remaining['t363-rdic-original-clock-complete-reset-minorization']+remaining['t363-noncommuting-two-mode-bkm-surface'],
 't362-nested-poisson-higher-density-tensor':remaining['t363-nambu-second-jet-algebraic-eml'],
 't362-faithful-filtered-heisenberg-forgets-pbw':remaining['t363-regular-pbw-fox-filtration-receiver'],
 't362-incomplete-beta-gamma-source-corrections':remaining['t363-selected-gamma-original-clock-laws'],
 't361-source-halfline-neighbor-inverse':remaining['t363-halfline-full-neighbor-tail-recorder'],
 't361-heis-native-filtered-comparisons':remaining['t363-regular-pbw-fox-filtration-receiver'],
 't361-nonkoszul-integral-exterior':remaining['t363-regular-pbw-fox-filtration-receiver'],
 't361-complete-root-pair-graph-products':remaining['t363-physical-root-conic-coprime-generation'],
 't361-source-two-parameter-conic-family':remaining['t363-kummer-affine-collar-section-charges']+remaining['t363-exact-conic-hyperplane-chow-comparison'],
 't361-algebraic-eml-actual-operations':remaining['t363-nambu-second-jet-algebraic-eml']+remaining['t363-actual-exponential-eml-log-primitive']}
future=[];attempts=[];atlas=[pin('theory363-publication.json')];activation=pin('theory363-search-activation-v2.json')
for old in opening['questions']:
 cid=old['commitment_id'];r=rows[cid];q=by[cid];assert q['query']==old['question']and q['exact_context_verified']==1
 item=deepcopy(old);attached=[f for f in facets if cid in f['parents']];item['historical_theory362_rolling_metadata']=deepcopy({k:old[k]for k in ('last_attempt_evidence','last_root_result','current_source_context_manifest','final_root_adjudication','historical_opening_scope','local_debt_transition_note')if k in old})
 for k in ('retained_guards','source_ids','watch_inputs','watch_lines'):item[k]=union(item.get(k,[]),r.get(k,[]))
 item['accepted_cross_facets']=union(item.get('accepted_cross_facets',[]),attached);item['new_facets_from_theory363']=attached
 item['watch_inputs']=union(item['watch_inputs'],['theory363-publication.json','theory363-source-context-manifest-v1.json','theory363-question-context-v1.json'],*[f['watch_inputs']for f in attached]);item['local_evidence']=union(item.get('local_evidence',[]),r['proofs']);item['integrated_local_advances']=union(item.get('integrated_local_advances',[]),r['actual_new_advances'])
 newnext='Use every inherited question/facet and completed local result as an input. '+(' '.join(s for f in attached for s in remaining[f['facet_id']])if attached else old['next_action'])
 result=r['receiver_local_adjudication']+' '+' '.join(r['actual_new_advances'])+' Actual current363 original-question watch ran after latest activation; direct exactcontexts verified, returned-versus-bounded-guard branches uncaptured in completed independent prefix; all full parents remain partial.'
 evidence=[pin('theory363-commitment-adjudication-v1.json'),r['prospective_search'],q['raw'],pin('campaign-code/theory363/postchange/receipt.json'),activation,*atlas,*r['proofs']]
 item.update(status='partial',next_action=newnext,root_theory363_next_action=newnext,historical_theory362_next_action=old['next_action'],last_root_result=result,last_attempt_evidence=evidence,final_root_adjudication=pin('theory363-commitment-adjudication-v1.json'),current_source_context_manifest=pin('theory363-source-context-manifest-v1.json'),historical_opening_scope=pin('campaign-code/theory363/execution-scope-v1.json'),current_local_inputs_from_theory363=attached,current_parent_remaining_operand=newnext)
 latest=[]
 for f in attached:latest.append(dict(facet_id=f['facet_id'],current_remaining_operand=remaining[f['facet_id']],current_interpretation_notes=f['current_local_result'],full_raw_facet_preserved=True,request_origin=pin('theory363-discovery-candidates-v7.json'),actual_current_receipt=pin('campaign-code/theory363/postchange/receipt.json')))
 for fid in {f['facet_id']for f in old.get('current_facet_receiver_interpretations',[])}&set(updates):latest.append(dict(facet_id=fid,current_remaining_operand=updates[fid],current_interpretation_notes='Theory363 integrated local compact/Chow/entropy/Nambu/regularPBW/selectedlaw/fulltail result replaces the old completed test as an input; every raw historical question and facet is retained.',full_raw_facet_preserved=True,request_origin=pin('theory363-discovery-candidates-v7.json'),actual_current_receipt=pin('campaign-code/theory363/postchange/receipt.json')))
 item['current_facet_receiver_interpretations']=union(item.get('current_facet_receiver_interpretations',[]),latest);item['local_debt_transition_note']='CompactsameHcoprimegeneration, exacthyperplaneChow, originalclockcompletepositiveentropy, noncommutingBKM,13paramradius, regularPBWFox, fulltailinverse, Nambu2jets and selectedlaws/Stein/logexp are integratedinputs; pursue their explicit new residuals and every inherited untouched facet, not replay these completed tests.';future.append(item)
 e=dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+len(attempts)+1,event='attempt',scope_id=opening['scope_id'],commitment_id=cid,question_addressed=old['question'],completion_test_addressed=old['completion_test'],result=result,outcome='partial',adjudicated_by='root',evidence=evidence,next_action=newnext,original_registered_next_action=old['original_registered_next_action'],atlas_disposition=dict(status='published',evidence=atlas,scope='Bounded local mathematical inputs and guarded complete question contexts'),revisit_triggers=union(item['watch_inputs'],item['watch_lines']),changes=dict(lines=[],inputs=[],commitment_ids=[]),automatic_promotions=0)
 for k in ('retained_facets','retained_guards','dependencies','watch_inputs','watch_lines','source_ids','accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets','pending_candidate_extensions','new_facets_from_theory363'):
  if k in item:e[k]=item[k]
 attempts.append(e)
with ledger.open('ab')as s:s.write(''.join(json.dumps(e,sort_keys=True)+'\n'for e in attempts).encode())
count=len(events)+63;successor=deepcopy(opening)
for k in ('baseline','closure_evidence'):successor.pop(k,None)
successor.update(scope_id='theory364-complete-successor-v1',execution_status='prospective',opening_event_count=count,opening_prefix=pin('discovery-frontier/commitments-v1.jsonl'),parent_scope=pin('campaign-code/theory363/execution-scope-v1.json'),questions=future,current_search_configuration=pin('theory363-search-current-v2.json'),current_manual=pin('theory363-search-manual-v2.md'),primary_frontier='Consume all completed Theory363 constructions through their stronger quantitative, marked, affine, unbalanced, higher and global receiver adapters, while every original question, old/newfacet and candidate/CP/P/action persists.',campaign_baseline_requirement='Theory364 opens only after clean committed Theory363 closure.',authority_boundary='Freeze evidence, not ontology; all broader questions partial; automatic_promotions=0')
successor['priority_order']=[remaining[f['facet_id']][0]for f in facets]+['Every untouched building/prismatic/categorical/definable/Rees/source-field/general-filler facet gets a fresh current operand/source or construction pass and after-change watch.']
successor['current_remaining_operands_from_theory363']={**updates,**remaining};successor['new_discoveries_from_theory363']=dict(queue=pin('theory363-discovery-candidates-v7.json'),facets=facets,mathematical_evidence=book['mathematical_evidence'],new_local_facets=13,new_parent_incidences=book['new_parent_incidences'],new_full_questions=0)
statuses=deepcopy(opening['local_tests_integrated_from_theory362']);statuses.update(CP5='Exactexistinghyperplanepi3 versusconicmiddle rationalChowcomparison proved; marked/equivariant/coefficient and standing maps pending',P4='Actualoldroot andconiccoprime images physicallygeneratecompactfreeintegralH3 underoldnativeangularpremise; integralChow/marking distinct',P5='Actualphysicalunmarkedcomparison proved; nativeGL10columns andrelativeintersection/deckmarking pending',P6='Allfive labelledcollarsfilled forkerpsi; psi mod3surjectiveanti; jointintersection/crossfamily and native84 remainpending')
successor['local_tests_integrated_from_theory363']=statuses
# Complete explicit current action residuals keep all literal CP/P/actions in their unchanged historical packets.
base='Use admitted actualresolveddegree9graph, exacthyperplaneChowcomparison andcompactgeneration asinputs; construct missingmarked/equivariant/field/native/affine/standing receiver maps.'
successor['current_cp_remaining_operands']={k:base for k in ('CP1','CP2','CP3','CP4','CP5','CP6')};successor['current_cp_remaining_operands'].update(CP7='Actualmarked source74target10 matrices and integralnativebasis comparison.',CP8='Actualaffine84/MHS retainedsplittings and jointfivecollar transport.',CP9='ActualstandingHodge/KS/cubic329 targetcorrespondence.')
successor['current_prym_remaining_operands']={k:base for k in ('P1','P2','P3','P4','P5','P7','P9')};successor['current_prym_remaining_operands'].update(P6=remaining['t363-kummer-affine-collar-section-charges'],P8='Actualnonabelian nodaldualgraph F5 history and Fold/nativechain map.')
successor['current_projector_action_remaining_operands']=[base,base,'MarkedQ/K/deck equivariantretainedsplitting andactualCMisogeny map.','Transport actual elliptic divisor cycles through the admitted exact rational Chow maps on scoped X powers; construct actual standing octic Hodge and Kuga-Satake target correspondences.','Construct ordinary and equivariant retained kernel/image complements with actual field/deck choices, integral and MHS-affine splittings, native84 matrices and joint intersection collar transport.']
from importlib.util import spec_from_file_location,module_from_spec
spec=spec_from_file_location('continuity_common',R/'campaign-code/theory363/discovery-prep/common.py');m=module_from_spec(spec);spec.loader.exec_module(m)
_,_,_,candidates=m.inventory(opening)
candidate_missing={
 't361-cm-rational-projector-successor':['Actualmarked source74/target10 graphmatrix, equivariantretainedchoice/CMfield adapter, affine84/MHS transport and standingHodge/KS map afterexactpi3Chowcomparison.'],
 't361-actual-nodal-conic-cover':['Actualnode/intersection andnonflatFano source graph/native realization, integralcoefficient correspondences andfullnonabelian history; completecover/rank calculations are integratedinputs.'],
 't361-conic-incidence-compact-three-local':['Exactintegral orZ_(3) Chow incidencewithtorsionguards, actualnativeGL10 andoldroot/conic relativebasis columns; freeBettioddlocal andcoprimegeneration alreadyinputs.'],
 't361-conic-marked-affine-comparison':remaining['t363-kummer-affine-collar-section-charges']+remaining['t363-physical-root-conic-coprime-generation'],
 't361-conic-normalized-quotient-field-guards':['ActualmarkedQ/K/deck action through retainedquotient/isogeny andChowconjugator, preservingconductor3/coefficient2/9 andnoncommutingchoice guards.'],
 't361-conic-fold-gluing-and-current-search':['ActualnodaldualgraphF5 andfivepuncture nonabelianhistory into fullrecorder/Fold/nativehigherchain receiver; suppliedguardedproposal construction andexactsource-literalcontext routing.']}
assert set(candidate_missing)==set(candidates)
successor['pending_candidate_current_remaining_operands']={fid:dict(missing_receiver_maps=candidate_missing[fid],integrated_inputs=deepcopy(statuses))for fid in candidates}
sp='planning/after-theory363/scope-v1.json';write(sp,successor)
md='next-campaign-after-theory363.md';(R/md).write_text('# Complete frontier after Theory363\n\nAll63 original questions remain partial. All old facet variants/actions persist; every new result is an input and every unfinished adapter is mandatory.\n\n[Full successor]('+sp+').\n\n'+'\n'.join('- '+v for v in successor['priority_order'])+'\n')
write('discovery-frontier/manifest-v11.json',dict(schema='ResearchFrontierManifest-v11',campaign='Theory363',parent_manifest=pin('discovery-frontier/manifest-v10.json'),event_count=count,event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),questions=78,closed=15,pending=63,root_adjudication=pin('theory363-commitment-adjudication-v1.json'),publication=atlas,scope=pin(sp),successor=pin(md),automatic_promotions=0))
x=deepcopy(opening);x.update(execution_status='executed',prospective_descriptor=pin('campaign-code/theory363/execution-scope-v1.json'),closure_evidence=dict(prospective_search=[pin('campaign-code/theory363/discovery-prep/sealed-v3/execution-coverage-v1.json'),pin('campaign-code/theory363/postchange/receipt.json')],source_mechanisms=[pin('theory363-source-context-manifest-v1.json'),pin('theory363-commitment-adjudication-v1.json')],atlas_publication=atlas,successor_scope=[pin(sp)]));ep='campaign-code/theory363/execution-scope-v2.json';write(ep,x)
p=read('research-frontier-current.json');p.update(schema='ResearchFrontierCurrent-v9',frontier_manifest=pin('discovery-frontier/manifest-v11.json'),scope=pin(md),commitment_scope=pin(sp),operational_search=pin('theory363-search-current-v2.json'),closure='python3 apoly/research_commitments.py closure --scope '+ep,validate='python3 apoly/research_commitments.py validate --scope '+sp,status='Theory363 actual fullcoverage complete; synthesis/closure commits pending; complete Theory364 frontier conserved',native_execution_added=False);(R/'research-frontier-current.json').write_text(json.dumps(p,sort_keys=True,indent=2)+'\n')
write('theory363-frontier-coverage-v1.json',dict(status='PASS',actual_after_change_attempts=63,events=count,full_parent_closures=0,successor=pin(sp),executed=pin(ep),root_adjudication=pin('theory363-commitment-adjudication-v1.json'),postchange=pin('campaign-code/theory363/postchange/receipt.json'),new_facets=13,automatic_promotions=0,campaign_committed=False))
print('PASS complete63 lossless successor; actualafterchange attempts; eventcount',count)
