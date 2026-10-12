#!/usr/bin/env python3
"""Audit the additive deployed scope2; do not replay unchanged mathematics."""
from pathlib import Path
from functools import cache
import hashlib,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
@cache
def raw(p):return (R/p).read_bytes()
@cache
def load(p):return json.loads(raw(p))
@cache
def pin(p):
 b=raw(p);return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def verify(p):assert pin(p['path'])=={k:p[k] for k in ('path','bytes','sha256')};return load(p['path'])
def main():
 prior=load('campaign-code/theory387/review-continuity/global-successor-audit-v1.json');assert prior['status']=='PASS'
 s1=verify(prior['scope']);s2=load('planning/after-theory387/scope-v2.json');q=load('campaign-code/theory387/root/current-scope-deployment-qualification-v1.json');repair=verify(q['deployment_repair']);config=verify(s2['current_search_configuration']);oldconfig=verify(s1['current_search_configuration'])
 allowed={'complete_scope_rule','current_manual','current_search_configuration','current_search_deployment_repair','historical_inherited_complete_scope_rule','historical_theory387_v1_current_manual','historical_theory387_v1_current_search_configuration','previous_publication_scope','scope_id'}
 changed={k for k in set(s1)|set(s2) if s1.get(k)!=s2.get(k)}
 roles=load('campaign-code/theory387/root/input-versions-v1.json')['inputs'];portfolio=verify(s2['root_theory387_successor_test_portfolio']);whole=verify(portfolio['whole_view_assignments']);sources=verify(portfolio['current_searchable_source_associations']);selected=verify(roles['selected_records']);atlas=verify(s2['complete_theory387_record_catalog'][0]);doc=raw('next-campaign-after-theory387-v2.md').decode()
 checks={
 'previous_scope_and_audit_preserved':q['historical_scope']==prior['scope'] and pin('next-campaign-after-theory387.md')==prior['next_campaign_document'],
 'current_scope_root_admitted':q['root_adjudicated'] is True and q['current_scope']==pin('planning/after-theory387/scope-v2.json'),
 'only_declared_operational_fields_changed':changed==allowed,
 'all63_questions_identical':s2['questions']==s1['questions'] and len(s2['questions'])==63,
 'all_historical_context_and_mathematical_fields_identical':all(s2.get(k)==v for k,v in s1.items() if k not in allowed),
 'operative_and_lifecycle_views_identical':s2['operative_binding_view']==s1['operative_binding_view'] and s2['local_debt_lifecycle']==s1['local_debt_lifecycle'],
 'ledger_prefix_and_event_count_identical':s2['opening_prefix']==s1['opening_prefix'] and s2['opening_event_count']==s1['opening_event_count'],
 'historical_count_wording_preserved':s2['historical_inherited_complete_scope_rule']==s1['complete_scope_rule'],
 'current_count_rule_matches_authority':all(token in s2['complete_scope_rule'] for token in ['57','63','556','2290','46','5307','94']),
 'current_manual2_pin':s2['current_manual']==repair['new_manual'] and pin(s2['current_manual']['path'])==s2['current_manual'],
 'current_config2_pin':s2['current_search_configuration']==repair['new_configuration'] and config['immutable_configuration']=='theory387-search-current-v2.json',
 'active_search_configuration_matches_v2':load('search-current.json')==config,
 'active_manual_matches_v2':raw('search-manual.md')==raw(s2['current_manual']['path']),
 'checked_service_admission2_selected':config['checked_source_services']['admission']==repair['new_admission'],
 'service_contract_registry_unchanged':config['checked_source_services']['manifest']==oldconfig['checked_source_services']['manifest'],
 'service_dispatcher_unchanged':config['checked_source_services']['dispatcher']==oldconfig['checked_source_services']['dispatcher'],
 'all57_current_tests_unchanged':portfolio['tests']==load(s1['root_theory387_successor_test_portfolio']['path'])['tests'] and len(portfolio['tests'])==57,
 'current_role_map_selected3_portfolio2_unchanged':pin('campaign-code/theory387/root/input-versions-v1.json')==prior['root_input_versions'] and roles['successor_portfolio']==s2['root_theory387_successor_test_portfolio'],
 'all63_current_clauses_consumed_and_exported':len(selected['records'])==63 and {r['id'] for r in selected['records']}=={r['id'] for r in atlas['records']}=={r for t in portfolio['tests'] for r in t['consumes_record_ids']},
 'all46_literal_sources_and49_associations':len(whole['source_action_assignments'])==46 and len(sources['associations'])==49 and {s['inventory_ordinal'] for s in sources['associations']}==set(range(46)),
 'all2290_live_and94_completed_inputs':len(whole['operative_binding_assignments'])==2290 and len(whole['completed_whole_inputs']['assignments'])==94,
 'next_document_selects_scope2_and_unchanged_assignment':'planning/after-theory387/scope-v2.json' in doc and 'successor-prep/whole-view-assignment-v2.json' in doc and 'root/successor-test-portfolio-v2.json' in doc,
 'no_successor_execution_or_promotion':s2['successor_opened'] is False and q['successor_opened'] is False and s2['automatic_promotions']==q['automatic_promotions']==config['automatic_promotions']==0,
 }
 for version in [1,2]:checks[f'advisory_seal_v{version}_intact']=all(pin(f['path'])==f for f in load(f'campaign-code/theory387/successor-prep/seal-v{version}.json')['files'])
 result={'schema':'Theory387GlobalSuccessorAudit-v2','status':'PASS' if all(checks.values()) else 'FAIL','checks':checks,'scope':pin('planning/after-theory387/scope-v2.json'),'previous_complete_mathematical_audit':pin('campaign-code/theory387/review-continuity/global-successor-audit-v1.json'),'root_deployment_qualification':pin('campaign-code/theory387/root/current-scope-deployment-qualification-v1.json'),'root_input_versions':pin('campaign-code/theory387/root/input-versions-v1.json'),'next_campaign_document':pin('next-campaign-after-theory387-v2.md'),'search_configuration':s2['current_search_configuration'],'manual':s2['current_manual'],'changed_scope_fields':sorted(changed),'current_counts':prior['current_counts'],'source_association_classes':prior['source_association_classes'],'mathematical_replay_required':False,'mathematical_replay_reason':'All mathematical scope fields, exact original questions, ledger prefix, operative/lifecycle views and current role map are identical; prior complete audit remains pinned.','service_recipe_execution_boundary':'This receipt checks deployment/continuity pins; postrepair literal service execution is separately validated by the runtime lane.','automatic_promotions':0,'successor_executed':False}
 out=O/'global-successor-audit-v2.json';assert not out.exists();out.write_text(json.dumps(result,indent=2,sort_keys=True)+'\n');print(json.dumps(result,indent=2));assert all(checks.values()),[k for k,v in checks.items() if not v]
if __name__=='__main__':main()
