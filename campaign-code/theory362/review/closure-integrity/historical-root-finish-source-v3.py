"""Root-only lossless successor and actual after-change attempt integration."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def union(*xs):
 out=[];seen=set()
 for seq in xs:
  for v in seq:
   s=json.dumps(v,sort_keys=True)
   if s not in seen:seen.add(s);out.append(deepcopy(v))
 return out
opening=read('campaign-code/theory362/execution-scope-v1.json')
adj=read('theory362-commitment-adjudication-v1.json');rows={r['commitment_id']:r for r in adj['rows']}
post=read('campaign-code/theory362/postchange/receipt.json');assert post['status']=='PASS' and post['request_count']==144
by={q['id'][7:]:q for q in post['requests'] if q['kind']=='parent'};assert set(by)==set(rows)
book=read('theory362-discovery-candidates-v2.json');facets=book['facets'];assert len(facets)==8
raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();ev=[json.loads(s)for s in raw.splitlines()]
assert len(ev)==426 and ev[-1]['event']=='change' and len(ev[-1]['changes']['commitment_ids'])==len(rows) and set(ev[-1]['changes']['commitment_ids'])==set(rows)
assert sha256(raw[:opening['opening_prefix']['bytes']]).hexdigest()==opening['opening_prefix']['sha256']
atlas=[pin('theory362-publication.json')];act=pin('theory362-search-activation-v1.json');attempts=[];future=[]
remaining={
 't362-conic-integral-two-primary-generation':facets[0]['tests'][2:],
 't362-actual-genus4-cm-order-and-parallel-splitting':['Compare the source-defined middle CK idempotent with our actual hyperplane pi3 by Chow maps, preserving every retained deck/splitting choice.',facets[1]['tests'][3]],
 't362-smooth-chiral-original-clock-entropy':[facets[2]['tests'][3],'Supply continuous component complete entropy estimates on the actual fullmetric carrier.'],
 't362-prospective-query-operand-intent-feedback':['Improve source-to-proposal operand ranking and current exact receiver mapping while preserving every original guard and complete full-question context.'],
 't362-commuting-expectation-relative-factorization':[facets[4]['tests'][3],'Extend the boundedfaithful finiteancilla result to specified unbounded/diffuse/infinite domains with actual approximation guards.'],
 't362-nested-poisson-higher-density-tensor':[facets[5]['tests'][3],'Determine a corrected higher differential-tensor grammar; the local counterexample does not classify all tensors.'],
 't362-faithful-filtered-heisenberg-forgets-pbw':[facets[6]['tests'][2],'Construct a faithful bounded-degree integral group-ring module and compare genuinely to Work2/native higher chains, retaining primitivity.'],
 't362-incomplete-beta-gamma-source-corrections':[facets[7]['tests'][3],'Build actual selected Gamma/Beta law and Mellin maps while retaining originalclock normalization and infinite-moment guards.']}
for old in opening['questions']:
 cid=old['commitment_id'];r=rows[cid];q=by[cid]
 assert r['question']==old['question'] and r['completion_test']==old['completion_test'] and r['original_registered_next_action']==old['original_registered_next_action']
 assert q['query']==old['question'] and q['matched_exact_context']==1
 attached=[f for f in facets if cid in f['parents']]
 item=deepcopy(old)
 item['historical_theory361_rolling_metadata']=deepcopy({k:old[k] for k in ('last_attempt_evidence','last_root_result','current_source_context_manifest','final_root_adjudication','historical_opening_scope') if k in old})
 for k in ('retained_guards','source_ids','watch_inputs','watch_lines'):item[k]=union(item.get(k,[]),r.get(k,[]))
 item['accepted_cross_facets']=union(item.get('accepted_cross_facets',[]),attached)
 item['new_facets_from_theory362']=union(item.get('new_facets_from_theory362',[]),attached)
 item['watch_inputs']=union(item['watch_inputs'],['theory362-publication.json','theory362-source-context-manifest-v1.json','theory362-question-context-v1.json'],*[f['watch_inputs']for f in attached])
 item['local_evidence']=union(item.get('local_evidence',[]),r['proofs'])
 item['integrated_local_advances']=union(item.get('integrated_local_advances',[]),r['actual_new_advances'])
 result=r['source_finding']+' '+r['receiver_local_adjudication']+' '+' '.join(r['actual_new_advances'])+' Actual watched current362 original-question query ran after activation event426. All inherited facets and candidate tests remain preserved; source ranking supplies no missing receiver map.'
 evidence=[pin('theory362-commitment-adjudication-v1.json'),r['prospective_search'],q['raw'],pin('campaign-code/theory362/postchange/receipt.json'),act,*atlas,*r['proofs']]
 if r['valid_operand_followup']:evidence.append(r['valid_operand_followup'])
 item.update(status='partial',next_action=r['next_action'],root_theory362_next_action=r['next_action'],historical_theory361_next_action=old['next_action'],last_root_result=result,last_attempt_evidence=evidence,final_root_adjudication=pin('theory362-commitment-adjudication-v1.json'),current_source_context_manifest=pin('theory362-source-context-manifest-v1.json'),historical_opening_scope=pin('campaign-code/theory362/execution-scope-v1.json'))
 item['current_local_inputs_from_theory362']=attached
 item['current_facet_receiver_interpretations']=union(item.get('current_facet_receiver_interpretations',[]),[dict(facet_id=f['facet_id'],current_remaining_operand=remaining[f['facet_id']],current_interpretation_notes=f['current_local_result'],full_raw_facet_preserved=True,request_origin=pin('theory362-discovery-candidates-v2.json'),actual_current_receipt=pin('campaign-code/theory362/postchange/receipt.json')) for f in attached])
 item['local_debt_transition_note']='Use odd-prime compact free-Betti generation, actual rational curve Chow maps, scoped X/E Hodge algebraicity, smooth chiral entropy/Fisher and branch hostile, AT1/averagechannel, nested Poisson and filtered PBW counterexamples, and corrected incomplete-beta mechanism as proved inputs. Physical integral/affine/CK/native/continuous/infinite/higher adapters remain obligations. Full historical facets and literal tests remain lossless, not recycled fixtures.'
 future.append(item)
 e=dict(schema='ResearchCommitmentEvent-v1',sequence=len(ev)+1,event='attempt',scope_id=opening['scope_id'],commitment_id=cid,question_addressed=old['question'],completion_test_addressed=old['completion_test'],result=result,outcome='partial',adjudicated_by='root',evidence=evidence,next_action=item['next_action'],original_registered_next_action=old['original_registered_next_action'],atlas_disposition=dict(status='published',evidence=atlas,scope='Receiver-local bounded inputs and complete guarded question contexts; no full-parent closure'),revisit_triggers=union(item['watch_inputs'],item['watch_lines']),changes=dict(lines=[],inputs=[],commitment_ids=[]),automatic_promotions=0)
 for k in ('retained_facets','retained_guards','dependencies','watch_inputs','watch_lines','source_ids','accepted_source_facets','accepted_actual_math_facets','accepted_cross_facets','pending_candidate_extensions','new_facets_from_theory362'):
  if k in item:e[k]=item[k]
 ev.append(e);attempts.append(e)
assert len(ev)==489
(R/'discovery-frontier/commitments-v1.jsonl').write_bytes(raw+''.join(json.dumps(e,sort_keys=True)+'\n'for e in attempts).encode())
s=deepcopy(opening)
for k in ('baseline','closure_evidence'):s.pop(k,None)
s.update(scope_id='theory363-complete-successor-v1',execution_status='prospective',opening_event_count=489,opening_prefix=pin('discovery-frontier/commitments-v1.jsonl'),parent_scope=pin('campaign-code/theory362/execution-scope-v1.json'),questions=future,current_search_configuration=pin('theory362-search-current-v1.json'),current_manual=pin('theory362-search-manual-v1.md'),primary_frontier='Consume actual odd-prime conic generation and rational Chow/Hodge maps through integral physical markings, exact hyperplane CK and affine seams; use fullmetric smooth entropy/expectation maps through mixed-mode and continuous clocks; extend Work2 and higher filtered action without forgetting PBW; compile nested density operations and corrected Beta/clock laws with full EML/Fold history. All63 questions, all historical/current facets, every six inherited candidate extension/CP/P/action and eight new parent facets remain compulsory.',priority_order=['Actual compact integral producer comparisons and affine five-boundary-torus combinations; distinguish free-Betti odd-prime generation from Chow/marked coefficient and old243 lattice obligations.','Exact compatible curve-Chow versus hyperplane projector comparison; actual CM order/isogeny and scoped X/E algebraicity into guarded standing Hodge/KS receiver, preserving all CP1-CP9/P1-P9/actions.','Mixed-mode actual fullmetric entropy and continuous component CMLSI/Fox-H/Gamma guards after sharp AT1, averagechannel and global branch hostile.','Mixed-sink Work2 unrestricted higher/nonabelian maps, finite-degree faithful group-ring receivers and exact filtered/Koszul/exterior changes.','Nested Poisson/Nambu/density/Jacobian compiler operations and original object-per-dimension/poly maps; maintain original geometry and field guards.','Corrected incomplete-beta mechanisms versus originalclock Mellin/Stein laws; EML operation-stable graphs and full Fold/recorder/history/tails/physicalclock adapters.','Every inherited Rees/building/prismatic/categorical/definable/field/general-filler facet receives fresh prospective source/mechanism or construction, postchange watches and explicit missing operands.'],campaign_baseline_requirement='Theory363 opens only from clean committed362 closure.',authority_boundary='All original questions/tests/actions and full historical facet variants preserved; no automatic promotions or broad closures.')
s['current_remaining_operands_from_theory362']=remaining
s['local_tests_integrated_from_theory362']={
 'CP1':'Actualresolved graph AB=9Delta integralChow proved', 'CP2':'Actualhyperplane pi3 and q rationalChow idempotent proved', 'CP3':'UnmarkedQdescent proved; markedKchoicesretained', 'CP4':'Artin ellipticcentres/crossing geometry proved', 'CP5':'Hodge middle decomposition proved; exact existingq versus conicCKcomparisonpending', 'CP6':'Scoped rational X^r E^s Hodgealgebraicity proved overC; no standingadapter', 'CP7':'Marked source74/target10 integral matricespending', 'CP8':'Affine84/MHS/split/deckmaps pending', 'CP9':'Standingtargetcorrespondencepending',
 'P1':'Actualgloballyglued blowupconic bundlechecked', 'P2':'FullrankoneFano/normalizedcovers and nonflatnodefiberchecked', 'P3':'Actualincidence/sign/twist propermaps admitted underpinnedsource', 'P4':'FreeactualBetti oddprimegenerationproved; integralChowdistinct', 'P5':'Unmarkedanti/full imageindices64/16proved; physicalmarkpending', 'P6':'Fiveactualaffineboundarytori explicit; fillingspending', 'P7':'ActualQquotients/labelledkernels/CMconductorsanddegree9mapsproved', 'P8':'DualgraphF5retained; fullnonabelianhistorymap pending', 'P9':'ActualreviewedNagel source/cards currentvisibility tested afterpublication'}
s['new_discoveries_from_theory362']=dict(queue=pin('theory362-discovery-candidates-v2.json'),facets=facets,mathematical_evidence=book['mathematical_evidence'],new_local_facets=8,new_parent_incidences=book['new_parent_incidences'],new_full_questions=0)
sp='planning/after-theory362/scope-v1.json';write(sp,s)
md='next-campaign-after-theory362.md';(R/md).write_text('# Complete frontier after Theory362\n\nAll63 original research questions remain partial. Local results become inputs while all historical facets, actions, tests and receiver guards persist.\n\n[Full successor]('+sp+').\n\n'+'\n'.join('- '+x for x in s['priority_order'])+'\n')
write('discovery-frontier/manifest-v10.json',dict(schema='ResearchFrontierManifest-v10',campaign='Theory362',parent_manifest=pin('discovery-frontier/manifest-v9.json'),event_count=489,event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),questions=78,closed=15,pending=63,root_adjudication=pin('theory362-commitment-adjudication-v1.json'),publication=atlas,scope=pin(sp),successor=pin(md),automatic_promotions=0))
x=deepcopy(opening);x.update(execution_status='executed',prospective_descriptor=pin('campaign-code/theory362/execution-scope-v1.json'),closure_evidence=dict(prospective_search=[pin('campaign-code/theory362/discovery-prep/execution-coverage-v1.json'),pin('campaign-code/theory362/postchange/receipt.json')],source_mechanisms=[pin('campaign-code/theory362/corpus-reader/manifest-v1.json'),pin('theory362-source-context-manifest-v1.json'),pin('theory362-commitment-adjudication-v1.json')],atlas_publication=atlas,successor_scope=[pin(sp)]))
ep='campaign-code/theory362/execution-scope-v2.json';write(ep,x)
p=read('research-frontier-current.json');p.update(schema='ResearchFrontierCurrent-v8',frontier_manifest=pin('discovery-frontier/manifest-v10.json'),scope=pin(md),commitment_scope=pin(sp),operational_search=pin('theory362-search-current-v1.json'),closure='python3 apoly/research_commitments.py closure --scope '+ep,validate='python3 apoly/research_commitments.py validate --scope '+sp,status='Theory362 full mathematical/source/search coverage complete; phase/synthesis commits pending; 63 partial research parents carried into363',native_execution_added=False);(R/'research-frontier-current.json').write_text(json.dumps(p,sort_keys=True,indent=2)+'\n')
write('theory362-frontier-coverage-v1.json',dict(status='PASS',actual_after_change_attempts=63,events=489,full_parent_closures=0,successor=pin(sp),executed=pin(ep),root_adjudication=pin('theory362-commitment-adjudication-v1.json'),postchange=pin('campaign-code/theory362/postchange/receipt.json'),new_facets=8,automatic_promotions=0,campaign_committed=False))
print('PASS full63 original questions and all facets;489 events;complete363 successor;commits pending')
