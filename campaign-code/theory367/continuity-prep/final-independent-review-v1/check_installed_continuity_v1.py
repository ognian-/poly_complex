"""Independent installed record conservation, no Source/Git/global writes."""
import sys
sys.dont_write_bytecode=True
from pathlib import Path
from hashlib import sha256
from collections import Counter
import gzip,json
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[3]
def read(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p
 b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def identical(a,b):
 if type(a)is not type(b):return False
 if isinstance(a,dict):return a.keys()==b.keys()and all(identical(a[k],b[k])for k in a)
 if isinstance(a,list):return len(a)==len(b)and all(identical(x,y)for x,y in zip(a,b))
 return a==b
def check(r):
 p=Path(r['path']);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes()
 assert sha256(b).hexdigest()==r['sha256'],r['path']
 if'bytes'in r:assert len(b)==r['bytes'],r['path']
def main():
 out=HERE/'independent-installed-continuity-v1.json';assert not out.exists()
 old=read('campaign-code/theory367/execution-scope-v1.json')
 new=read('planning/after-theory367/scope-v1.json')
 final=read('theory367-commitment-adjudication-v2.json')
 discovery=read('theory367-discovery-candidates-v1.json')
 selected=read('campaign-code/theory367/continuity-prep/root-selected-successor-facets-v6.json')
 manual=read('campaign-code/theory367/continuity-prep/root-current-ranking-reading-v1.json')['manual_rows']
 original={q['commitment_id']:q for q in old['questions']};current={q['commitment_id']:q for q in new['questions']}
 rows={q['commitment_id']:q for q in final['rows']}
 assert len(original)==len(current)==len(rows)==63
 assert original.keys()==current.keys()==rows.keys()
 assert set(new['carried_commitment_ids'])==set(new['must_attempt_commitment_ids'])==set(original)
 assert {cid for b in new['execution_batches']for cid in b['commitment_ids']}==set(original)
 field_count=0;lost=[]
 for cid,q in original.items():
  n=current[cid]
  for k,v in q.items():
   field_count+=1
   if isinstance(v,list):good=isinstance(n.get(k),list)and identical(n[k][:len(v)],v)
   elif isinstance(v,dict):good=isinstance(n.get(k),dict)and all(k2 in n[k]and identical(n[k][k2],v2)for k2,v2 in v.items())
   else:good=k in n and identical(n[k],v)
   if not good:lost.append([cid,k])
  f=rows[cid]
  assert identical(f['question'],q['question'])and identical(f['completion_test'],q['completion_test'])
  assert identical(f['original_registered_next_action'],q['original_registered_next_action'])
  assert f['full_parent_closed']is False and f['receiver_local_adjudication']and f['next_action']
 assert not lost,lost
 # Conserved whole top-level history, with explicitly declared scope overrides.
 from_path=new['theory367_lossless_recipe']['root_adjudication']['path']
 override_keys=set(read(from_path)['scope_metadata_overrides'])
 top_lost=[]
 for k,v in old.items():
  if k=='questions'or k in override_keys:continue
  if not identical(new.get(k),v):top_lost.append(k)
 assert not top_lost,top_lost
 check(new['theory367_lossless_recipe']['original_scope'])
 check(new['theory367_lossless_recipe']['root_adjudication'])
 facets=discovery['facets'];assert len(facets)==42
 assert len({f['facet_id']for f in facets})==42
 assert sum(len(f['parents'])for f in facets)==100
 assert identical(new['new_discoveries_from_theory367']['facets'],facets)
 assert {f['facet_id']for f in facets}=={f['facet_id']for f in selected['facets']}
 attachments=0;actions=0;incidences=0
 for cid,n in current.items():
  wanted=[f for f in facets if cid in f['parents']]
  actual=n.get('accepted_actual_math_facets_from_theory367',[])
  assert len(actual)==len(wanted)
  for f in wanted:assert sum(identical(f,a)for a in actual)==1
  attachments+=len(actual)
  expected_actions=[a for a in manual if a['parent']==cid]
  assert identical(n['accepted_current_search_actions_from_theory367'],expected_actions)
  assert identical(rows[cid]['accepted_current_search_actions'],expected_actions)
  actions+=len(expected_actions)
  # Every original operative interpretation retains its full reference in the
  # final row and in the new append-only current interpretation list.
  inherited=rows[cid]['receiver_facet_applications'];incidences+=len(inherited)
  interpretations=n['current_facet_receiver_interpretations']
  for f in inherited:
   matches=[a for a in interpretations if a.get('facet_id')==f['facet_id']and 'original_full_interpretation_preserved'in a]
   assert any(identical(a['original_full_interpretation_preserved'],f['root_reviewed_application'])for a in matches)
  for f in wanted:
   matches=[a for a in interpretations if a.get('facet_id')==f['facet_id']and 'accepted_new_facet_ref'in a]
   assert any(a['current_remaining_operand']==f['remaining_operand']for a in matches)
 assert(attachments,actions,incidences)==(100,6,704)
 assert identical(discovery['manual_current_actions'],manual)
 for f in facets:
  assert f['automatic_promotions']==0 and f['full_parent_closed']is False and f['semantic_executable']is False
  assert f['question']and f['remaining_operand']and f['guards']and f['evidence']
  for r in f['evidence']:check(r)
 qfacet=next(f for f in facets if f['facet_id']=='t367-full95-punctured-torus-three-skeleton-pinch-hypothesis')
 assert qfacet['status']=='pending'
 assert qfacet['chain_shadow_baseline_beta_computed']is True
 assert qfacet['actual_cellular_baseline_computed']is False and qfacet['baseline_computed']is False
 assert qfacet['pinch_maps_computed']is False and qfacet['current_authoritative_math_promotion']is False
 assert qfacet['proposed_Q_cell_counts']==[1,573,1713,1711]
 assert any('vertex-delta27'in g and 'edge108'in g and 'strict'in g for g in qfacet['guards'])
 assert 'actual singular-cochain comparison'in qfacet['remaining_operand']
 check(qfacet['prior_uncomputed_question_record']['manifest'])
 dlog=next(f for f in facets if f['facet_id']=='t367-full95-mod2-rational-dlog-Cartier-receiver')
 assert dlog['status']=='pending'and any('rank is 19'in g for g in dlog['guards'])
 assert any('trace'in g for g in dlog['guards'])
 watch=read('campaign-code/theory367/postchange/continuation-v1/receipt.json')
 assert watch['status']=='PASS'and watch['actual_instance_closed']is True and watch['all_actual_owners_closed']is True
 assert watch['captured_branches']==277 and watch['native_checker_calls']==0
 assert watch['uncaptured_branches']==0 and not watch['pending_request_ids']and not watch['unexpected_error_branches']
 parents=[w for w in watch['requests']if w['kind']=='parent'];assert len(parents)==63
 assert {w['identity']for w in parents}==set(original)
 for w in parents:assert w['query']==original[w['identity']]['question']
 for r in [watch['configuration'],watch['backend']]:check(r)
 assert(ROOT/'search-current.json').read_bytes()==(ROOT/'theory367-search-current-v2.json').read_bytes()
 coverage=read('campaign-code/theory367/continuity-prep/coverage-final-v1.json')
 assert coverage['status']=='PASS'and not coverage['errors']and not coverage['reference_errors']
 assert not coverage['pending_current_records']and not any(coverage['missing'].values())
 assert coverage['new_discovery_conservation']['new_discovered_facets']==42
 assert coverage['new_discovery_conservation']['parent_attachments']==100
 check(coverage['new_discovery_conservation']['successor'])
 official=read('campaign-code/theory367/continuity-prep/official-installed-closure-v1.json')
 validation=read('campaign-code/theory367/continuity-prep/official-successor-validation-v1.json')
 assert official['status']=='PASS'and official['attempted']==63 and set(official['pending'])==set(original)
 assert validation['status']=='PASS'and validation['pending']==63 and validation['all_pending_in_scope']is True
 raw=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes();events=[json.loads(l)for l in raw.splitlines()]
 assert len(events)==835 and new['opening_event_count']==835
 assert new['opening_prefix']==dict(path='discovery-frontier/commitments-v1.jsonl',bytes=len(raw),sha256=sha256(raw).hexdigest())
 old_prefix=raw[:old['opening_prefix']['bytes']]
 assert sha256(old_prefix).hexdigest()==old['opening_prefix']['sha256']and len(old_prefix.splitlines())==771
 tail=events[771:];assert len(tail)==64 and tail[0]['event']=='change'
 assert Counter(e['event']for e in tail)=={'change':1,'attempt':63}
 assert all(e['outcome']=='partial'and e['full_parent_closed']is False for e in tail[1:])
 assert {e['commitment_id']for e in tail[1:]}==set(original)
 search=rows['search-prospective-cross-lineage']['current_remaining_operand_from_theory367']
 assert len(search)==5 and 'Actual current ranking completed.'in search[-1]
 prior_search=next(r for r in read('theory367-commitment-adjudication-v1.json')['rows']if r['commitment_id']=='search-prospective-cross-lineage')
 old_debts=[]
 for r in prior_search['receiver_facet_applications']:
  ref=r['root_reviewed_application'];value=read(ref['manifest']['path'])
  for step in ref['json_pointer'].split('/')[1:]:value=value[int(step)]if isinstance(value,list)else value[step]
  old_debts.append(value['guard_rejection_or_residual'])
 assert search[:4]==old_debts[:4] # preserve all four non-ranking mathematical residuals.
 assert len(set(search))==5
 pins=[pin(p)for p in ['campaign-code/theory367/execution-scope-v1.json','planning/after-theory367/scope-v1.json',
  'theory367-commitment-adjudication-v2.json','theory367-discovery-candidates-v1.json',
  'campaign-code/theory367/continuity-prep/coverage-final-v1.json',
  'campaign-code/theory367/postchange/continuation-v1/receipt.json',
  'campaign-code/theory367/continuity-prep/official-installed-closure-v1.json',
  'campaign-code/theory367/continuity-prep/official-successor-validation-v1.json','discovery-frontier/commitments-v1.jsonl']]
 result=dict(schema='Theory367IndependentInstalledContinuity-v1',status='PASS',
  authority='Installed record conservation and exact evidence/ledger checks; mathematical claims retain root authority',
  original_parent_records=63,original_parent_fields_checked=field_count,original_parent_fields_lost=lost,
  original_top_level_history_fields_lost=top_lost,inherited_operative_interpretation_refs_retained=704,
  full_new_facets_retained=42,full_new_parent_attachments=100,six_exact_manual_source_actions_retained=6,
  original_questions_tests_actions_dependencies_guards_proofs_history_preserved=True,
  Q_chain_shadow_completed_input_retained=True,actual_cellular_or_singular_cochain_Q_producer_pending=True,
  strict_cellular_cup_hostile_retained=True,all_other_orthogonal_and_ring_guards_retained=True,
  actual_current_branches=277,all8_new_OS_Source_owners_closed=True,Source_query_checker_calls=0,
  root_coverage_status='PASS',official_installed_closure_status='PASS',official_successor_validation_status='PASS',
  ledger_events=835,appended_events=64,partial_attempts=63,broader_parent_closures=0,
  actual_current_configuration_bytes_unchanged=True,Source_initialized=False,Git_used=False,
  global_files_mutated=False,automatic_promotions=0,final_commit_and_clean_tree_verified=False,
  pins=pins,new_independent_script=pin(Path(__file__)))
 out.write_text(json.dumps(result,indent=2)+'\n')
 print('PASS installed:63originalrecords/704interpretations/42fullfacets/100attachments/6actions; ledger835 +officialPASS; Qchain input guarded')
if __name__=='__main__':main()
