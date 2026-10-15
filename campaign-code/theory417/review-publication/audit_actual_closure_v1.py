#!/usr/bin/env python3
"""Final actual publication/partition review. Missing prerequisites fail, never pass.

Writes only independent review files. All hostile mutations are in memory;
root decisions, official checker results, public artifacts remain exact inputs.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,gzip,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D='campaign-code/theory417/';O=D+'review-publication/'
sys.path.insert(0,str(R/D/'publication-engineering'));sys.path.insert(0,str(R/D/'publication-prep'))
import whole_binding_closure_v1 as binding
from review_count_view_v2 import review_count_view
from derive_context_counts_v1 import derive_counts
from compact_questions_v1 import context_inventory
import finish_campaign_v7 as finish
cache={};pins={}
def read(p):
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return deepcopy(cache[p])
def pin(p):
 if p not in pins:
  b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return deepcopy(pins[p])
def need(x,s):
 if not x:raise ValueError(s)
def check(ref):need(pin(ref['path'])=={k:ref[k]for k in('path','bytes','sha256')},'stale pin:'+ref['path'])
def put(p,j):
 need(p.startswith(O),'review-only write');(R/p).write_text(json.dumps(j,sort_keys=True,indent=2)+'\n');return pin(p)
required=[D+'root/input-versions-v1.json',D+'root/publication-contract-v1.json',D+'root/local-binding-completion-v1.json',D+'root/count-semantics-qualification-v1.json',D+'root/continuity-conservation-v1.json',D+'root/official-closure-check-v1.json',D+'root/official-successor-check-v1.json',D+'root/public-validation/review-v1.json','theory417-scoped-math-publication-v1.json','theory417-search-current-v1.json','theory417-search-manual-v1.md','planning/after-theory417/scope-v1.json']
partition_only=sys.argv[1:]==['--partition-only']
need(not sys.argv[1:]or partition_only,'Only --partition-only is supported')
if partition_only:required=[p for p in required if '/official-'not in p and '/public-validation/'not in p]
missing=[p for p in required if not(R/p).exists()]
need(not missing,'Final closure prerequisites absent: '+repr(missing))
roles=read(D+'root/input-versions-v1.json')['inputs'];scope=read(D+'root/execution-scope-v1.json');opening=read(scope['operative_binding_view']['path']);old=read(scope['local_debt_lifecycle']['path']);contract=read(D+'root/publication-contract-v1.json');decisions=read(contract['root_publication_decisions']['path']);selected=roles['selected_records'];life=read(roles['local_debt_lifecycle']['path']);res=read(roles['residual_decisions']['path']);local=read(D+'root/local-binding-completion-v1.json');con=read(D+'root/continuity-conservation-v1.json');successor=read(con['operative_view']['path']);reviewref=decisions['local_binding_independent_review'];rv=read(reviewref['path']);q=read(D+'root/count-semantics-qualification-v1.json');coverage=read(q['coverage']['path']);qualified=read(q['qualified_coverage']['path']);public=None if partition_only else read(D+'root/public-validation/review-v1.json');pub=read('theory417-scoped-math-publication-v1.json');cfg=read('theory417-search-current-v1.json')
for ref in [*roles.values(),scope['operative_binding_view'],scope['local_debt_lifecycle'],contract['root_publication_decisions'],reviewref,con['operative_view'],q['coverage'],q['qualified_coverage']]:check(ref)
checks=[]
def accept(n,fn):
 value=fn();checks.append(dict(name=n,expectation='accept',passed=True));return value
def reject(n,fn):
 try:fn()
 except(ValueError,AssertionError,KeyError,TypeError)as e:checks.append(dict(name=n,expectation='reject',passed=True,error=str(e)))
 else:raise AssertionError('hostile accepted: '+n)
ad=accept('actual root explicit publication decision and admitted exact literal predicates',lambda:binding.validate_admission(decisions,selected,scope['operative_binding_view'],read,check))
accept('actual completed evidence prefix155 plus exact admitted3 append',lambda:binding.validate_lifecycle(old['completed_bindings'],life['completed_bindings'],ad))
counted,projection=accept('actual sealed independent literal review exact scope/count projection',lambda:review_count_view(rv,reviewref,scope['operative_binding_view'],selected,read,pin))
def part_mut(which=None,fn=None):
 docs=deepcopy([old,life,opening,successor,local,counted,res])
 if which is not None:fn(docs[which])
 return binding.exact_partition(*docs)
partition=accept('actual serialized complete successor exact historical partition',part_mut)
contexts=context_inventory(scope)
context_counts=accept('actual coverage global occurrence partition includes all opening2275',lambda:derive_counts(contexts,coverage,opening,ad,life))
qualified_counts=accept('actual root count-header qualification changes only declared metadata',lambda:finish.qualified_coverage_counts(q,coverage,qualified,contexts,opening,life,ad))
need(context_counts==qualified_counts,'context count helper disagreement')
for which,name,fn in[(1,'old completed proof altered',lambda j:j['completed_bindings'][0].__setitem__('hostile',True)),(3,'one pending binding dropped',lambda j:j['operative_pairs'].pop()),(3,'closed binding reopened',lambda j:j['operative_pairs'].append(j['completed_local_pairs'][-1])),(3,'historical order changed',lambda j:j['all_historical_pairs'].reverse()),(4,'local completion counter inflated',lambda j:j.__setitem__('new_completed_inputs',999)),(5,'independent review broad closure',lambda j:j.__setitem__('broad_parent_closures',1)),(6,'completed binding left as residual',lambda j:next(iter(j['residual_targets'].values()))['existing_bindings'].append({k:ad['completed_bindings'][0][k]for k in('commitment_id','facet_id')}))]:reject(name,lambda w=which,fn=fn:part_mut(w,fn))
for name,fn in [('missing global context',lambda j:j['rows'][0]['all_context_indices'].pop()),('duplicate global context',lambda j:j['rows'][0]['all_context_indices'].append(j['rows'][0]['all_context_indices'][0])),('closing-only coverage drops closed investigations',lambda j:j['rows'].__setitem__(slice(None),[r for r in j['rows']if (r['commitment_id'],r['facet_id'])not in{(x['commitment_id'],x['facet_id'])for x in ad['completed_bindings']}]))]:
 def bad(fn=fn):
  cc=deepcopy(coverage);fn(cc);return derive_counts(contexts,cc,opening,ad,life)
 reject(name,bad)
def bad_qualification():
 qq=deepcopy(q);qq['successor_pending_contexts']+=1;return finish.qualified_coverage_counts(qq,coverage,qualified,contexts,opening,life,ad)
reject('successor context counter inflated',bad_qualification)
if partition_only:
 need(con['status']=='PASS'and con['ledger_prefix_preserved']is True and con['all_context_prefixes_preserved']is True,'Conservation failed')
 out=dict(schema='Theory417IndependentActualSuccessorPartitionReview-v1',status='PASS-ACTUAL-PARTITION-PUBLIC-AND-OFFICIAL-REVIEWS-PENDING',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,actual_serialized_successor_exercised=True,partition=partition,context_counts=context_counts,checks=checks,root_contract=pin(D+'root/publication-contract-v1.json'),root_decisions=contract['root_publication_decisions'],root_conservation=pin(D+'root/continuity-conservation-v1.json'),serialized_successor=con['operative_view'],root_count_qualification=pin(D+'root/count-semantics-qualification-v1.json'),actual_public_validation_checked=False,actual_official_receipts_checked=False,substantive_research_effort=0,protected_paper_to_execution_effort=0)
 put(O+'actual-successor-partition-review-v1.json',out);print(json.dumps(dict(status=out['status'],partition=partition,context_counts=context_counts,checks=len(checks))));sys.exit(0)
# Actual append-only published service prefix and public count projection.
registry=read('atlas-deltas/theory417/checked-source-services-v1.json');oldreg=read('atlas-deltas/theory416/checked-source-services-v1.json');need(registry['services'][:len(oldreg['services'])]==oldreg['services'],'published service prefix differs');need(len(registry['services'])==len({r['id']for r in registry['services']}),'duplicate services')
publiccounts=accept('actual final public service/manual/library count contract',lambda:finish.public_review_counts(public,{r['id']for r in registry['services'][len(oldreg['services']):]},pub))
need(public['current_configuration']==pin('theory417-search-current-v1.json')and public['current_manual']==pin('theory417-search-manual-v1.md'),'public input pins differ')
need((R/'search-current.json').read_bytes()==(R/'theory417-search-current-v1.json').read_bytes()and(R/'search-manual.md').read_bytes()==(R/'theory417-search-manual-v1.md').read_bytes(),'alias differs')
need(public['all_selected_current_records_and_guards_equal']is True and public['selected_record_count']==len(read(selected['path'])['records'])==89,'primary current selected coverage')
need(public['historical_NPT_qualification']==pin(D+'root/historical-qualification-admission-v2.json')and len({r['record_id']for r in public['historical_NPT_queries']})==6,'actual historical normalization query coverage')
need({'positive','changed','partial','hostile'}<={r['case_class']for r in public['native_invocations']},'actual native cases omitted')
for row in public['manual_commands']+public['checked_invocations']+public['native_invocations']:check(row['output']);need(row['passed']is True,'public invocation failed')
# Inspect actual serialized responses in addition to the independent harness verdict.
def unwrap(j):return j['result']if j.get('schema')=='PolicyBoundSearchResult-v2'else j
def public_payload_checks():
 for row in public['native_invocations']:
  raw=read(row['output']['path']);need(raw['execution_route']=='Recorder415-Continuation416-PrincipalProduct417-live-current-policy'and raw['current_native_admission_checked_before_and_after']is True,'Actual live native route/authority differs')
  execution=unwrap(raw)['result'].get('result')
  if row['case_class']in('planning','inherited-planning'):
   need(execution is None and row['actual_checker_calls']==0,'Planning executed a mathematical checker');continue
  need(execution['checker_calls']==row['actual_checker_calls']and execution['status']==row['terminal_status'],'Native response projection differs')
  if row['case_class']in('positive','changed'):
   value=execution['result'];need(execution['status']=='constructed'and value['sort']=='OriginalProductPullback417'and len(value['cycle_coefficients'])==352 and not any(value['source_divisor_coefficients'][174:])and bool(value['rational_function']['exact_function']),'Actual full supported function/product witness absent')
  elif row['case_class']=='hostile':need(execution['status']=='no-certificate','Hostile native data accepted')
  elif row['name']=='native-callback-one':need(execution['status']=='budget-stop'and execution['checker_calls']==1 and execution['partial_constructions'],'Actual bounded partial construction absent')
  elif row['name']=='native-extended-useful-partial':need(execution['status']=='obstructed'and execution['result']['actual_function']['function']['cofactor_function_factors']and any(execution['result']['remaining_extended_coefficients']),'Actual extended function or original-support obstruction absent')
  else:raise ValueError('Unreviewed actual native case '+row['name'])
 quals={r['record_id']:r for r in read(public['historical_NPT_qualification']['path'])['qualifications']}
 for row in public['historical_NPT_queries']:
  check(row['output']);raw=read(row['output']['path']);match=unwrap(raw)['result']['reviewed_frontier']['matches'][0];qualified_row=match['record'];exact=quals[row['record_id']]
  need(match['id']==row['record_id']and match['exact_address']is True and qualified_row['current_receiver_qualification']==exact and qualified_row['statement']==exact['current_statement']and qualified_row['guards']==exact['current_guards'],'Actual historical normalized view differs')
  need(qualified_row['historical_statement'].startswith(exact['removed_historical_NPT_clause'])and qualified_row['statement'].endswith(exact['unrelated_statement_suffix_retained_exactly']),'Historical clause or unrelated suffix lost')
 invrow=public['selected_record_observation'];check(invrow['output']);inventory=read(invrow['output']['path'])
 sys.path.insert(0,str(R/'apoly'));from reviewed_frontier_qualified import canonical
 expected={r['id']:sha256(canonical(r)).hexdigest()for r in read(selected['path'])['records']}
 need({r['id']:r['record_sha256']for r in inventory['selected']}==expected and len(inventory['selected'])==len(expected),'Actual89 public selected record digests differ')
 need(inventory['selected_records']==selected and inventory['library_counts']==public['reviewed_library'],'Public inventory role/count differs')
 return dict(native=len(public['native_invocations']),historical_NPT=len(quals),selected_records=len(expected))
payload_counts=accept('actual final response payloads and all89 selected digests',public_payload_checks)
from native_admission_v4 import validate_native
capture=finish.load_capture();native=validate_native(contract);adoption=finish.load_adoption(read,pin)
runtime=read(adoption['roles']['runtime']['path']);native_review=read(adoption['roles']['native']['path'])
runtime_counts=accept('actual final native/service role and public count projection',lambda:finish.runtime_with_native_counts(runtime,native_review,public,capture,adoption))
assembly=read(roles['record_assembly']['path']);work_numbers=[g['number']for g in assembly['work_groups']];coordinates=read('theory417-coordinate-delta.json')
installed_counts=accept('actual final public configuration component identity and all count routes',lambda:finish.count_routing(contract,pub,capture,cfg,runtime_counts,native,len(read(selected['path'])['records']),len(registry['services']),work_numbers,coordinates['new_count']))
for p in(D+'root/official-closure-check-v1.json',D+'root/official-successor-check-v1.json'):
 j=read(p);need(j['status']=='PASS','official check failed');need(type(j['automatic_promotions'])is int and j['automatic_promotions']==0,'official authority boundary')
need(con['status']=='PASS'and con['ledger_prefix_preserved']is True and con['all_context_prefixes_preserved']is True,'conservation failed')
fullsuccessor=read('planning/after-theory417/scope-v1.json');need(fullsuccessor['successor_campaign']==418 and fullsuccessor['successor_opened']is False and fullsuccessor['goal_complete']is False,'unrequested successor/goal state')
official_close=read(D+'root/official-closure-check-v1.json');official_next=read(D+'root/official-successor-check-v1.json')
need(set(official_close['pending'])=={r['commitment_id']for r in fullsuccessor['questions']}and len(official_close['pending'])==official_next['pending']==partition['parents']and official_next['all_pending_in_scope']is True,'Official pending parents differ from actual successor')
summary=dict(schema='Theory417IndependentClosureSchemaReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,actual_serialized_successor_exercised=True,actual_official_successor_exercised=False,actual_official_successor_receipt_checked=True,actual_official_closure_receipt_checked=True,actual_campaign_closure_executed=False,all_original_pending_bindings_retained_except_exact_admitted_completions=True,completed_prefix_exactly_preserved=True,broad_parent_closures=0,new_whole_binding_closures=partition['new_whole_binding_closures'],partition=partition,context_counts=context_counts,positive_checks=sum(x['expectation']=='accept'for x in checks),hostile_checks=sum(x['expectation']=='reject'for x in checks),checks=put(O+'closure-schema-checks-v1.json',dict(schema='Theory417IndependentActualClosureChecks-v1',automatic_promotions=0,checks=checks)),audit_program=pin(O+'audit_actual_closure_v1.py'),root_contract=pin(D+'root/publication-contract-v1.json'),root_decisions=contract['root_publication_decisions'],selected_records=selected,root_local_completion=pin(D+'root/local-binding-completion-v1.json'),root_lifecycle=roles['local_debt_lifecycle'],root_residuals=roles['residual_decisions'],independent_binding_review=reviewref,root_count_qualification=pin(D+'root/count-semantics-qualification-v1.json'),serialized_successor=con['operative_view'],actual_public_validation=pin(D+'root/public-validation/review-v1.json'),official_closure=pin(D+'root/official-closure-check-v1.json'),official_successor=pin(D+'root/official-successor-check-v1.json'),current_publication=pin('theory417-scoped-math-publication-v1.json'),installed_helpers=[pin(D+'publication-engineering/'+x)for x in('finish_campaign_v7.py','whole_binding_closure_v1.py','review_count_view_v2.py','derive_context_counts_v1.py')],public_counts=publiccounts,mathematical_authority_expansion=False,remaining=['Root finish validate/closure/commit/actual-clean observation and final batch aggregate audit; this receipt does not close the goal.'],substantive_research_effort=0,protected_paper_to_execution_effort=0,effort_note='All publication schema, pointer, count, serialization and public receipt checks are administrative; no mathematical or paper-to-execution credit.')
summary.update(actual_public_response_counts=payload_counts,installed_public_counts=installed_counts,final_native_admission=contract['native_composition_admission'],final_public_configuration=pin('theory417-search-current-v1.json'),root_helper_adoption=pin(D+'root/publication-helper-adoption-v1.json'))
finish.checked_pin_tree(summary)
put(O+'closure-schema-review-v1.json',summary);print(json.dumps({k:summary[k]for k in('status','positive_checks','hostile_checks','partition','context_counts')}))
