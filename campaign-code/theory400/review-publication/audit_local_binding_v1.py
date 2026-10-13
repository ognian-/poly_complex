"""Independent current400 root-input partition audit; no authority writes.

Consumes actual installed root roles and compressed current/advisory coverage.
Does not claim a future publication-generated successor view has been reviewed.
"""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import json,gzip,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];OUT=Path(__file__).parent;BASE='campaign-code/theory400/'
sys.path.insert(0,str(R/(BASE+'closure-extension')))
from whole_binding_closure_v1 import validate_residuals,validate_lifecycle,pairs
CACHE={}
def need(ok,why):
 if not ok:raise ValueError(why)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;need(p.resolve().is_relative_to(R)and not p.is_symlink(),'Contained exact file required');b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):
 if isinstance(p,dict):need(pin(p['path'])==p,'Changed exact input pin');p=p['path']
 raw=(R/p).read_bytes();CACHE[p]=dict(path=p,bytes=len(raw),sha256=sha256(raw).hexdigest())
 return json.loads(gzip.decompress(raw)if str(p).endswith('.gz')else raw)
def main():
 scope=read(BASE+'execution-scope-v1.json');roles=read(BASE+'root/input-versions-v1.json');local=read(BASE+'root/local-binding-completion-v1.json');cov=read(BASE+'root/complete-receiver-coverage-v1.json.gz');contract=read(BASE+'root/publication-contract-v1.json');decisions=read(contract['root_publication_decisions'])
 need(roles['root_adjudicated']is True and roles['automatic_promotions']==0,'Current root roles required')
 for ref in roles['inputs'].values():need(pin(ref['path'])==ref,'Changed current role pin')
 selected_ref=roles['inputs']['selected_records'];selected=read(selected_ref)['records'];need(len(selected)==75 and selected_ref['sha256']=='d9e074c7646444a44f65909a723f38eb5348e8ef2e675104bee0704ae983c80d','Exact final selectedv2 required')
 lifecycle=read(roles['inputs']['local_debt_lifecycle']);old=read(scope['local_debt_lifecycle']);opening=read(scope['operative_binding_view']);residual=read(roles['inputs']['residual_decisions']);portfolio=read(roles['inputs']['successor_portfolio']);assembly=read(roles['inputs']['record_assembly']);advisor=read(cov['previous_advisory'])
 cap=read(BASE+'prep/predecessor-capture-v1.json');oldcoverage=read(cap['inputs']['current_coverage']);historical=pairs(opening['all_historical_pairs'],'Opening historical',False);pending=pairs(opening['operative_pairs'],'Opening pending',False);completed=pairs(old['completed_bindings'],'Historical completed')
 need(lifecycle['completed_bindings']==old['completed_bindings']and len(completed)==96,'Exact96 completed prefix changed')
 need(historical==completed|pending and not completed&pending and len(pending)==2288,'Opening exact partition differs')
 need(pairs(cov['rows'],'Current coverage')==pending and len(cov['rows'])==2288,'Current coverage pair partition differs')
 need(len({p for p,f in pending})==63 and len({f for p,f in pending})==555,'Current parent/facet count differs')
 need([(r['binding_index'],r['commitment_id'],r['facet_id'])for r in cov['rows']]==[(r['binding_index'],r['commitment_id'],r['facet_id'])for r in oldcoverage['rows']],'Original nonconsecutive indices/order/identities changed')
 need(len(advisor['rows'])==len(cov['rows']),'Advisory coverage count differs')
 allowed={'adjudicated_by','prospective_attempt_accepted','root_substantive_attempt_adjudication_required','root_attempt_authority','root_mathematical_qualification'}
 for a,b in zip(advisor['rows'],cov['rows']):
  need({k:v for k,v in a.items()if k not in allowed}=={k:v for k,v in b.items()if k not in allowed},'Root serializer changed advisory mathematics/identity')
  need(b['adjudicated_by']=='root'and b['prospective_attempt_accepted']is True and b['root_substantive_attempt_adjudication_required']is False,'Current root coverage authority differs')
  need(b['facet_closed']is False and b['broader_parent_closed']is False and b['automatic_promotions']==0,'Unadmitted coverage closure')
 need(cov['historical_contexts']==5307 and cov['active_contexts']==5211 and cov['completed_input_contexts']==96,'Historical/active context conservation differs')
 need(local['completed_bindings']==local['record_ids']==[]and local['old_completed_inputs']==local['new_completed_inputs']==96,'Local completion differs from zero-closure decision')
 need(decisions['new_whole_binding_closures']==decisions['new_exact_local_discharges']==local['new_whole_binding_closures']==0 and decisions.get('binding_completion_admission')is None,'Zero-closure admission boundary')
 validate_lifecycle(old['completed_bindings'],lifecycle['completed_bindings'],None)
 need(validate_residuals(residual,pending,set())==pending,'Residual coverage differs')
 need(lifecycle['all_broad_original_parents_pending']is True and lifecycle['preserve_all_historical_contexts']is True and lifecycle['operative_exclusions_are_exact_completed_bindings']is True,'Lifecycle preservation boundary')
 for key in ['partial_completed_clauses','partial_transitions']:need(lifecycle[key]==old[key],'Historical partial state changed')
 need(lifecycle['new_completed_scoped_clauses']==75,'Scoped clause count differs')
 ids={r['id']for r in selected};need(set(residual['residual_targets'])==ids,'Residual selected identities differ')
 need(all(r['root_adjudicated']is True and r['full_parent_closed']is False and not r['native_ports']and not r['semantic_executable']for r in selected),'Selected authority boundary changed')
 need(len(portfolio['tests'])==decisions['successor_test_count']and portfolio['successor_campaign']==401 and portfolio['successor_opened']is False,'Successor scope/actual count differs')
 need({rid for t in portfolio['tests']for rid in t['consumes_record_ids']}==ids,'Successor does not consume exactly all selected records')
 for key in ['families','work_groups','halo']:need(assembly[key]==decisions[key],'Root assembly interpretation differs')
 need(all(assembly['source_context'][k]==v for k,v in decisions['source_context'].items()),'Current source context differs')
 effort=read(assembly['source_context']['paper_execution_effort_receipt']);need(Fraction(effort['protected_fraction'])>=Fraction(1,4),'Actual protected paper execution floor')
 services=read('atlas-deltas/theory400/checked-source-services-v1.json')['services'];previous=read(cap['checked_service_prefix'])['services'];need(len(previous)==205 and len(services)==210 and services[:205]==previous,'Exact checked prefix changed')
 need({s['id']for s in services[205:]}==set(decisions['checked_service_authorities']),'Current checked identities differ')
 for ref in CACHE.values():need(pin(ref['path'])==ref,'Input changed during audit')
 report=dict(schema='Theory400IndependentLocalBindingReview-v1',status='PASS',automatic_promotions=0,recommendation='PRESERVE-EXACT-COMPLETED-PREFIX',independent_of_primary=True,primary_continuity_author_independent=True,authority='Independent post-serializer exact partition and current-input audit; scoped results remain inputs, not whole-binding completions.',bindings=[],record_ids=[],new_producers=[],new_whole_binding_closures=0,broad_parent_closures=0,old_completed_inputs=96,total_completed_inputs=96,parents=63,facets=555,operative_bindings=2288,completed_input_contexts=96,historical_contexts=5307,new_scoped_results=75,independent_binding_experiment_claims=0,completed_prefix_exactly_preserved=True,current_partition_matches_opening_exactly=True,all_proposed_residual_targets_remain_operative=True,do_not_rewrite_historical_record_or_contexts=True,preserve_completed_binding_as_input_and_reopen_after_dependency_change=True,root_selected_current_scope_and_authority_verified=True,actual_published_successor_view_reviewed=False,actual_applied_root_inputs_reviewed=True,actual_current_coverage_stored_bytes=pin(BASE+'root/complete-receiver-coverage-v1.json.gz')['bytes'],coverage_is_lossless_gzip=True,original_nonconsecutive_index_order_exactly_preserved=True,declared_paper_effort=dict(protected=effort['protected_implementation_units'],total=effort['total_substantive_units'],fraction=effort['protected_fraction'],retrospective_estimate=True),implementation=pin(__file__),inputs=list(CACHE.values()),remaining_gate='The actual publication-generated successor view remains for the final exact_partition closure gate. No future output is attested.',role_coupling='Reviewer prepared transport/serializer advice and identified stale current prose; independent of the primary mathematical proof and continuity investigation authors. This partition audit is not another mathematical experiment.',authoritative_writes_performed=False)
 p=OUT/'local-binding-review-v1.json';raw=(json.dumps(report,sort_keys=True,indent=2)+'\n').encode();need(not p.exists()or p.read_bytes()==raw,'Immutable zero-closure review differs');p.write_bytes(raw);print('PASS actual current root-input partition:96 completed,2288 pending,75 scoped,0 closures; independent review written in assigned review directory')
if __name__=='__main__':main()
