#!/usr/bin/env python3
"""Independently inspect every literal pair and global context, without mutation."""
from pathlib import Path
from hashlib import sha256
import argparse,collections,gzip,json,sys
ROOT=Path(__file__).resolve().parents[3];D='campaign-code/theory404/'
sys.path[:0]=[str(ROOT/D/'publication-prep'),str(ROOT/D/'publication-engineering')]
from review_count_view_v1 import review_count_view
from derive_context_counts_v1 import derive_counts
cache={};pincache={}
def pin(path):
 target=ROOT/path;st=target.stat();identity=(st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns)
 if path in pincache and pincache[path][0]==identity:return pincache[path][1]
 raw=target.read_bytes();after=target.stat();assert identity==(after.st_dev,after.st_ino,after.st_size,after.st_mtime_ns,after.st_ctime_ns)
 ref=dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest());pincache[path]=identity,ref
 return ref
def read(path):
 if isinstance(path,dict):
  assert pin(path['path'])=={k:path[k]for k in ('path','bytes','sha256')};path=path['path']
 if path not in cache:
  b=(ROOT/path).read_bytes();cache[path]=json.loads(gzip.decompress(b)if path.endswith('.gz')else b)
 return cache[path]
def resolve(ref):
 value=read(ref['manifest'])
 for k in ref['json_pointer'].strip('/').split('/')if ref['json_pointer']else[]:value=value[int(k)]if isinstance(value,list)else value[k.replace('~1','/').replace('~0','~')]
 return value
def pairs(rows):return {(r['commitment_id'],r['facet_id'])for r in rows}
def write(path,obj):
 b=(json.dumps(obj,sort_keys=True,indent=2,ensure_ascii=False,allow_nan=False)+'\n').encode();p=ROOT/path
 if p.exists():assert p.read_bytes()==b,'Refuse changed immutable review'
 else:p.write_bytes(b)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--continuity',default=D+'review-continuity/advisory-packet-v2.json');ap.add_argument('--output',default=D+'review-publication/local-binding-review-v1.json');a=ap.parse_args()
 packet=read(a.continuity);scope=read(D+'root/execution-scope-v1.json');opening=read(scope['operative_binding_view'])
 selected_ref=packet['root_selected'];selection=read(selected_ref);selected=selection['records'];by={r['ordinal']:r for r in selected}
 correction=read(selection['root_current_receiver_corrections']);previous=read(selection['previous_revision'])
 amendments={r['ordinal']:r for r in correction['records']}
 for old,new in zip(previous['records'],selected):
  assert old['ordinal']==new['ordinal'];amend=amendments.get(new['ordinal'],{})
  for key,value in amend.get('current_fields',{}).items():assert new[key]==value and old[key]==amend['previous_fields'][key]
  changed={k for k in set(old)|set(new)if old.get(k)!=new.get(k)}
  assert changed<=set(amend.get('current_fields',{}))|{'previous_root_selected_record','evidence'}
  assert old['original_candidate']==new['original_candidate']and old['inherited_receiver_description']==new['inherited_receiver_description']
 assert set(by)==set(range(1,90))and len(selected)==89
 for r in selected:
  assert r['root_adjudicated']is True and r['automatic_promotions']==0 and type(r['automatic_promotions'])is int
  assert not r['full_parent_closed']and r['original_completion_tests_pending']
  assert not r['native_composable']and not r['semantic_executable']and r['native_ports']==0
  for ref in r['evidence']:assert pin(ref['path'])==ref
  assert resolve(r['original_candidate'])['ordinal']==r['ordinal']
 assert packet['new_whole_binding_closures']==0 and packet['broad_parent_closures']==0
 coverage=read(packet['complete_binding_supplement']);lifecycle=read(packet['local_debt_lifecycle']);oldlife=read(scope['local_debt_lifecycle'])
 pending={tuple(p)for p in opening['operative_pairs']};completed={tuple(p)for p in opening['completed_local_pairs']}
 assert len(pending)==2302 and len(completed)==128 and len({c for c,f in pending})==63
 assert len({f for c,f in pending})==563
 assert pairs(coverage['rows'])==pending and len(coverage['rows'])==2302
 assert lifecycle['completed_bindings']==oldlife['completed_bindings']and pairs(lifecycle['completed_bindings'])==completed
 assert lifecycle['all_broad_original_parents_pending']is True
 oldcov=read(scope['complete_current_inputs']['current_coverage']);oldby={(r['commitment_id'],r['facet_id']):r for r in oldcov['rows']}
 for row in coverage['rows']:
  pair=row['commitment_id'],row['facet_id'];variant=resolve(row['receiver_local_argument']['literal_variant_adjudication'])
  assert variant['literal_question']==row['original_question']and variant['literal_completion_test']==row['original_completion_test'],pair
  assert variant['complete_literal_question_answered']is False and not row['receiver_local_argument']['full_original_predicate_supplied']
  assert not row['facet_closed']and not row['broader_parent_closed']
  if pair in oldby:
   old=oldby[pair];ov=resolve(old['receiver_local_argument']['literal_variant_adjudication'])
   assert row['original_question']==old['original_question']and row['original_completion_test']==old['original_completion_test']
   assert variant['exact_remaining_literal_clauses']==ov['exact_remaining_literal_clauses']
  for ref in row['current_scoped_candidate_inputs']:assert resolve(ref)==by[resolve(ref)['ordinal']]
  for ref in row['receiver_local_argument']['current_changed_producers']:
   donor=resolve(ref);record=resolve(donor['current_selected_record']);assert record==by[donor['ordinal']]
   for k,rk in [('guards','guards'),('remaining_operand','remaining_operand'),('actual_receiver','actual_receiver')]:assert donor[k]==record[rk]
 tests0=read(scope['current_execution_test_portfolio'])['tests']
 newtests=[t for t in tests0 if t['ordinal']>=88];expected={tuple(p):t for t in newtests for p in t['proposed_new_binding_pairs']}
 assert len(expected)==9
 cb={(r['commitment_id'],r['facet_id']):r for r in coverage['rows']}
 for pair,test in expected.items():
  row=cb[pair]
  assert row['original_question']==test['question']and row['original_completion_test']==test['bounded_completion_predicate']
  assert row['original_discussion_all_clauses']==test['next_exact_test']and row['original_discussion_hostile_controls']==test['hostile_controls']
 preservation=read(packet['successor_preservation']);inventory=read(preservation['all_historical_contexts']);opening_inventory=read(D+'root/complete-opening-context-inventory-v1.json')
 assert inventory['contexts']==opening_inventory['contexts']and len(inventory['contexts'])==5353
 previous=read(scope['complete_inputs']['historical_contexts']);assert inventory['contexts'][:len(previous['contexts'])]==previous['contexts']
 positions=collections.defaultdict(list)
 for i,r in enumerate(inventory['contexts']):positions[r['commitment_id'],r['facet_id']].append(i)
 for row in coverage['rows']:assert row['all_context_indices']==positions[row['commitment_id'],row['facet_id']]
 active={i for p in pending for i in positions[p]};done={i for p in completed for i in positions[p]}
 assert len(active)==5171 and len(done)==182 and not active&done and active|done==set(range(5353))
 derived=derive_counts(inventory,coverage,opening,None,lifecycle)
 assert derived['successor_active_contexts']==5171 and derived['successor_completed_contexts']==182
 # Check original opposite-lane producer joins from exact routing, not common titles.
 route=read(D+'opening-continuity/exact-binding-routing-v1.json.gz');routes={(r['commitment_id'],r['facet_id']):r for r in route['rows']}
 cross=read(coverage['crosslane_interfaces'])['rows'];assert len(cross)==62 and len(pairs(cross))==62
 lane_counts=collections.Counter()
 for r in cross:
  pair=r['commitment_id'],r['facet_id'];lane_counts[r['primary_lane']]+=1
  donors=[resolve(ref)for ref in r['current_qualified_crosslane_producers']]
  assert sorted(d['ordinal']for d in donors)==sorted(routes[pair]['current_changed_producer_test_ordinals'])
  assert r['full_original_predicate_executed']is False
  for d in donors:assert resolve(d['current_selected_record'])==by[d['ordinal']]
 assert sorted(lane_counts.values())==[31,31]
 sources=read(packet['source_followups']);oldsources=read(scope['complete_current_inputs']['source_followups'])
 assert sources['source_actions']==oldsources['source_actions']and len(sources['source_actions'])==46
 assert sources['additional_source_followups'][:50]==oldsources['additional_source_followups']and len(sources['additional_source_followups'])==57
 source_rows=read(packet['source_consumer_probes'])['rows'];keys=[(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in source_rows]
 oldsource=read(D+'opening-continuity/source-obligations-v1.json');oldrows=read(oldsource['inherited_source_consumer_mapping'])['rows']
 oldkeys={(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in oldrows}
 assert len(oldkeys)==290 and set(keys[:290])==oldkeys and len(set(keys))==len(keys)
 assert all(r['original_source_predicate_closed']is False for r in source_rows)
 discovery=read(packet['inherited_discovery_complete_consumers']);assert discovery['discoveries']==346 and len(discovery['rows'])==1911
 dr=read(D+'opening-continuity/discovery-consumer-routing-v1.json.gz');expected_discovery={(r['discovery_id'],r['consumer_test_ordinal']):r for r in dr['rows']}
 for r in discovery['rows']:
  prior=expected_discovery[r['discovery_id'],r['consumer_test_ordinal']]
  assert r['exact_inherited_consumer_question']==prior['exact_question']and r['whole_parent_closed']is False
  assert resolve(r['current_selected_record'])==by[r['consumer_test_ordinal']]
 assert len({(r['discovery_id'],r['consumer_test_ordinal'])for r in discovery['rows']})==1911
 successor=read(packet['successor_test_portfolio']);tests=successor['tests'];assert len(tests)==89 and not successor['successor_opened']and successor['successor_campaign']==405
 assert {n for t in tests for n in t['inherited_original_ordinals']}==set(range(1,90))
 for t in tests:
  record=by[t['ordinal']];assert resolve(t['current_scoped_input_ref'])==record
  assert t['actual_receiver']==record['actual_receiver']
  if t['ordinal']==87:
   assert t['current_exact_residuals']==[t['next_exact_test']]
   assert t['next_exact_test'].startswith('Use the completed Theory404 published-backend and service checks as inputs.')
   assert t['missing_registered_producer']['exact_required_input']==t['next_exact_test']
  else:assert t['current_exact_residuals']==[record['remaining_operand']]
  assert t['broader_parents_remain_open']and not t['whole_binding_coverage_from_this_test_alone']
  assert t['completed_results_are_inputs']and not t['replay_completed_proofs_as_new_work']
 # Reject current-field contradictions that otherwise perpetuate completed debt.
 for n in (23,29,76,78,88):
  text=by[n]['actual_receiver']
  assert 'equation output domain24'not in text and '16 anti-divisor-product equations remain absent'not in text,('stale current receiver',n)
 review=dict(schema='Theory404IndependentExactBindingReview-v1',status='PASS-ADVISORY',automatic_promotions=0,independent_of_primary=True,recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',opening_operative_view=scope['operative_binding_view'],selected_records=selected_ref,bindings=[],record_ids=[],new_producers=[],new_whole_binding_closures=0,broad_parent_closures=0,old_completed_inputs=128,total_completed_inputs=128,broad_parents_pending=63,completed_prefix_exactly_preserved=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,continuity_advisory=pin(a.continuity),full_coverage=packet['complete_binding_supplement'],lifecycle=packet['local_debt_lifecycle'],successor_portfolio=packet['successor_test_portfolio'],exact_new_discussion_bindings_reviewed=9,inherited_literal_variants_preserved=2293,all2302_literal_completion_variants_match_their_rows=True,all2302_global_context_index_sets_independently_reconstructed=True,crosslane_original_producer_rows_reviewed=62,crosslane_primary_counts=dict(lane_counts),actual_context_count_derivation=derived,source_actions_exact_prefix=46,supplemental_source_prefix=50,new_supplemental_sources=7,source_consumer_prefix=290,current_source_consumers=len(source_rows),inherited_discovery_groups=346,inherited_discovery_consumer_pairs=1911,pending_bindings=2302,all_historical_contexts=5353,active_contexts=5171,completed_contexts=182,review_evidence=[pin(D+'review-publication/evidence-review-v1.json'),pin(D+'review-publication/installation-review-v1.json')],specific_scientific_qualification='Completed named-sign conic40 construction and rank4 original-period certificate are successor inputs; original integral marking, product-cycle vector, exact rational4x16 matrix, remaining obstruction maps and class-normalized octic push/pull stay open. Shared-family associations are not independent experiment credit.',review_scope='All literal variants, root-qualified donor references, global context index sets, source prefixes, inherited discovery pairs and successor clauses were independently compared. Fresh lane reviews establish only their declared mathematical depth. This review does not certify actual public activation or remote state.')
 write(a.output,review);projection,_=review_count_view(review,pin(a.output),scope['operative_binding_view'],selected_ref,lambda p:read(p),pin);assert projection['total_completed_inputs']==128
 print(json.dumps(dict(status='PASS-ADVISORY',output=a.output,pending=2302,contexts=5353,completed=128,crosslane_joins=62,sources=len(source_rows),successor_tests=89)))
if __name__=='__main__':main()
