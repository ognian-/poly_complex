"""Package independently reviewed drafts; root alone adopts canonical rows."""
from copy import deepcopy
from common_v1 import *
from source_consumer_probes_v1 import dereference
B='campaign-code/theory399/'
cp=pin(B+'root/selected-records-input-v4.json')
S=read(B+'continuity-opening/source-obligations-v1.json');I={r['id']:r for r in S['additional_sources']}
A=read(OUT/'source-audit/source-review-v4.json');af=read(B+'af-source/advisory-v1.json');AF={r['id']:(i,r)for i,r in enumerate(af['source_results'])}
rows=[]
for item in A['proposed_root_supplement_rows']:
 r=deepcopy(item);sid=r['id'];spec=I[sid]
 assert r['consumer_test_ordinals']==spec['current_test_ordinals']
 r['test_ordinals']=deepcopy(spec['current_test_ordinals'])
 r['full_original_source_obligation_ref']=spec['full_source_obligation_ref']
 r['full_inherited_source_followup']=dereference(spec['full_source_obligation_ref'])
 r['root_selected_input']=cp
 r['independent_source_review']=pin(OUT/'source-audit/source-review-v4.json')
 r['source_mechanism_execution_credit_from_this_packet']=0
 r['current_source_specific_questions']={str(x['consumer_test_ordinal']):x['source_specific_question']for x in r['source_consumer_comparisons']}
 r['exact_current_missing_producers']={str(x['consumer_test_ordinal']):x['actual_missing_producer']for x in r['source_consumer_comparisons']}
 r['exact_current_falsifiers']={str(x['consumer_test_ordinal']):x['falsifier']for x in r['source_consumer_comparisons']}
 r['root_adoption_required']=True;r['root_adjudicated']=False
 if sid in AF:
  i,f=AF[sid];r['changed_AF_source_application']=ptr(B+'af-source/advisory-v1.json','/source_results/'+str(i));r['changed_AF_source_result']=f['changed_application'];r['source_application_remains_partial']=f['residual']
 for x in r['source_consumer_comparisons']:
  assert x['current_primary_result_ref']['manifest']==cp
  x['inherited_source_next_application_is_historical_literal_predicate']=True
  x['current_source_question_controls_next_pass']=True
 rows.append(r)
assert len(rows)==11 and sum(len(r['test_ordinals'])for r in rows)==21
sp=save('draft-root/cantor-source-results-v1.json',dict(schema='Theory399RootSourceResultsAdvisoryDraft-v1',rows=rows,count=11,exact_inherited_supplement_consumer_pairs=21,complete_frozen_source_mapping_count=204,all_source_mapping=pin(OUT/'source-audit/all-source-consumer-map-v1.json'),latest_source_review=pin(OUT/'source-audit/source-review-v4.json'),root_selected=cp,source_closed=False,whole_parent_closed=False,root_adoption_required=True,root_adjudicated=False,automatic_promotions=0))
# Preserve all reviewed wording changes and add the final operational service guard.
d=read(OUT/'draft-root/cantor-discovery-consumer-results-v4.json')
for r in d['rows']:
 if r['consumer_test_ordinal']==56 and r['discovery_id']in['actual-interleaved-AF-checker-and-original-core','ordered-AF-shifted-geometric-Mellin-service']:
  r['producer_specific_comparison']='A certified AF/Mellin scalar can be an input only after an actual coefficient/state/operator comparison with the81-vertex observer and its coarse Gram. The six-label observer has nine minimal hidden states and extra wrap couplings, and it lies outside the current memory service raw-hidden-dimension6 budget. Its explicit written/exact realization remains valid; accepting it through that service would require a separately reviewed contract extension. Matching scalar output supplies neither comparison.'
d['independent_comparison_review']=pin(OUT/'source-audit/discovery-comparison-review-v1.json');d['reviewed_corrections_applied']=6
dp=save('draft-root/cantor-discovery-consumer-results-v5.json',d)
# Exact pair and current-operand validation before root adoption.
wanted={(r['discovery_id'],r['consumer_test_ordinal'])for r in read(B+'continuity-opening/owner-root-cantor-v1.json')['mandatory_discovery_consumers']}
assert {(r['discovery_id'],r['consumer_test_ordinal'])for r in d['rows']}==wanted and len(d['rows'])==131
assert all(r['current_selected_record']['manifest']==cp for r in d['rows'])
assert {(r['id'],n)for r in rows for n in r['test_ordinals']}=={(s['id'],n)for s in S['additional_sources']if s['primary_owner']=='root-cantor'for n in s['current_test_ordinals']}
vp=save('draft-root/validation-v1.json',dict(schema='Theory399RootDraftValidation-v1',status='PASS-ADVISORY-DRAFT',current_selected=cp,source_draft=sp,discovery_draft=dp,exact_discovery_pairs=131,authored_comparison_texts=77,root_supplemental_sources=11,exact_root_supplement_consumer_pairs=21,all_source_pair_count=204,qualified_source_comparison_count=49,independent_review_corrections_applied=6,whole_parent_closures=0,automatic_promotions=0,root_adoption_required=True))
print(json.dumps(dict(source=sp,discovery=dp,validation=vp)))
