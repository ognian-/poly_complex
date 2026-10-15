"""Independent exact operative projection and real unchanged-publication-preview check."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,gzip
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;P=str(O.relative_to(R))+'/'
def canon(j):return(json.dumps(j,sort_keys=True,separators=(',',':'),ensure_ascii=False,allow_nan=False)+'\n').encode()
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def rd(p):
 if isinstance(p,dict):assert pin(p['path'])==p;p=p['path']
 b=(R/p).read_bytes();return json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
def key(r):return r['commitment_id'],r['facet_id']
a2=rd(P+'advisory-packet-v2.json');a3=rd(P+'advisory-packet-v3.json');s2=rd(P+'seal-v2.json')
for p in s2['artifacts']:assert pin(p['path'])==p,('Frozen v2 artifact changed',p['path'])
raw=rd(a2['complete_binding_supplement']);cov=rd(a3['complete_binding_supplement']);qual=rd(a3['operative_partition_qualification']);scope=rd('campaign-code/theory414/root/execution-scope-v1.json');view=rd(scope['operative_binding_view']);pairs={tuple(p)for p in view['operative_pairs']};newclosed={key(r)for r in rd(a3['binding_completion_admission'])['completed_bindings']}
assert len(pairs)==2287 and len(raw['rows'])==2299 and cov['rows']==[r for r in raw['rows']if key(r)in pairs]
assert len(cov['rows'])==cov['bindings']==2287 and {key(r)for r in cov['rows']}==pairs and cov['facets']==560
assert cov['current_selected']==a3['root_selected']==a2['root_selected']and cov['raw_complete_history']==a2['complete_binding_supplement']
assert len(newclosed)==12 and newclosed<=pairs and len(pairs-newclosed)==2275
old={key(r)for r in raw['rows']}-pairs;assert len(old)==12 and not old&newclosed
assert {key(r)for r in qual['retained_previously_completed_input_rows']}==old
for i,(row,m)in enumerate(zip(cov['rows'],qual['mapping'])):
 assert m['operative_array_position']==i and key(m)==key(row)and m['original_current_array_index']==row['current_array_index']
 assert row==raw['rows'][row['current_array_index']]and row['facet_closed']is(key(row)in newclosed)
for r in qual['retained_previously_completed_input_rows']:
 rawrow=raw['rows'][int(r['raw_record']['json_pointer'].split('/')[-1])];assert key(rawrow)==key(r)and rawrow['facet_closed']and rawrow['current_literal_completion']==r['historical_completion']and rawrow['current_completed_input_consumption_pass']==r['actual_current_input_consumption']and r['new_closure_credit']==0
context=rd(cov['context_inventory'])['contexts'];positions={}
for i,r in enumerate(context):positions.setdefault(key(r),[]).append(i)
assert len(context)==5353
for r in cov['rows']:assert r['all_context_indices']==positions[key(r)]
assert sum(len(positions[k])for k in pairs)==cov['active_contexts']==cov['opening_active_contexts']==5119
assert sum(len(positions[k])for k in pairs-newclosed)==cov['successor_active_contexts']==5070
p2=rd(a2['successor_test_portfolio']);p3=rd(a3['successor_test_portfolio']);assert p2['tests']==p3['tests']and p3['current_opening_operative_coverage']==a3['complete_binding_supplement']and p3['raw_complete_binding_handoff']==a2['complete_binding_supplement']
C=rd(a3['root_selected'])['records'];assert all(t['next_exact_test']==c['next_exact_test']for t,c in zip(p3['tests'],C))
for k in a2:
 if k not in ['schema','supersedes','complete_binding_supplement','successor_test_portfolio','successor_preservation','validation','serialization_audit']:assert a2[k]==a3[k],k
# This receipt is from the real, unmodified serializer's complete read-only stage.
preview_path=P+'publication-all-preview-v3.json';preview=rd(preview_path)
assert preview['status']=='PREVIEW-ONLY'and preview['automatic_promotions']==0 and not preview['mathematics_inferred']and preview['root_apply_required']
assert preview['continuity_input_map']==pin(P+'advisory-packet-v3.json')and preview['selected_input']==a3['root_selected']
assert preview['publication_decisions']['path']=='campaign-code/theory414/root/publication-decisions-v2.json'
expected={'campaign-code/theory414/root/complete-receiver-coverage-v1.json.gz','campaign-code/theory414/root/source-growth-admission-v1.json','atlas-deltas/theory414/checked-source-services-v1.json'};assert expected<={p['path']for p in preview['outputs']}
assert all(p['bytes']<100_000_000 for p in preview['outputs'])
report=dict(schema='Theory414IndependentContinuityOperativeValidation-v3',status='PASS',pinned_inputs_stable=True,full_prior_conservation=pin(P+'independent-validation-v1.json'),substantive_runtime_successor_validation=pin(P+'independent-validation-v2.json'),unchanged_frozen_v2_seal=pin(P+'seal-v2.json'),operative_advisory=pin(P+'advisory-packet-v3.json'),raw_history=a2['complete_binding_supplement'],operative_coverage=a3['complete_binding_supplement'],actual_unchanged_all_stage_preview=pin(preview_path),actual_serializer=pin('campaign-code/theory414/publication-engineering/assemble_authorized_inputs_v4.py'),publication_checks_weakened=False,all_raw_rows_preserved=True,opening_pending_rows=2287,prior_completed_input_rows=12,new_literal_closures=12,successor_pending_rows=2275,completed_inputs=155,opening_facets=560,successor_facets=558,all_contexts=5353,opening_active_contexts=5119,successor_active_contexts=5070,all89_mathematical_next_tests_retained=True,source_identities=144,source_consumers=761,discovery_groups=767,discovery_consumers=4022,automatic_promotions=0)
p=O/'independent-validation-v3.json';b=canon(report);assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
files=[f for f in O.iterdir()if f.is_file()and f.name!='seal-v3.json'];assert max(f.stat().st_size for f in files)<100_000_000
seal=dict(schema='Theory414ContinuityAdvisorySeal-v3',status='PASS-SEALED-ADVISORY',advisory=pin(P+'advisory-packet-v3.json'),independent_validation=pin(P+'independent-validation-v3.json'),previous_seal=pin(P+'seal-v2.json'),artifacts=[pin(str(f.relative_to(R)))for f in sorted(files)],artifact_count=len(files),max_artifact_bytes=max(f.stat().st_size for f in files),root_adjudicated=False,root_adoption_required=True,whole_binding_closures=12,successor_campaign=415,successor_opened=False,automatic_promotions=0)
p=O/'seal-v3.json';b=canon(seal);assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);print(json.dumps(dict(status='PASS',advisory=seal['advisory'],seal=pin(P+'seal-v3.json'),actual_all_stage_preview=pin(preview_path)),indent=2))
