import json,gzip,hashlib,collections
from pathlib import Path
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent;D='campaign-code/theory388/root/'
cache={};pins={};fail=[];checks=[];refs=0;pointers=0

def read(p):
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b)if p.endswith('.gz')else b)
 return cache[p]
def pin(p):
 if p not in pins:
  b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
 return pins[p]
def pointer(x,p):
 for t in p.split('/')[1:]:
  t=t.replace('~1','/').replace('~0','~');x=x[int(t)]if isinstance(x,list)else x[t]
 return x
def ck(n,v):
 checks.append(dict(check=n,passed=bool(v)))
 if not v:fail.append(dict(check=n))
def walk(x,where):
 global refs,pointers
 if isinstance(x,dict):
  try:
   if {'path','sha256','bytes'}<=x.keys():
    refs+=1;assert all(pin(x['path'])[k]==x[k]for k in ['sha256','bytes'])
   if 'manifest'in x and 'json_pointer'in x:
    pointers+=1;pointer(read(x['manifest']['path']),x['json_pointer'])
  except Exception as e:fail.append(dict(where=where,error=repr(e)))
  for k,v in x.items():walk(v,where+'/'+k)
 elif isinstance(x,list):
  for i,v in enumerate(x):walk(v,where+'/'+str(i))
role=read(D+'input-versions-v1.json');inputs=role['inputs'];ck('exact seven current role keys',set(inputs)=={'selected_records','residual_decisions','residual_handoff','local_debt_lifecycle','reviewed_mathematics','record_assembly','successor_portfolio'})
for k,v in inputs.items():ck('current pinned role '+k,pin(v['path'])==v)
S=read(inputs['selected_records']['path'])['records'];F=read(inputs['reviewed_mathematics']['path']);A=read(inputs['record_assembly']['path']);P=read(inputs['successor_portfolio']['path']);C=read(D+'complete-receiver-coverage-v1.json');T=read(D+'coverage-field-precedence-v1.json');Q=read(D+'reviewed-record-receiver-qualifications-v3.json');SUP=read('campaign-code/theory388/continuity-review/complete-binding-supplement-v3.json.gz')['rows'];old=read(D+'selected-records-input-v1.json')['records']
ck('selected v2 consistent across current freeze/coverage/precedence/qualification/successor',all(v==inputs['selected_records']for v in [F['selected'],C['current_selected'],T['current_selected'],Q['current_selection'],P['root_current_selection']]))
ck('source classification v2 does not change mathematical clauses',all({k:v for k,v in a.items()if k not in ['source_action_results','evidence']}=={k:v for k,v in b.items()if k not in ['source_action_results','evidence']}for a,b in zip(S,old)))
ck('coverage and precedence pins agree',T['current_binding_coverage']==pin(D+'complete-receiver-coverage-v1.json')==A['source_context']['current_receiver_coverage']==P['root_complete_receiver_coverage'])
ck('62 records assigned once to11 coherent workgroups',len(A['work_groups'])==11 and collections.Counter(v for g in A['work_groups']for v in g['record_ids'])==collections.Counter(r['id']for r in S))
ck('62 family assignments',set(A['families'])=={r['id']for r in S})
ck('2290 root current rows preserve exact prospective question and completion labels',len(C['rows'])==2290 and all((r['commitment_id'],r['facet_id'],r['original_question'],r['original_completion_test'],r['all_context_indices'])==(s['commitment_id'],s['facet_id'],s['literal_original_question'],s['literal_completion_test'],s['all_historical_context_indices'])for r,s in zip(C['rows'],SUP)))
ck('root retains original targets and no execution/closure promotion',all(r['original_literal_guard_executed']is False and r['independent_experiment_per_binding']is False and r['facet_closed']is False and r['broader_parent_closed']is False for r in C['rows']))
ck('successor includes57 inherited and2 new tests, not executed',len(P['tests'])==59 and P['counts']['inherited_tests_covered']==57 and P['counts']['new_discovery_tests']==2 and 'NOT-EXECUTED'in P['execution_status'])
ck('complete successor constants preserved',all(P['counts'][k]==v for k,v in {'parents':63,'facets':556,'live_bindings':2290,'literal_source_actions':46,'historical_contexts':5307,'completed_whole_inputs':94,'root_admitted_inputs_consumed':62}.items()))
classes=collections.Counter(a['source_association_class']for r in S for a in r['source_action_results']);ck('all116 source links retain exact four-way distinction',classes=={'receiver-local-mechanism-execution':31,'receiver-local-source-guard-investigation':30,'independently-derived-adjacent-mathematics':18,'campaign-context-only':37})
ck('37 contextual links have no actual application field',all('actual_changed_application'not in a and a['source_context_only']is True and a['receiver_local_source_mechanism_execution']is False for r in S for a in r['source_action_results']if a['source_association_class']=='campaign-context-only'))
for path in [D+'input-versions-v1.json',D+'coverage-field-precedence-v1.json',D+'complete-receiver-coverage-v1.json',D+'reviewed-record-receiver-qualifications-v3.json']+[v['path']for v in inputs.values()]:walk(read(path),path)
report=dict(schema='Theory388IndependentCurrentRoleAudit-v1',root_adjudicated=False,automatic_promotions=0,status='PASS'if not fail else'FAIL',checks=checks,failures=fail,role_map=pin(D+'input-versions-v1.json'),current_precedence=pin(D+'coverage-field-precedence-v1.json'),current_coverage=pin(D+'complete-receiver-coverage-v1.json'),manifest_occurrences_checked=refs,unique_files_hashed=len(pins),json_pointers_resolved=pointers,authority_boundary='Integration/reference consistency; all mathematical assertions remain at their specific independent-review authority. No current configuration activation, commitment checker, final clean state or git push is certified by this receipt.')
(O/'current-role-audit-v1.json').write_text(json.dumps(report,indent=2)+'\n');print(json.dumps({k:report[k]for k in ['status','failures','manifest_occurrences_checked','unique_files_hashed','json_pointers_resolved']},indent=2))
