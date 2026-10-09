"""Complete successor and actual all-parent attempts after current5 watches."""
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
opening=read('campaign-code/theory365/execution-scope-v1.json');adj=read('theory365-commitment-adjudication-v1.json');rows={r['commitment_id']:r for r in adj['rows']};book=read('theory365-discovery-candidates-v2.json');facets=book['facets'];registered=book['full_first_registered_variants'];assert len(facets)==len(registered)==30
routepath='campaign-code/theory365/root/final/pending-cross-line-routes-v1.json';routes=read(routepath)['routes']
post=read('campaign-code/theory365/postchange/receipt.json');expected=168+30+len({c['paper_id']for c in read('theory365-external-sourcecards-v1.json')['cards']});assert post['status']=='PASS'and post['request_count']==post['fresh_root_query_calls']==expected and post['uncaptured_branches']==0
by={r['id'][7:]:r for r in post['requests']if r['kind']=='parent'};assert set(by)==set(rows)
ledger=R/'discovery-frontier/commitments-v1.jsonl';raw=ledger.read_bytes();events=[json.loads(s)for s in raw.splitlines()];assert events[-1]['sequence']==644 and set(events[-1]['changes']['commitment_ids'])==set(rows)
assert hashlib.sha256(raw[:opening['opening_prefix']['bytes']]).hexdigest()==opening['opening_prefix']['sha256']
remaining={f['facet_id']:f['remaining_operands']for f in facets}
updates={
't364-fermat-graph-matrix-tensor-cycle-compiler':remaining['t365-fermat-integral-deck-gluing-question']+remaining['t365-full-deck-common-resolution-question'],
't364-fermat-graph-hodge-tensor-compiler':remaining['t365-primitive-cyclotomic-genus3-question']+remaining['t365-standing-target-literal-operand-question'],
't364-equivariant-averaged-chow-projector-lift':remaining['t365-full-deck-common-resolution-question'],
't364-joint-snc-all-conic-affine-lifts':remaining['t365-full-deck-same-affine-SNC-question'],
't364-original-clock-dirichlet-gamma-realization':remaining['t365-TV-certified-random-completion-question'],
't364-original-selected-measure-Stein-characterization':remaining['t365-compact-score-native-evaluation-question'],
't364-positive-cut-FoxH-clock-mixture':remaining['t365-log-analytic-Mellin-effective-evaluator-question'],
't364-quantitative-fullmetric-original-clock-entropy':remaining['t365-global-variational-quadrature-question'],
't364-araki-normal-ancillary-clock-decay':remaining['t365-clock-channel-cb-approximation-question'],
't364-unequal-star-nonuniform-work2-radius':remaining['t365-three-star-original-work2-question'],
't364-native-graph-Heisenberg-higher-receiver':remaining['t365-Heisenberg-central-killing-comparison-question']+remaining['t365-original-cubical-exterior-question'],
't364-heisenberg-mapping-torus-three-cell':remaining['t365-Heisenberg-central-killing-comparison-question'],
't364-recorder-heisenberg-history-collision':remaining['t365-free-Magnus-history-question'],
't364-selected-branch-singular-prism-compiler':remaining['t365-simultaneous-history-prism-question']+remaining['t365-original-cubical-global-prism-projection-question'],
't364-analytic-germ-operation-congruence':remaining['t365-smooth-flat-germ-observer-obstruction-question']+remaining['t365-real-polynomial-differential-inverse-boundary-question'],
't364-real-EML-threejet-family':remaining['t365-real-polynomial-differential-inverse-boundary-question']}
future=[];attempts=[];atlas=[pin('theory365-publication.json')];activation=pin('theory365-search-activation-v2.json')
for old in opening['questions']:
 cid=old['commitment_id'];r=rows[cid];q=by[cid];assert q['query']==old['question']and q['exact_context_verified']==1 and q['source_query_branch_captured']is True
 item=deepcopy(old);item['historical_theory364_complete_record']=deepcopy(old)
 attached=[f for f in facets if cid in f['parents']];first=[f for f in registered if cid in f['parents']]
 item['accepted_cross_facets']=union(item.get('accepted_cross_facets',[]),first,attached);item['new_facets_from_theory365']=attached
 for k in ('retained_guards','source_ids','watch_inputs','watch_lines'):item[k]=union(item.get(k,[]),r.get(k,[]))
 item['watch_inputs']=union(item['watch_inputs'],['theory365-publication.json','theory365-source-context-manifest-v1.json','theory365-question-context-v1.json'],*[f['watch_inputs']for f in attached]);item['local_evidence']=union(item.get('local_evidence',[]),r['proofs']);item['integrated_local_advances']=union(item.get('integrated_local_advances',[]),r['actual_new_advances'])
 newnext=r['next_action']
 if not attached:
  newnext='Use every inherited full question/facet and integrated local result. '+old.get('current_parent_remaining_operand',old['exact_missing_operand'])
 if cid=='t356-source-cube-prior':newnext+=' Construct the actual original affine Fermat metric/volume/source-cube response map with uniformly bounded full test family and declared measure/trace/domain; local graph arithmetic and a general measure-contraction theorem do not supply it.'
 if cid=='categorical-moment-floer-adapter':
  newnext+=' On the actual closed periodic moment carrier, compute relative pi2 and area/Maslov maps from the explicit sphere factors and diagonal boundary; test minimal disc indices and the common-potential guard before importing any monotone/Floer criterion. Retain the two fixed components, spin, Novikov and continuation choices. This is a pending construction route, not an m0/HF theorem.'
 pendingroutes=[route for route in routes if cid in route['parents']]
 for route in pendingroutes:newnext+=' '+route['first_test']
 item['retained_pending_cross_line_routes']=union(item.get('retained_pending_cross_line_routes',[]),pendingroutes)
 if pendingroutes:item['watch_inputs']=union(item['watch_inputs'],[routepath],*[route['producer_inputs']for route in pendingroutes])
 result=r['receiver_local_adjudication']+' '+' '.join(r['actual_new_advances'])+' Fresh actual current5 full-question branch: '+q['status']+'; full original context preserved, broader parent partial.'
 evidence=[pin('theory365-commitment-adjudication-v1.json'),r['prospective_search'],q['raw'],pin('campaign-code/theory365/postchange/receipt.json'),activation,*atlas,*r['proofs']]+([pin(routepath)]if pendingroutes else[])
 item.update(status='partial',next_action=newnext,root_theory365_next_action=newnext,last_root_result=result,last_attempt_evidence=evidence,final_root_adjudication=pin('theory365-commitment-adjudication-v1.json'),current_source_context_manifest=pin('theory365-source-context-manifest-v1.json'),historical_opening_scope=pin('campaign-code/theory365/execution-scope-v1.json'),current_local_inputs_from_theory365=attached,current_parent_remaining_operand=newnext)
 latest=[];activeids={f['facet_id']for f in old.get('current_facet_receiver_interpretations',[])}
 for fid in activeids&set(updates):latest.append(dict(facet_id=fid,current_remaining_operand=updates[fid],current_interpretation_notes='Actual new Theory365 producers integrate local debt; all old full variants/guards remain unchanged.',full_raw_facet_preserved=True,request_origin=pin('theory365-discovery-candidates-v2.json'),actual_current_receipt=pin('campaign-code/theory365/postchange/receipt.json')))
 for f in attached:latest.append(dict(facet_id=f['facet_id'],current_remaining_operand=f['remaining_operands'],current_interpretation_notes=f['current_local_result'],full_raw_facet_preserved=True,request_origin=pin('theory365-discovery-candidates-v2.json'),actual_current_receipt=pin('campaign-code/theory365/postchange/receipt.json')))
 item['current_facet_receiver_interpretations']=union(item.get('current_facet_receiver_interpretations',[]),latest);item['local_debt_transition_note']='CM7 graph/divisor and singular Rees, canonical full-deck same-open SNC, embedded lattice gluing, actual law TV/cb/compact score/pole obstruction, fullmetric ceilings/3finiteports, three-star integral corrections, full original cup/twist, faithful ordered history/global prism/constraint/energy, real differential-inverse, closed moment and graded Milnor inputs are integrated; remaining target/native/global maps stay mandatory.';future.append(item)
 e=dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+len(attempts)+1,event='attempt',scope_id=opening['scope_id'],commitment_id=cid,question_addressed=old['question'],completion_test_addressed=old['completion_test'],result=result,outcome='partial',adjudicated_by='root',evidence=evidence,next_action=newnext,original_registered_next_action=old['original_registered_next_action'],atlas_disposition=dict(status='published',evidence=atlas,scope='Bounded new receiver mathematics and complete guarded source questions'),revisit_triggers=union(item['watch_inputs'],item['watch_lines']),changes=dict(lines=[],inputs=[],commitment_ids=[]),automatic_promotions=0)
 for k in ('retained_facets','retained_guards','dependencies','watch_inputs','watch_lines','source_ids','accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets','pending_candidate_extensions','new_facets_from_theory365','retained_pending_cross_line_routes'):
  if k in item:e[k]=item[k]
 attempts.append(e)
# Build and validate conservation before appending any attempt.
successor=deepcopy(opening)
for k in ('baseline','closure_evidence'):successor.pop(k,None)
successor.update(scope_id='theory366-complete-successor-v1',execution_status='prospective',opening_event_count=707,parent_scope=pin('campaign-code/theory365/execution-scope-v1.json'),questions=future,current_search_configuration=pin('theory365-search-current-v2.json'),current_manual=pin('theory365-search-manual-v2.md'),primary_frontier='Transport new actual CM7/full-deck/SNC/integral producers into standing geometric targets and physical native/MHS marks; law/metric finite ports into effective stochastic/score/Mellin/entropy receivers; original cup/twist/fullhistory/prism into faithful higher/poly/object/group/operation receivers. Every inherited/new facet remains compulsory.',campaign_baseline_requirement='Successor requires new authorization and clean committed Theory365 closure.',authority_boundary='Freeze evidence, not ontology; automatic_promotions=0; all broad parents remain partial')
successor['priority_order']=[remaining[f['facet_id']][0]for f in facets]+['Give every inherited untouched categorical/building/prismatic/field/general-filler facet a fresh source/receiver pass and actual current watch.']
successor['current_remaining_operands_from_theory365']={**updates,**remaining};successor['new_discoveries_from_theory365']=dict(queue=pin('theory365-discovery-candidates-v2.json'),facets=facets,full_first_registered_variants=registered,author_facet_aliases={},mathematical_evidence=book['mathematical_evidence'],new_root_local_facets=30,new_parent_incidences=book['new_parent_incidences'],new_full_questions=0)
successor['retained_pending_cross_line_routes_from_theory365']=dict(record=pin(routepath),routes=deepcopy(routes),authority='Pending tests inside existing full commitments; no new theorem or native promotion')
statuses=deepcopy(opening.get('local_tests_integrated_from_theory364',{}));statuses.update(CP5='Canonical full81-deck rational pi3 projector exists on same-open SNC resolution; Q Artin factors and integral/conic choice guards retained',CP6='Primitive CM7 graph/divisor surface compiler supplies a separate carrier; standing329/octic/KS maps still absent',CP8='Same affine open SNC comparison now established; actual native84/filtered/MHS chain realization remains',P5='Embedded eigen/root lattice index243 each but unequal; sumindex3, physicalmarking maps pending',P8='Faithful full positive-word/coherent-window observer exists; actual checkpoint decoder/nodal/native map still missing')
successor['local_tests_integrated_from_theory365']=statuses
geo='Use actual primitive CM7 graph/divisor compiler, canonical full81-deck same-open SNC and distinct embedded integral lattice inputs; construct literal329/octic/KS or broader CM target maps with field/integral/native guards.'
successor['current_cp_remaining_operands']={k:geo for k in ('CP1','CP2','CP3','CP4','CP5','CP6','CP9')};successor['current_cp_remaining_operands'].update(CP7=remaining['t365-fermat-integral-deck-gluing-question'],CP8=remaining['t365-full-deck-same-affine-SNC-question'])
successor['current_prym_remaining_operands']={k:geo for k in ('P1','P2','P3','P4','P5','P7','P9')};successor['current_prym_remaining_operands'].update(P6=remaining['t365-full-deck-same-affine-SNC-question'],P8=remaining['t365-free-Magnus-history-question']+remaining['t365-original-cubical-global-prism-projection-question'])
successor['current_projector_action_remaining_operands']=[geo,geo,'Compare actual integral embedded lattices and physical marks with canonical full81-deck rational projector and retained conic fibre.','Build actual supplied standing target correspondence; CM7 divisor-produced switch and singular degeneration retain their separate type/field/nearby-cycle guards.','Supply integral/native/MHS chain comparison on the exact same affine open; canonical rational projector does not identify all retained choices.']
for fid,rec in successor.get('pending_candidate_current_remaining_operands',{}).items():rec['theory365_integrated_inputs']=deepcopy(statuses);rec['theory365_receiver_guards']=geo
spec=importlib.util.spec_from_file_location('common365',R/'campaign-code/theory365/discovery-prep/common.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
_,oldfac,oldcur,oldcand=m.inventory(opening);_,newfac,newcur,newcand=m.inventory(successor)
assert set(newfac)==set(oldfac)|set(remaining);assert set(newcur)==set(oldcur)|set(remaining)
for fid,rec in oldfac.items():assert {v['canonical_sha256']for v in rec['record_variants']}<={v['canonical_sha256']for v in newfac[fid]['record_variants']},fid
for f in registered:assert m.digest(f)in{v['canonical_sha256']for v in newfac[f['facet_id']]['record_variants']}
for fid,c in oldcand.items():assert {v['canonical_sha256']for v in c['full_packet_variants']}<={v['canonical_sha256']for v in newcand[fid]['full_packet_variants']}
with ledger.open('ab')as f:f.write(''.join(json.dumps(e,sort_keys=True)+'\n'for e in attempts).encode())
assert len(ledger.read_bytes().splitlines())==707;successor['opening_prefix']=pin('discovery-frontier/commitments-v1.jsonl')
sp='planning/after-theory365/scope-v1.json';write(sp,successor)
md='next-campaign-after-theory365.md';assert not(R/md).exists()
outline='# Complete frontier after Theory365\n\nAll 63 original questions, tests and actions persist, together with every historical and current facet, six candidates, CP1–9, P1–9 and five projector actions. Completed local debt becomes input; missing maps remain mandatory. Priorities sequence this complete frontier without deleting questions.\n\n[Lossless complete successor]('+sp+'). The exact completion tests, historical variants, source provenance, guards and reopening watches are retained there.\n\n## Producer transport priorities\n\n'+'\n'.join('- '+x for x in successor['priority_order'])+'\n\n## Every pending parent question and its next action\n\n'
for item in future:outline+='### '+item['commitment_id']+'\n\n'+item['question']+'\n\n'+item['next_action']+'\n\n'
outline+='## Further guarded routes\n\n'
for route in routes:outline+='- '+route['id']+': '+route['first_test']+'\n'
(R/md).write_text(outline)

write('discovery-frontier/manifest-v13.json',dict(schema='ResearchFrontierManifest-v13',campaign='Theory365',parent_manifest=pin('discovery-frontier/manifest-v12.json'),event_count=707,event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),questions=78,closed=15,pending=63,root_adjudication=pin('theory365-commitment-adjudication-v1.json'),publication=atlas,scope=pin(sp),successor=pin(md),automatic_promotions=0))
x=deepcopy(opening);x.update(execution_status='executed',prospective_descriptor=pin('campaign-code/theory365/execution-scope-v1.json'),closure_evidence=dict(prospective_search=[pin('campaign-code/theory365/discovery-prep/sealed-v1/execution-coverage-v1.json'),pin('campaign-code/theory365/postchange/receipt.json')],source_mechanisms=[pin('theory365-source-context-manifest-v1.json'),pin('theory365-commitment-adjudication-v1.json')],atlas_publication=atlas,successor_scope=[pin(sp)]));ep='campaign-code/theory365/execution-scope-v2.json';write(ep,x)
p=read('research-frontier-current.json');p.update(schema='ResearchFrontierCurrent-v11',frontier_manifest=pin('discovery-frontier/manifest-v13.json'),scope=pin(md),commitment_scope=pin(sp),operational_search=pin('theory365-search-current-v2.json'),closure='python3 apoly/research_commitments.py closure --scope '+ep,validate='python3 apoly/research_commitments.py validate --scope '+sp,status='Theory365 complete mathematics/currentbranch/frontier; final synthesis/closure checks pending.',native_execution_added=True);(R/'research-frontier-current.json').write_text(json.dumps(p,sort_keys=True,indent=2)+'\n')
write('theory365-frontier-coverage-v1.json',dict(status='PASS',actual_after_change_attempts=63,events=707,full_parent_closures=0,successor=pin(sp),executed=pin(ep),root_adjudication=pin('theory365-commitment-adjudication-v1.json'),postchange=pin('campaign-code/theory365/postchange/receipt.json'),new_root_facets=30,full_first_registered_variants_preserved=30,old_facet_ids=len(oldfac),old_full_variants=sum(len(v['record_variants'])for v in oldfac.values()),new_facet_ids=len(newfac),new_full_variants=sum(len(v['record_variants'])for v in newfac.values()),operative_facets=len(newcur),candidate_packets=len(newcand),automatic_promotions=0,campaign_committed=False))
print('PASS complete63 successor; facets',len(newfac),'variants',sum(len(v['record_variants'])for v in newfac.values()),'current',len(newcur),'events707')
