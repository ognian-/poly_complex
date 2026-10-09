"""Root complete successor; execute only after actual current4 watched receipt."""
import json,hashlib,importlib.util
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
opening=read('campaign-code/theory364/execution-scope-v1.json');adj=read('theory364-commitment-adjudication-v1.json');rows={r['commitment_id']:r for r in adj['rows']};book=read('theory364-discovery-candidates-v2.json');facets=book['facets'];assert len(facets)==19
post=read('campaign-code/theory364/postchange/receipt.json');assert post['status']=='PASS'and post['request_count']==170 and post['uncaptured_branches']==0 and post['fresh_root_query_calls']==170
by={r['id'][7:]:r for r in post['requests']if r['kind']=='parent'};assert set(by)==set(rows)
ledger=R/'discovery-frontier/commitments-v1.jsonl';raw=ledger.read_bytes();events=[json.loads(s)for s in raw.splitlines()];assert events[-1]['sequence']==572 and events[-1]['event']=='change'and set(events[-1]['changes']['commitment_ids'])==set(rows)
assert hashlib.sha256(raw[:opening['opening_prefix']['bytes']]).hexdigest()==opening['opening_prefix']['sha256']
remaining={f['facet_id']:f['remaining_operands'] for f in facets}
# Retain the fresh question at its first registered form as well as its admitted variant.
registered=deepcopy(read('theory364-discovery-candidates-v1.json')['facets'])
for name in ['geometry-persistent-questions-v1.json','additional-persistent-questions-v1.json','history-persistent-question-v1.json','araki-persistent-question-v1.json','joint-prism-persistent-questions-v1.json','nambu-persistent-questions-v1.json','stein-persistent-question-v1.json','extended-persistent-questions-v1.json']:
 registered+=deepcopy(read('campaign-code/theory364/root/'+name)['facets'])
assert len(registered)==19
alias={}
for f in facets:
 a=f['full_advisory_proposal_preserved'];fid=a.get('facet_id')
 if fid and fid!=f['facet_id']:alias[fid]=f['facet_id']
assert len(alias)==3
updates={}
mapping={
 't363-physical-root-conic-coprime-generation':['t364-fermat-graph-matrix-tensor-cycle-compiler','t364-joint-snc-all-conic-affine-lifts'],
 't363-kummer-affine-collar-section-charges':['t364-joint-snc-all-conic-affine-lifts'],
 't363-exact-conic-hyperplane-chow-comparison':['t364-equivariant-averaged-chow-projector-lift','t364-fermat-graph-hodge-tensor-compiler'],
 't363-work2-balanced-mismatch-global-radius':['t364-unequal-star-nonuniform-work2-radius'],
 't363-rdic-original-clock-complete-reset-minorization':['t364-quantitative-fullmetric-original-clock-entropy','t364-araki-normal-ancillary-clock-decay'],
 't363-noncommuting-two-mode-bkm-surface':['t364-quantitative-fullmetric-original-clock-entropy'],
 't363-nambu-second-jet-algebraic-eml':['t364-global-orientation-density-tensor','t364-ordered-nambu-matrix-hostiles'],
 't363-selected-gamma-original-clock-laws':['t364-original-clock-dirichlet-gamma-realization','t364-original-selected-measure-Stein-characterization','t364-positive-cut-FoxH-clock-mixture'],
 't363-regular-pbw-fox-filtration-receiver':['t364-heisenberg-mapping-torus-three-cell','t364-native-graph-Heisenberg-higher-receiver'],
 't363-halfline-full-neighbor-tail-recorder':['t364-selected-branch-singular-prism-compiler','t364-recorder-heisenberg-history-collision'],
 't363-hsi-real-inverse-value-receiver':['t364-analytic-germ-operation-congruence','t364-unital-HSI-enriched-Fold-boundary'],
 't363-actual-exponential-eml-log-primitive':['t364-real-EML-threejet-family'],
 't363-hsi-corrected-prime-grid-separation':['t364-unital-HSI-enriched-Fold-boundary']}
for fid,ids in mapping.items():updates[fid]=union(*[remaining[v]for v in ids])
older={
 't362-conic-integral-two-primary-generation':['t363-physical-root-conic-coprime-generation','t363-kummer-affine-collar-section-charges'],
 't362-actual-genus4-cm-order-and-parallel-splitting':['t363-exact-conic-hyperplane-chow-comparison'],
 't362-commuting-expectation-relative-factorization':['t363-rdic-original-clock-complete-reset-minorization'],
 't362-smooth-chiral-original-clock-entropy':['t363-rdic-original-clock-complete-reset-minorization','t363-noncommuting-two-mode-bkm-surface'],
 't362-nested-poisson-higher-density-tensor':['t363-nambu-second-jet-algebraic-eml'],
 't362-faithful-filtered-heisenberg-forgets-pbw':['t363-regular-pbw-fox-filtration-receiver','t363-halfline-full-neighbor-tail-recorder'],
 't362-incomplete-beta-gamma-source-corrections':['t363-selected-gamma-original-clock-laws'],
 't361-source-halfline-neighbor-inverse':['t363-halfline-full-neighbor-tail-recorder'],
 't361-heis-native-filtered-comparisons':['t363-regular-pbw-fox-filtration-receiver'],
 't361-nonkoszul-integral-exterior':['t363-regular-pbw-fox-filtration-receiver'],
 't361-complete-root-pair-graph-products':['t363-physical-root-conic-coprime-generation'],
 't361-source-two-parameter-conic-family':['t363-kummer-affine-collar-section-charges','t363-exact-conic-hyperplane-chow-comparison'],
 't361-algebraic-eml-actual-operations':['t363-nambu-second-jet-algebraic-eml','t363-actual-exponential-eml-log-primitive']}
for fid,ids in older.items():updates[fid]=union(*[updates[v]for v in ids])
for fid,target in alias.items():remaining[fid]=remaining[target]
future=[];attempts=[];atlas=[pin('theory364-publication.json')];activation=pin('theory364-search-activation-v1.json')
for old in opening['questions']:
 cid=old['commitment_id'];r=rows[cid];q=by[cid];assert q['query']==old['question']and q['exact_context_verified']==1 and q['source_query_branch_captured']is True
 item=deepcopy(old);attached=[f for f in facets if cid in f['parents']];pending=[f for f in registered if cid in f['parents']]
 item['historical_theory363_rolling_metadata']=deepcopy({k:old[k]for k in ('last_attempt_evidence','last_root_result','current_source_context_manifest','final_root_adjudication','historical_opening_scope','local_debt_transition_note','current_parent_remaining_operand')if k in old})
 for k in ('retained_guards','source_ids','watch_inputs','watch_lines'):item[k]=union(item.get(k,[]),r.get(k,[]))
 item['accepted_cross_facets']=union(item.get('accepted_cross_facets',[]),pending,attached);item['new_facets_from_theory364']=attached
 item['watch_inputs']=union(item['watch_inputs'],['theory364-publication.json','theory364-source-context-manifest-v1.json','theory364-question-context-v1.json'],*[f['watch_inputs']for f in attached]);item['local_evidence']=union(item.get('local_evidence',[]),r['proofs']);item['integrated_local_advances']=union(item.get('integrated_local_advances',[]),r['actual_new_advances'])
 newnext='Use every inherited full question/facet and integrated local result as an input. '+(' '.join(s for f in attached for s in remaining[f['facet_id']])if attached else old['next_action'])
 result=r['receiver_local_adjudication']+' '+' '.join(r['actual_new_advances'])+' Fresh actual current4 full-question Source branch saved: '+q['status']+'. Exact original context independently retained; broader parent remains partial.'
 evidence=[pin('theory364-commitment-adjudication-v1.json'),r['prospective_search'],q['raw'],pin('campaign-code/theory364/postchange/receipt.json'),activation,*atlas,*r['proofs']]
 item.update(status='partial',next_action=newnext,root_theory364_next_action=newnext,historical_theory363_next_action=old['next_action'],last_root_result=result,last_attempt_evidence=evidence,final_root_adjudication=pin('theory364-commitment-adjudication-v1.json'),current_source_context_manifest=pin('theory364-source-context-manifest-v1.json'),historical_opening_scope=pin('campaign-code/theory364/execution-scope-v1.json'),current_local_inputs_from_theory364=attached,current_parent_remaining_operand=newnext)
 latest=[]
 activeids={f['facet_id']for f in old.get('current_facet_receiver_interpretations',[])}
 for fid in activeids&set(updates):latest.append(dict(facet_id=fid,current_remaining_operand=updates[fid],current_interpretation_notes='New current4 graph/all-S/quantitative-normal/density/full-unequal/genuine-cell/prism/real-germ inputs integrate earlier local debt; all raw variants/source guards preserved.',full_raw_facet_preserved=True,request_origin=pin('theory364-discovery-candidates-v2.json'),actual_current_receipt=pin('campaign-code/theory364/postchange/receipt.json')))
 for f in attached:
  ids=[f['facet_id']]+[a for a,t in alias.items()if t==f['facet_id']]
  for fid in ids:latest.append(dict(facet_id=fid,current_remaining_operand=remaining[fid],current_interpretation_notes=f['current_local_result'],author_facet_alias_of=f['facet_id']if fid!=f['facet_id']else None,full_raw_facet_preserved=True,request_origin=pin('theory364-discovery-candidates-v2.json'),actual_current_receipt=pin('campaign-code/theory364/postchange/receipt.json')))
 item['current_facet_receiver_interpretations']=union(item.get('current_facet_receiver_interpretations',[]),latest);item['local_debt_transition_note']='Explicit graph-cycle algebra/tensor compiler, H9 Hermite repair, all-S joint affine lifts, quantitative and arbitrary-normal-ancillary clock decay, positive density/strips/sampling/Stein, full unequal cone, genuine Heis3cell/changed nativegraph/nonflat derivedH3, actual historycollision/selected prism and real3jet/germ/unit boundaries are inputs; pursue every new residual and untouched inherited facet.';future.append(item)
 e=dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+len(attempts)+1,event='attempt',scope_id=opening['scope_id'],commitment_id=cid,question_addressed=old['question'],completion_test_addressed=old['completion_test'],result=result,outcome='partial',adjudicated_by='root',evidence=evidence,next_action=newnext,original_registered_next_action=old['original_registered_next_action'],atlas_disposition=dict(status='published',evidence=atlas,scope='Bounded actual new local mathematics and complete guarded original question contexts'),revisit_triggers=union(item['watch_inputs'],item['watch_lines']),changes=dict(lines=[],inputs=[],commitment_ids=[]),automatic_promotions=0)
 for k in ('retained_facets','retained_guards','dependencies','watch_inputs','watch_lines','source_ids','accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets','pending_candidate_extensions','new_facets_from_theory364'):
  if k in item:e[k]=item[k]
 attempts.append(e)
with ledger.open('ab')as s:s.write(''.join(json.dumps(e,sort_keys=True)+'\n'for e in attempts).encode())
count=len(events)+63;successor=deepcopy(opening)
for k in ('baseline','closure_evidence'):successor.pop(k,None)
successor.update(scope_id='theory365-complete-successor-v1',execution_status='prospective',opening_event_count=count,opening_prefix=pin('discovery-frontier/commitments-v1.jsonl'),parent_scope=pin('campaign-code/theory364/execution-scope-v1.json'),questions=future,current_search_configuration=pin('theory364-search-current-v1.json'),current_manual=pin('theory364-search-manual-v1.md'),primary_frontier='Transport actual graph/Hodge producers into standing targets and integral/native marks; all-S singular maps into native84/T/MHS; original clock density/normal decay into native object/FoxH/EML; full unequal and genuine higher cells into original poly/Work2/exterior; retain free history, actual prism and faithful germ guards. Every original question/facet/source/action remains mandatory.',campaign_baseline_requirement='Successor opens only after clean committed Theory364 closure.',authority_boundary='Freeze evidence, not ontology; broader parents partial; automatic_promotions=0')
successor['priority_order']=[remaining[f['facet_id']][0]for f in facets]+['Every untouched categorical/building/prismatic/Rees/definable/field/general-filler facet receives fresh investigation and after-change watch.']
successor['current_remaining_operands_from_theory364']={**updates,**remaining};successor['new_discoveries_from_theory364']=dict(queue=pin('theory364-discovery-candidates-v2.json'),facets=facets,full_first_registered_variants=registered,author_facet_aliases=alias,mathematical_evidence=book['mathematical_evidence'],new_root_local_facets=19,new_parent_incidences=book['new_parent_incidences'],new_full_questions=0)
statuses=deepcopy(opening['local_tests_integrated_from_theory363']);statuses.update(CP5='Exact graph/pi3 CM matrix basis and rational H9 Hermite conic choice proved; physical integral/native/field comparison still guarded',CP6='Explicit rational graph/hyperplane compiler for all named X powers proved; actual329/octic/KS targetadapter absent',CP8='All actual S cylinders have joint integral singular affine lifts; triangulation/native84/T-cone/MHS still pending',P5='Exact rational CM/deck graph marks proved; integral physical GL10/source74target10 markings distinct',P6='All five S section collars jointly filled for EVERY H1(S), including psi nonzero; actual Tcone/native84/MHS comparison missing')
successor['local_tests_integrated_from_theory364']=statuses
base='Consume actual graph CM matrix/tensor compiler and retained H9 rational Chow repair; construct actual standing329/octic/KS or wider CM-type correspondence and integral native field/marking maps.'
successor['current_cp_remaining_operands']={k:base for k in ('CP1','CP2','CP3','CP4','CP5','CP6')};successor['current_cp_remaining_operands'].update(CP7='Actual integral physical source74/target10 matrices and GL10 marking; rational graph basis is an input.',CP8=remaining['t364-joint-snc-all-conic-affine-lifts'],CP9='Actual standing329/octic/KS targetcorrespondence and independently certified membership coefficients.')
successor['current_prym_remaining_operands']={k:base for k in ('P1','P2','P3','P4','P5','P7','P9')};successor['current_prym_remaining_operands'].update(P6=remaining['t364-joint-snc-all-conic-affine-lifts'],P8='Actual nonabelian nodal F5/history and originalpoly/native higher maps; Heis product alone loses actual admitted history.')
successor['current_projector_action_remaining_operands']=[base,base,'Compare exact rational CM graph matrix with integral physical Q/K/deck markings and retained equivariant field splitting fibre.','Compile actual supplied target coefficients through graph cycles; build standing329/octic/KS correspondences and broader non-isotypic CM maps.','Realize retained rational H9 Hermite/kernel/image choices on integral native and MHS-affine receivers; all-S joint chains are inputs, native84/Tcones still missing.']
spec=importlib.util.spec_from_file_location('continuity_common',R/'campaign-code/theory364/discovery-prep/common.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);_,_,_,candidates=m.inventory(opening)
candidate_missing={
 't361-cm-rational-projector-successor':[base,'Actual physical integralGL10/74-to10, native84/MHS and larger CMtype maps.'],
 't361-actual-nodal-conic-cover':['Actual node/intersection source/native realization, coefficient-correct correspondences and full free/nonabelian nodal history remain required.'],
 't361-conic-incidence-compact-three-local':['Actual integral/Z_(3) Chow correspondence with torsion guard and physical native relative basis; rational averaging/graph generation does not provide it.'],
 't361-conic-marked-affine-comparison':remaining['t364-joint-snc-all-conic-affine-lifts']+remaining['t364-fermat-graph-matrix-tensor-cycle-compiler'],
 't361-conic-normalized-quotient-field-guards':['Marked integral Q/K/deck action through retained quotient/isogeny and rational H9 choices; conductor3/coefficient2/9 and parallel fibres retained.'],
 't361-conic-fold-gluing-and-current-search':['Actual nodal F5/five-puncture free history into originalpoly/Fold/native higher cells; retained Heis collision requires finer observer.']}
assert set(candidate_missing)==set(candidates)
successor['pending_candidate_current_remaining_operands']={fid:dict(missing_receiver_maps=candidate_missing[fid],integrated_inputs=deepcopy(statuses))for fid in candidates}
sp='planning/after-theory364/scope-v1.json';write(sp,successor)
md='next-campaign-after-theory364.md';(R/md).write_text('# Complete frontier after Theory364\n\nAll63 original questions/tests/actions, every historical/current facet, six candidates and all CP/P/projector actions persist. Each completed local result is an input; standing target/native/integral/global comparison maps remain mandatory.\n\n[Complete successor]('+sp+').\n\n'+'\n'.join('- '+v for v in successor['priority_order'])+'\n')
write('discovery-frontier/manifest-v12.json',dict(schema='ResearchFrontierManifest-v12',campaign='Theory364',parent_manifest=pin('discovery-frontier/manifest-v11.json'),event_count=count,event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),questions=78,closed=15,pending=63,root_adjudication=pin('theory364-commitment-adjudication-v1.json'),publication=atlas,scope=pin(sp),successor=pin(md),automatic_promotions=0))
x=deepcopy(opening);x.update(execution_status='executed',prospective_descriptor=pin('campaign-code/theory364/execution-scope-v1.json'),closure_evidence=dict(prospective_search=[pin('campaign-code/theory364/discovery-prep/sealed-v1/execution-coverage-v1.json'),pin('campaign-code/theory364/postchange/receipt.json')],source_mechanisms=[pin('theory364-source-context-manifest-v1.json'),pin('theory364-commitment-adjudication-v1.json')],atlas_publication=atlas,successor_scope=[pin(sp)]));ep='campaign-code/theory364/execution-scope-v2.json';write(ep,x)
p=read('research-frontier-current.json');p.update(schema='ResearchFrontierCurrent-v10',frontier_manifest=pin('discovery-frontier/manifest-v12.json'),scope=pin(md),commitment_scope=pin(sp),operational_search=pin('theory364-search-current-v1.json'),closure='python3 apoly/research_commitments.py closure --scope '+ep,validate='python3 apoly/research_commitments.py validate --scope '+sp,status='Allfour campaigns mathematical/search/frontier work complete; final synthesis/closure checks pending.',native_execution_added=False);(R/'research-frontier-current.json').write_text(json.dumps(p,sort_keys=True,indent=2)+'\n')
write('theory364-frontier-coverage-v1.json',dict(status='PASS',actual_after_change_attempts=63,events=count,full_parent_closures=0,successor=pin(sp),executed=pin(ep),root_adjudication=pin('theory364-commitment-adjudication-v1.json'),postchange=pin('campaign-code/theory364/postchange/receipt.json'),new_root_facets=19,retained_author_alias_ids=3,full_first_registered_variants_preserved=19,automatic_promotions=0,campaign_committed=False))
print('PASS complete63 lossless successor; actual allbranch afterchange attempts; eventcount',count)
