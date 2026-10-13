"""No-write capture controls, including nonzero predecessor closure projection."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from types import SimpleNamespace
from unittest.mock import patch
import ast,gzip,importlib.util,json,sys,tempfile
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
spec=importlib.util.spec_from_file_location('exact_transition_test',HERE/'transition_exact_closure_v1.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
results=[]

def fixture():
 old=dict(commitment_id='p',facet_id='old')
 new=dict(commitment_id='p',facet_id='answered',literal_reference=dict(path='literal.json',bytes=1,sha256='a'*64,json_pointer='/rows/0'))
 view=dict(operative_pairs=[['p','live']],completed_local_pairs=[['p','old'],['p','answered']],all_historical_pairs=[['p','old'],['p','answered'],['p','live']])
 life=dict(completed_bindings=[old,new])
 scope=dict(questions=[dict(commitment_id='p')],actual_theory397_successor_freeze=dict(new_whole_binding_closures=1,operative_facets=1,operative_bindings=1,completed_local_bindings=2,active_context_occurrences=2,full_context_occurrences=4))
 coverage=dict(rows=[dict(new,facet_closed=True,broader_parent_closed=False,all_context_indices=[1]),dict(commitment_id='p',facet_id='live',facet_closed=False,broader_parent_closed=False,all_context_indices=[2,3])],active_contexts=3,completed_input_contexts=1,historical_contexts=4,source_actions=1,parents=1,facets=2,bindings=2,automatic_promotions=0)
 return scope,view,coverage,life

scope,view,coverage,life=fixture()
projection=m.operative_coverage(scope,view,coverage,life)
assert projection['rows']==[coverage['rows'][1]] and projection['active_contexts']==2 and projection['completed_input_contexts']==2
assert coverage['active_contexts']==3 and coverage['rows'][0]['facet_closed'] is True
results.append(dict(name='nonzero successor projection preserves original coverage and full pending row',status='PASS'))

def reject(name,mutate):
 values=list(fixture());mutate(*values)
 try:m.operative_coverage(*values)
 except (ValueError,KeyError,TypeError):results.append(dict(name=name,status='HOSTILE-REJECTED'))
 else:raise AssertionError(name)
reject('extra pending drop',lambda s,v,c,l:v.update(operative_pairs=[]))
reject('resurrect completed binding',lambda s,v,c,l:v['operative_pairs'].append(['p','answered']))
reject('current investigation omitted',lambda s,v,c,l:c['rows'].pop(0))
reject('unreviewed closure in coverage',lambda s,v,c,l:c['rows'][1].update(facet_closed=True))
reject('wrong active context count',lambda s,v,c,l:s['actual_theory397_successor_freeze'].update(active_context_occurrences=1))
reject('historical context count reduced',lambda s,v,c,l:c.update(historical_contexts=3))
reject('new completion not append suffix',lambda s,v,c,l:l['completed_bindings'].reverse())
for malformed in ('ab',{'a':1,'b':2}):
 try:m.pairs([malformed],'malformed',False)
 except ValueError:results.append(dict(name='malformed pair row '+type(malformed).__name__,status='HOSTILE-REJECTED'))
 else:raise AssertionError('malformed pair accepted')
outputs=m.engine(398)
assert len(outputs)==14
for path,raw in outputs.items():ast.parse(raw)
closure=outputs['campaign-code/theory398/closure-prep/finish_campaign_v7.py'].decode()
assert "closure_receipt_helper='campaign-code/theory398/closure-prep/closure_receipt_views_v1.py'"in closure
assert "exact_binding_closure_helper='campaign-code/theory398/closure-extension/whole_binding_closure_v1.py'"in closure
assert 'campaign-code/theory398/publication-engineering/closure_receipt_views_v1.py'not in closure
results.append(dict(name='fourteen successor engine roles and exact helper routing',status='PASS'))
# Execute the actual preflight gzip adapter with in-memory raw bytes, without loading its repository IO.
source=ast.parse((HERE/'preflight_v5.py').read_text());reader=next(n for n in source.body if isinstance(n,ast.FunctionDef)and n.name=='read_document')
blob=gzip.compress(json.dumps({'rows':[{'literal':'exact'}]}).encode());env=dict(json=json,gzip=gzip,raw_bytes=lambda p:blob)
exec(compile(ast.Module(body=[reader],type_ignores=[]),'<actual-candidate-gzip-reader>','exec'),env)
assert env['read_document']('literal.json.gz')=={'rows':[{'literal':'exact'}]}
results.append(dict(name='actual preflight reader decompresses frozen literal gzip from planned IO',status='PASS'))
# Configure the real capture callback with source verification mocked only for absent root installation.
with patch.object(m,'check_dependencies',return_value=None):current=m.configured_base()
with tempfile.TemporaryDirectory()as tmp:
 root=Path(tmp)
 for name,content in [('discovery-frontier/commitments-v1.jsonl','{}\n'),('search-current.json','{}\n'),('frozen-search.json','{}\n'),('search-manual.md','fixture\n'),('frozen-manual.md','fixture\n')]:
  p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(content)
 def pin(path):
  raw=(root/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
 def ref(path):return dict(path=path,bytes=7,sha256='f'*64)
 roles=dict(successor_portfolio=ref('portfolio.json'),local_debt_lifecycle=ref('life.json'),selected_records=ref('selected-records-v17.json'))
 pointer=dict(active_campaign=397,active_campaign_status='actual-clean-closed',next_campaign_opened=False,pending_discussion_supplements=[],goal_complete=False,enclosing_goal_still_active=True,requested_campaign_count=4,authorized_campaigns=[395,396,397,398],goal_scope_achieved=False,commitment_scope=ref('scope.json'),root_input_versions=ref('roles.json'),current_receiver_coverage=ref('coverage.json'),actual_clean_closure=ref('actual.json'),frontier_manifest=ref('frontier.json'),operational_search=ref('frozen-search.json'),current_manual=ref('frozen-manual.md'),checked_source_services=ref('services.json'),active_publication=ref('publication.json'))
 final=dict(status='PASS',campaign=397,successor_campaign=398,clean_tree=True,head='a'*40,upstream_head='a'*40,remote_head='a'*40,actual_clean_receipt_verified=True,complete_successor_verified=True,documentary_receipt_committed=True,baseline_is_ancestor=True,synthesis_is_ancestor=True,automatic_promotions=0)
 scope,view,coverage,life=fixture();ledger=pin('discovery-frontier/commitments-v1.jsonl')
 scope.update(operative_binding_view=ref('view.json'),complete_current_inputs=dict(root_input_versions=pointer['root_input_versions'],portfolio=roles['successor_portfolio']),opening_event_count=1,opening_prefix={k:ledger[k]for k in('bytes','sha256')})
 values={'research-frontier-current.json':pointer,'scope.json':scope,'roles.json':dict(inputs=roles),'portfolio.json':dict(root_adjudicated=True,root_adoption_required=False,source_followups=ref('sources.json'),tests=[dict(id='t',ordinal=1,consumes_record_ids=['r'])],complete_consumption_mapping=[dict(record_id='r',successor_test_ordinals=[1])]),'sources.json':dict(source_actions=[dict(id='literal')],additional_source_followups=[dict(id='new')]),'coverage.json':coverage,'view.json':view,'life.json':life,'selected-records-v17.json':dict(records=[dict(id='r')]),'theory397-work-evidence-manifest-v1.json':dict(works=[dict(path='work-987.md')]),'services.json':dict(services=[dict(id='s')])}
 (root/'theory397-work-evidence-manifest-v1.json').write_text(json.dumps(values['theory397-work-evidence-manifest-v1.json']))
 saved={}
 def store(path,raw):
  assert path not in saved;saved[path]=raw;return dict(path='fixture-engineering/'+path,bytes=len(raw),sha256=sha256(raw).hexdigest())
 dependencies=dict(closure_implementation=m.expected_destination(m.role('closure')),exact_binding_closure_helper=m.manifest['exact_closure_helper'],closure_receipt_helper=m.manifest['receipt_helper'])
 with patch.object(current,'ROOT',root),patch.object(current,'pin',pin),patch.object(current,'read',side_effect=lambda r:values[r['path']if isinstance(r,dict)else r]),patch.object(current,'git',side_effect=lambda *a:''if a[0]=='status'else'a'*40),patch.object(current,'predecessor_verifier',return_value=m.expected_destination(m.role('closure'))['path']),patch.object(current.subprocess,'run',return_value=SimpleNamespace(stdout=json.dumps(final))),patch.object(current,'store',side_effect=store),patch.object(current,'execution_dependencies',return_value=dependencies):
  result=current.capture(398)
 assert result['status']=='ADVISORY-CAPTURED-NOT-OPENED'
 captured=json.loads(saved['staging-v1/theory398/campaign-code/theory398/prep/predecessor-capture-v1.json'])
 projected=json.loads(saved['captures-v1/theory398/operative-receiver-coverage-v1.json'])
 manifest=json.loads(saved['captures-v1/theory398/capture-manifest-v1.json'])
 assert len(manifest['outputs'])==15 and captured['counts']['bindings']==1 and captured['counts']['completed_inputs']==2 and captured['counts']['inherited_clauses']==1
 assert captured['inputs']['current_coverage']==captured['successor_coverage_projection'] and captured['opening_investigation_coverage']==ref('coverage.json')
 assert projected['rows']==[coverage['rows'][1]] and projected['opening_investigation_coverage']==ref('coverage.json')
 assert captured['actual_predecessor_execution_dependencies']==manifest['actual_predecessor_execution_dependencies']==dependencies
 results.append(dict(name='actual capture callback keeps full-coverage provenance and routes exact pending projection with dynamic closing counts',status='PASS',engine_files=14,captured_files=15,opening_investigations=2,successor_bindings=1,completed_inputs=2))
receipt=dict(schema='Theory397ExactClosureTransitionControls-v1',status='PASS',automatic_promotions=0,actual_campaign_opened=False,authoritative_writes_performed=False,controls=results)
(HERE/'transition-controls-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(dict(status='PASS',controls=len(results))))
