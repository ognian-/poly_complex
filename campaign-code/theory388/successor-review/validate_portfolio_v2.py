#!/usr/bin/env python3
"""Reference and completeness checks, not mathematical promotion or execution."""
import hashlib,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
cache={};documents={};refs=0;pointers=0

def doc(p):
 if p not in documents:documents[p]=json.loads((ROOT/p).read_text())
 return documents[p]
def checkpin(d):
 global refs
 p=d['path']
 if p not in cache:
  b=(ROOT/p).read_bytes();cache[p]=(len(b),hashlib.sha256(b).hexdigest())
 assert cache[p]==(d['bytes'],d['sha256']),(p,'pin mismatch')
 refs+=1

def pointer(d):
 global pointers
 v=doc(d['manifest']['path'])
 for part in d['json_pointer'].split('/')[1:]:
  part=part.replace('~1','/').replace('~0','~')
  v=v[int(part)] if isinstance(v,list) else v[part]
 pointers+=1

def walk(d):
 if isinstance(d,dict):
  if {'path','bytes','sha256'}<=set(d):checkpin(d)
  if 'manifest' in d and 'json_pointer' in d and {'path','bytes','sha256'}<=set(d['manifest']):pointer(d)
  for v in d.values():walk(v)
 elif isinstance(d,list):
  for v in d:walk(v)

files=['successor-test-portfolio-v2.json','complete-consumption-map-v2.json','source-followups-v2.json']
for f in files:walk(json.loads((OUT/f).read_text()))
p=doc(str((OUT/files[0]).relative_to(ROOT)));c=doc(str((OUT/files[1]).relative_to(ROOT)));s=doc(str((OUT/files[2]).relative_to(ROOT)))
w=doc(p['baseline_inputs']['whole_view']['path']);r=doc(p['baseline_inputs']['current_root_selected']['path']);old=doc(p['baseline_inputs']['original57_portfolio']['path'])
assert [x['ordinal'] for x in p['tests']]==list(range(1,60))
assert [x['original_ordinal'] for x in c['previous57_test_consumption']]==list(range(1,58))
assert [x['source_action_ordinal'] for x in s['source_actions']]==list(range(46))
assert {x['record_id'] for x in c['all62_root_admitted_record_consumption']}=={x['id'] for x in r['records']}
assert all(x['successor_test_ordinals'] for x in c['all62_root_admitted_record_consumption'])
parents={x['commitment_id'] for x in w['parent_assignments']}
assert len(parents)==63 and len(w['facet_assignments'])==556 and len(w['operative_binding_assignments'])==2290
assert len(w['source_action_assignments'])==46 and len(w['completed_whole_inputs']['assignments'])==94
for row in p['tests']:
 assert set(row['missing_registered_producer']['registered_commitment_ids'])<=parents
 assert row['next_exact_test'] and row['cheapest_falsifier'] and row['missing_registered_producer']['exact_required_input']
 assert row['broader_parents_remain_open'] and not row['whole_binding_coverage_from_this_test_alone']
 n=row['ordinal']
 if n<=57:
  assert row['predecessor_test_ids']==[old['tests'][n-1]['id']]
  assert row['source_action_ordinals']==old['tests'][n-1].get('source_action_ordinals',[])
for row in s['source_actions']:assert row['candidate_successor_test_ordinals'] and row['current_root_reviewed_source_association_refs']
assert sum(x['estimated_substantive_work_units'] for x in p['coherent_execution_bundles'])==120
assert sum(x['protected_source_implementation_work_units'] for x in p['coherent_execution_bundles'])==36
assert sorted(n for x in p['coherent_execution_bundles'] for n in x['test_ordinals'])==list(range(1,60))
assert all('already proved' in p['tests'][n-1]['completed_crossline_input'] for n in [28,51,58,59])
assert all('algebraic primitive Mukai p' in p['tests'][n-1]['corrected_source_premise'] for n in [24,32,33])
assert p['source_association_role_counts']=={'independently-derived-adjacent-mathematics':18,'receiver-local-source-guard-investigation':30,'receiver-local-mechanism-execution':31,'campaign-context-only':37}
assert sum(len(x['association_roles']) for x in s['source_actions'])==113
assert len(p['additional_current_source_associations'])==3
report={'schema':'Theory388SuccessorAdvisoryIntegrityCheck-v2','passed':True,'reference_occurrences_verified':refs,'distinct_files_hashed':len(cache),'json_pointers_resolved':pointers,'inherited_tests':57,'total_tests':59,'source_actions':46,'root_records_consumed':62,'all_whole_view_counts_match':True,'mathematical_adjudication':False,'research_execution_claim':False,'automatic_promotions':0}
(OUT/'validation-v2.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
print(json.dumps(report,sort_keys=True))
