#!/usr/bin/env python3
"""Independent bounded closure-schema and adversarial guard review. No closure run."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from unittest.mock import patch
import json,sys
R=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent;D='campaign-code/theory424/'
sys.path[:0]=[str(R/(D+'publication-engineering')),str(R/(D+'publication-prep'))]
import finish_campaign_v9 as F
import prepare_closure_inputs_v6 as P
from derive_context_counts_v1 import derive_counts
cases=[]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def check(label,ok):assert ok,label;cases.append(dict(control=label,status='PASS'))
def rejects(label,fn):
 try:fn()
 except (ValueError,AssertionError,TypeError,KeyError):cases.append(dict(control=label,status='REJECTED-AS-REQUIRED'));return
 raise AssertionError('Accepted hostile '+label)
flags=('clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor')
s=dict(campaign=424,successor_campaign=425,automatic_promotions=0,head='a'*40,upstream_head='a'*40,remote_head='a'*40,**{k:True for k in flags})
f=F.final_state_assertions(s)
check('campaign-closure-keeps-aggregate-goal-active',f['campaign_scope_achieved']is True and f['goal_scope_achieved']is False and f['eligible_for_tool_goal_completion']is False and f['goal_complete']is False and f['enclosing_goal_still_active']is True)
for k in flags:rejects('missing-'+k,lambda k=k:F.final_state_assertions(dict(s,**{k:False})))
for k,v in [('campaign',425),('successor_campaign',426),('head','x'*40),('remote_head','b'*40),('upstream_head','b'*40),('automatic_promotions',False),('automatic_promotions',0.0)]:rejects('final-state-'+k+'-'+str(v),lambda k=k,v=v:F.final_state_assertions(dict(s,**{k:v})))
rejects('report-metadata-shadow',lambda:F.merge_final_report(s,f,goal_complete=True))
rejects('report-conflicting-shared-state',lambda:F.merge_final_report(s,dict(f,automatic_promotions=1)))
trajectory=dict(status='PASS',automatic_promotions=0,training_effective_sample_size=0,canonical_mathematical_families=6)
projection=F.trajectory_report_fields(trajectory)
check('trajectory-status-does-not-shadow-campaign-status','status'not in projection and projection['trajectory_check_result']==trajectory)
for k,v in [('status','FAIL'),('automatic_promotions',False),('trajectory_check_result',{})]:rejects('trajectory-'+k,lambda k=k,v=v:F.trajectory_report_fields(dict(trajectory,**{k:v})))
old=dict(source_actions=[dict(source_action_ordinal=1)],additional_source_followups=[dict(id='old')]);new=deepcopy(old);new['additional_source_followups'].append(dict(id='new'))
ref=lambda p:dict(path=p,bytes=1,sha256='a'*64)
source_admission=dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_sources=ref('old'),new_sources=ref('new'),accepted=[dict(id='new',record_id='r',successor_test_id='t',evidence=[ref('proof')])]);tests=[dict(id='t',consumes_record_ids=['r'])]
check('source-growth-exact-root-consumer-admission',len(F.source_growth_contract(old,new,source_admission,ref('old'),ref('new'),['r'],tests))==1)
for name,mutate in [('lost-old-source',lambda n,a,t:n['source_actions'].clear()),('rewritten-prefix',lambda n,a,t:n['additional_source_followups'][0].update(id='other')),('duplicate-source',lambda n,a,t:n['additional_source_followups'].append(dict(id='new'))),('nonroot-source',lambda n,a,t:a.update(root_adjudicated=False)),('wrong-source-pin',lambda n,a,t:a['new_sources'].update(sha256='0'*64)),('wrong-consumer',lambda n,a,t:t[0].update(consumes_record_ids=[])),('missing-evidence',lambda n,a,t:a['accepted'][0].update(evidence=[]))]:
 n,a,t=deepcopy(new),deepcopy(source_admission),deepcopy(tests);mutate(n,a,t)
 rejects('growth-'+name,lambda n=n,a=a,t=t:F.source_growth_contract(old,n,a,ref('old'),ref('new'),['r'],t))
# Four historical occurrences but only two bindings. This must never conflate the units.
hist=dict(contexts=[dict(commitment_id='p',facet_id='pending')for _ in range(3)]+[dict(commitment_id='p',facet_id='old')])
opening=dict(all_historical_pairs=[['p','pending'],['p','old']],operative_pairs=[['p','pending']],completed_local_pairs=[['p','old']])
life=dict(completed_bindings=[dict(commitment_id='p',facet_id='old')])
coverage=dict(root_adjudicated=True,root_adoption_required=True,automatic_promotions=0,rows=[dict(commitment_id='p',facet_id='pending',all_context_indices=[0,1,2])],active_contexts=1,completed_input_contexts=1)
c=derive_counts(hist,coverage,opening,None,life)
check('binding-and-occurrence-units-separated',c['historical_contexts']==4 and c['historical_bindings']==2 and c['opening_investigated_contexts']==3 and c['opening_investigated_bindings']==1 and c['successor_completed_contexts']==1)
corrected=dict(active_contexts=3,completed_input_contexts=1)
q=dict(schema='Theory424CoverageCountSemanticsQualification-v1',status='PASS',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,all_rows_and_mathematical_claims_unchanged=True,root_adoption_status_qualified=True,coverage=ref('cov'),qualified_coverage=ref('qualified'),original_investigation_header=dict(active_contexts=1,completed_input_contexts=1),qualified_investigation_header=corrected,header_correction_required=True)
mapping={'historical_contexts':'historical_contexts','completed_contexts':'successor_completed_contexts','completed_local_bindings':'successor_completed_bindings','inherited_completed_contexts':'inherited_completed_contexts','newly_completed_binding_count':'new_completed_bindings','newly_completed_contexts':'new_completed_contexts','opening_investigation_bindings':'opening_investigated_bindings','opening_investigation_contexts':'opening_investigated_contexts','successor_pending_bindings':'successor_pending_bindings','successor_pending_contexts':'successor_active_contexts'}
q.update({k:c[v]for k,v in mapping.items()})
qc=dict(coverage,**corrected);qc.update(root_adoption_required=False,original_coverage=q['coverage'],count_header_semantics='active_contexts and completed_input_contexts describe the opening investigation partition; successor counts are separate explicit fields. Row values are unchanged.',inherited_completed_contexts=1,newly_completed_contexts=0,opening_investigation_bindings=1,opening_investigation_contexts=3,completed_local_bindings=1,successor_completed_contexts=1,successor_pending_bindings=1,successor_pending_contexts=3)
check('qualified-count-view-exact-output',F.qualified_coverage_counts(q,coverage,qc,hist,opening,life,None)==c)
for k in mapping:
 z=deepcopy(q);z[k]+=1;rejects('wrong-count-'+k,lambda z=z:F.qualified_coverage_counts(z,coverage,qc,hist,opening,life,None))
z=deepcopy(qc);z['rows'][0]['all_context_indices']=[0,1];rejects('qualified-row-change',lambda:F.qualified_coverage_counts(q,coverage,z,hist,opening,life,None))
z=deepcopy(coverage);z['rows'][0]['all_context_indices']=[0,1,1];rejects('duplicate-context-index',lambda:derive_counts(hist,z,opening,None,life))
# Actual independently reviewed packet maps to the unchanged count view.
review=F.read(D+'review-publication/independent-exact-binding-review-v1.json')
actual,counts=F.review_count_view(review,pin(D+'review-publication/independent-exact-binding-review-v1.json'),review['opening_operative_view'],review['selected_records'],F.read,pin)
check('actual-final-review-schema-consumed',actual['new_whole_binding_closures']==0 and counts['old_completed_inputs']==counts['total_completed_inputs']==158)
# Required public checker accepts explicit actual records, rejects absent observations.
public=dict(automatic_promotions=0,status='PASS',aliases_equal_published_snapshots=True,published_manual_and_config_unchanged=True,literal_fenced_commands=1,checked_invocations=[dict(service_id='s',passed=True,returncode=0,command=['execute','s'],input=ref('input'),output=ref('output'))],manual_commands=[dict(passed=True,returncode=0,expected_returncode=0)],reviewed_library=dict(total=10,scoped_results=9,pending_questions=1))
pub=dict(cumulative_reviewed_records=10,cumulative_scoped=9,cumulative_pending=1)
check('public-observation-schema',F.public_review_counts(public,{'s'},pub)['public_runtime_invocations']==1)
for name,mutate in [('missing-service',lambda z:z['checked_invocations'][0].update(service_id='other')),('manual-failed',lambda z:z['manual_commands'][0].update(passed=False)),('alias-drift',lambda z:z.update(aliases_equal_published_snapshots=False)),('counts-invented',lambda z:z['reviewed_library'].update(total=11)),('missing-input-pin',lambda z:z['checked_invocations'][0].pop('input'))]:
 z=deepcopy(public);mutate(z);rejects('public-'+name,lambda z=z:F.public_review_counts(z,{'s'},pub))
check('prepare-default-does-not-apply',F.APPLY is False and not F.PLANNED)
path=D+'review-publication/in-memory-only.json';F.put(path,{'automatic_promotions':0});check('closure-read-only-output-is-memory-only',path in F.PLANNED and not(R/path).exists());F.PLANNED.clear()
rejects('closure-escape-path',lambda:F.put('../escape.json',{}))
with patch.object(F,'CAP',2):rejects('strict-closure-file-cap',lambda:F.put(path,{}))
check('prepared-encoding-physical-cap-stays-explicit','len(b)<100_000_000'in Path(P.__file__).read_text())
report=dict(schema='Theory424IndependentClosureSchemaReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,independent_of_closure_implementation=True,implementations=[pin(str(Path(x.__file__).relative_to(R)))for x in (F,P)],additional_helpers=[pin(D+'publication-engineering/derive_context_counts_v1.py'),pin(D+'publication-engineering/whole_binding_closure_v1.py'),pin(D+'publication-engineering/review_count_view_v2.py')],final_continuity_packet=pin(D+'review-continuity/advisory-packet-v2.json'),independent_assembly_review=pin(D+'review-publication/independent-assembly-validation-v1.json'),local_binding_review=pin(D+'review-publication/independent-exact-binding-review-v1.json'),effort_review=pin(D+'review-publication/independent-effort-audit-v1.json'),checks=cases,all_original_literal_fields_and_pending_completed_partition_preserved=True,actual_final_state_not_yet_claimed=True,actual_postactivation_public_and_official_receipts_required=True,retained_canonical_checker='Unchanged apoly/research_commitments.py through unchanged397v2 invocation-local cache;424 closure remains physical-ledger scoped.',campaign_goal_boundary='424 may close only its own scope.425 remains unopened;424-427 aggregate goal stays active.',source_growth_boundary='Current source identities/applications and current discovery consumers are conserved; counts are not mathematical experiment counts.',rollover_boundary='Manifest installation is separately reviewed after final424 append; no424 default route change. New425 copied adapters and actual-flow tests remain required.',review_depth='Pure helper hostile fixtures plus read-only source inspection and exact final continuity input schemas. This review does not fabricate root validation, public execution, Git cleanliness or remote equality.',source_research_novelty_credit=0,authoritative_paths_written=[])
out=H/'closure-schema-review-v1.json';assert not out.exists();out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status=report['status'],controls=len(cases),receipt=pin(str(out.relative_to(R))))))
