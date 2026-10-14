"""Changed-dependency regressions; no publication or mathematical replay."""
from pathlib import Path
from hashlib import sha256
import ast,copy,json,sys,tokenize,unittest,tempfile
from unittest.mock import patch
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'campaign-code/theory408/publication-prep'),str(Path(__file__).resolve().parent)]
import inherited_logic_v1 as logic
import preflight_v1 as preflight
import compact_questions_v1 as compact
from finish_campaign_v1 import final_state_assertions,independent_review_path
import finish_campaign_v1 as finish
from json_command_output_v1 import parse_stream
import assemble_authorized_inputs_v1 as assembler
import publication_io_v1 as publication_io
import input_versions_v1 as input_versions
import prepare_baseline_advisory_v1 as baseline_advisory

class Engineering(unittest.TestCase):
 def test_flattened_all_roles_compile_and_digest_reject(self):
  self.assertEqual(len(logic.SOURCES),24)
  for role in logic.SOURCES:
   text=logic.source_for(role);compile(text,role,'exec')
   self.assertNotIn('_module.execute',text)
  ref=next(iter(logic.SOURCES.values()))
  with self.assertRaises(ValueError):logic.raw(dict(ref,sha256='0'*64))
 def test_actual_three_fstring_sites_execute_current_namespace(self):
  records=logic.source_for('publication-prep/assemble_records_v1.py')
  nodes=[n for n in ast.walk(ast.parse(records)) if isinstance(n,ast.JoinedStr)]
  evaluated=[]
  for n in nodes:
   segment=ast.get_source_segment(records,n)
   if segment.startswith("f'evidence/"):
    evaluated.append(eval(compile(ast.Expression(n),'test','eval'),dict(n=42274)))
   if 'root-adjudicated mathematical phase' in segment:
    evaluated.append(eval(compile(ast.Expression(n),'test','eval'),dict(n=42274,title='fixture')))
  self.assertIn('evidence/Theory408-work-42274-v1.json',evaluated)
  self.assertTrue(any('Theory408 root-adjudicated mathematical phase.' in value for value in evaluated))
  publish=logic.source_for('publication-prep/publish_scoped_math_v1.py')
  node=next(n for n in ast.walk(ast.parse(publish)) if isinstance(n,ast.JoinedStr) and 'publishes' in ast.get_source_segment(publish,n))
  value=eval(compile(ast.Expression(node),'test','eval'),dict(records=[1,2],services=[1,2,3],previous_services=[1],capture=dict(native_rules=427,native_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440)))
  self.assertTrue(value.startswith('Theory408 publishes 2 root-adjudicated scoped records and 2 new'))
 def test_token_boundaries_and_real_current_tokenizer(self):
  text='number=407\nname="Theory407 theory406 t408 abc405x 407"\nf=f"Theory407 publishes {407}; hash a405b"\n'
  actual=logic.advance(text)
  namespace={};exec(actual,namespace)
  self.assertEqual(namespace['number'],408)
  self.assertEqual(namespace['name'],'Theory408 theory407 t409 abc405x 408')
  self.assertEqual(namespace['f'],'Theory408 publishes 408; hash a405b')
  self.assertEqual(logic.advance_token('a405b'+'0'*60),'a405b'+'0'*60)
 def test_opening_root_path_no_compatibility_alias(self):
  self.assertIn('campaign-code/theory408/root/execution-scope-v1.json',preflight.REQUIRED)
  self.assertNotIn('campaign-code/theory408/execution-scope-v1.json',preflight.REQUIRED)
  support=logic.source_for('publication-engineering/prepare_support_advisory_v1.py')
  self.assertIn("default=D+'root/execution-scope-v1.json'",support)
 def test_literal_source_role_retained_without_copy(self):
  text=logic.source_for('publication-engineering/prepare_support_advisory_v1.py')
  self.assertIn("source_obligations=prior['source_followups']",text)
  self.assertNotIn("source_obligations=pin(D+'opening-continuity/source-obligations-v1.json')",text)
 def test_actual_blind_override_import_and_cli_order(self):
  path='campaign-code/theory408/blind-halo/advisory-packet-v1.json'
  ref=dict(path=path,bytes=3,sha256='0'*64)
  packet=dict(schema='Theory408BlindHaloRootAdjudication-v1',adjudicated_by='root',automatic_promotions=0,packet=ref)
  oldread,oldpin=preflight.read,preflight.pin
  preflight.read=lambda _:packet;preflight.pin=lambda _:ref
  try:
   self.assertEqual(preflight.blind_packet_path(),path)
   packet['schema']='Theory407BlindHaloRootAdjudication-v1'
   with self.assertRaises(Exception):preflight.blind_packet_path()
  finally:preflight.read,preflight.pin=oldread,oldpin
  text=logic.source_for('publication-prep/preflight_v1.py')
  self.assertEqual(text.count('def blind_packet_path('),1)
  self.assertLess(text.index('def blind_packet_path('),text.index("if __name__"))
 def test_explicit_independent_positive_version_routing(self):
  ref=dict(path='campaign-code/theory408/review-continuity/local-binding-review-v7.json',bytes=10,sha256='0'*64)
  decision=dict(path='campaign-code/theory408/root/publication-decisions-v3.json',bytes=1,sha256='1'*64)
  old=(finish.read,finish.pin,finish.checked_pin_tree)
  finish.read=lambda _:dict(local_binding_independent_review=ref)
  finish.pin=lambda _:ref
  finish.checked_pin_tree=lambda _:None
  try:
   self.assertEqual(independent_review_path(dict(root_publication_decisions=decision)),ref['path'])
   ref['path']='campaign-code/theory407/review-continuity/local-binding-review-v7.json'
   with self.assertRaises(Exception):independent_review_path(dict(root_publication_decisions=decision))
  finally:finish.read,finish.pin,finish.checked_pin_tree=old
 def test_zero_one_and_ambiguous_current_context_addenda(self):
  historical=[dict(commitment_id='p',facet_id='a',occurrence_index=0),dict(commitment_id='q',facet_id='b',occurrence_index=0)]
  scope=dict(complete_inputs=dict(historical_contexts=dict(path='fixture-history.json')),question_addenda=[])
  questions=[dict(commitment_id='p',current_facet_receiver_interpretations=[dict(facet_id='a')]),dict(commitment_id='q',current_facet_receiver_interpretations=[dict(facet_id='b')])]
  current=dict(path='fixture-current.json',bytes=1,sha256='0'*64)
  second=dict(path='fixture-second.json',bytes=1,sha256='1'*64)
  addon=dict(campaign=408,rows=[dict(commitment_id='p',additions=dict(root_theory408_discussion_contexts=[dict(facet_id='c')]))])
  oldpin,oldresolve=compact.pinned,compact.resolve_questions
  compact.pinned=lambda _:addon;compact.resolve_questions=lambda _:questions
  try:
   zero=compact.context_inventory(scope,lambda _:dict(contexts=historical))
   self.assertIsNone(zero['discussion_context_addendum']);self.assertEqual(zero['contexts'],historical)
   scope['question_addenda']=[current];questions[0]['root_theory408_discussion_contexts']=[dict(facet_id='c')]
   one=compact.context_inventory(scope,lambda _:dict(contexts=historical))
   self.assertEqual(one['discussion_context_addendum'],current);self.assertEqual(one['contexts'][:2],historical)
   self.assertEqual(one['contexts'][2]['occurrence_index'],2)
   scope['question_addenda'].append(second)
   with self.assertRaisesRegex(Exception,'At most one'):compact.context_inventory(scope,lambda _:dict(contexts=historical))
  finally:compact.pinned,compact.resolve_questions=oldpin,oldresolve
 def test_actual_predecessor_all_contexts_preserved_without_new_addendum(self):
  scope=json.loads((ROOT/'planning/after-theory407/scope-v1.json').read_bytes())
  view=compact.context_inventory(scope)
  self.assertIsNone(view['discussion_context_addendum'])
  self.assertEqual(len(view['contexts']),5353)
  expected=json.loads((ROOT/'campaign-code/theory404/root/complete-opening-context-inventory-v1.json').read_bytes())['contexts']
  self.assertEqual(view['contexts'],expected)
 def test_final_actual_state_is_not_goal_completion(self):
  row=dict(campaign=408,successor_campaign=409,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0,**{k:True for k in ('clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor')})
  self.assertTrue(final_state_assertions(row)['eligible_for_tool_goal_completion'])
  self.assertFalse(final_state_assertions(row)['goal_complete'])
  for k,v in [('campaign',407),('successor_campaign',408),('remote_head','b'*40),('clean_tree',False)]:
   with self.assertRaises(ValueError):final_state_assertions(dict(row,**{k:v}))
 def test_full_output_json_stream_preserves_both_values(self):
  self.assertEqual(parse_stream('{"status":"PASS"}\n {"applied":false}\n'),[dict(status='PASS'),dict(applied=False)])
  with self.assertRaises(json.JSONDecodeError):parse_stream('{"status":"PASS"}\nnot-json')
 def test_complete407_inventory_counts_are_inputs_not_closures(self):
  scope=json.loads((ROOT/'planning/after-theory407/scope-v1.json').read_bytes())
  view=compact.pinned(scope['operative_binding_view'])
  pending={tuple(p) for p in view['operative_pairs']}
  completed={tuple(p) for p in view['completed_local_pairs']}
  self.assertEqual((len(pending),len(completed)),(2299,131));self.assertFalse(pending&completed)
  portfolio=compact.pinned(scope['complete_current_inputs']['portfolio'])
  self.assertEqual(len(portfolio['tests']),89)
  self.assertEqual([t['ordinal'] for t in portfolio['tests']],list(range(1,90)))
  self.assertEqual(len({t['id'] for t in portfolio['tests']}),89)
 def test_no_recursive_adapter_dependency_execution(self):
  for role in logic.SOURCES:
   text=logic.source_for(role)
   self.assertNotIn('inherited_logic_',text)
   self.assertNotIn('effective-theory',text)
  with self.assertRaisesRegex(ValueError,'Unknown implementation role'):logic.source_for('publication-prep/nonexistent.py')
  with self.assertRaisesRegex(ValueError,'role/path mismatch'):
   logic.execute('publication-prep/compact_questions_v1.py',{'__file__':str(ROOT/'campaign-code/theory407/publication-prep/compact_questions_v1.py')})
 def test_reviewed_campaign_numeric_sites_are_not_math_constants(self):
  spec=json.loads(logic.raw(logic.MANIFEST))
  self.assertEqual(len(spec['numeric_campaign_sites']),18)
  for row in spec['numeric_campaign_sites']:
   self.assertEqual(int(row['new']),int(row['old'])+1)
   self.assertTrue(any(word in row['code'] for word in ('campaign','CAMPAIGN','PREVIOUS','Future discussion annotation')),row)
 def test_versioned_assembler_roles_and_unsafe_paths_fail_closed(self):
  for selection in ['campaign-code/theory407/root/selected-records-input-v1.json',
                    'campaign-code/theory408/root/selected-records-input-v0.json',
                    'campaign-code/theory408/root/selected-records-input-latest.json']:
   with self.assertRaises(ValueError):assembler.Plan(selection_path=selection)
  for decisions in ['campaign-code/theory407/root/publication-decisions-v1.json',
                    'campaign-code/theory408/root/publication-decisions-latest.json']:
   with self.assertRaises(ValueError):assembler.Plan(decisions_path=decisions)
  plan=assembler.Plan(selection_path='campaign-code/theory408/root/selected-records-input-v12.json',decisions_path='campaign-code/theory408/root/publication-decisions-v7.json')
  for path in ['/etc/passwd','../outside.json','campaign-code//file.json']:
   with self.assertRaises(ValueError):plan.path(path)
  with self.assertRaisesRegex(ValueError,'root adjudication'):plan.apply()
  self.assertEqual(plan.outputs,{})
 def test_exact_role_map_rejects_schema_version_digest_and_boolean_promotion(self):
  with tempfile.TemporaryDirectory(dir=Path(__file__).resolve().parent) as directory:
   root=Path(directory);prefix=root/'campaign-code/theory408/root';prefix.mkdir(parents=True)
   inputs={}
   for role,stem in input_versions.ROLE_STEMS.items():
    path=prefix/(stem+'-v2.json');raw=json.dumps(dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0)).encode();path.write_bytes(raw)
    inputs[role]=dict(path=str(path.relative_to(root)),bytes=len(raw),sha256=sha256(raw).hexdigest())
   data=dict(schema='Theory408RootInputVersions-v1',root_adjudicated=True,automatic_promotions=0,inputs=inputs)
   self.assertEqual(input_versions.validate_role_map(data,root),data)
   for key,value in [('schema','Theory407RootInputVersions-v1'),('automatic_promotions',False),('root_adjudicated',False)]:
    with self.assertRaises(ValueError):input_versions.validate_role_map(dict(data,**{key:value}),root)
   for key,value in [('sha256','0'*64),('path','campaign-code/theory408/root/selected-records-input-v0.json')]:
    broken=copy.deepcopy(data);broken['inputs']['selected_records'][key]=value
    with self.assertRaises(ValueError):input_versions.validate_role_map(broken,root)
 def erratum_fixture(self):
  source=logic.source_for('publication-engineering/assemble_authorized_inputs_v2.py')
  function=next(n for n in ast.parse(source).body if isinstance(n,ast.FunctionDef) and n.name=='prepare_inputs')
  start=next(i for i,n in enumerate(function.body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='extra_path' for t in n.targets))
  stop=next(i for i,n in enumerate(function.body[start:],start) if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and ast.unparse(n.value.func)=='p.write')
  body=ast.Module(body=function.body[start:stop+1],type_ignores=[]);ast.fix_missing_locations(body)
  record=dict(id='fixture-historical-record',statement='Immutable fixture only.')
  ref=dict(path='fixture-historical-records.json',bytes=1,sha256='a'*64)
  item=dict(record_id=record['id'],root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,native_execution=False,evidence=[dict(path='fixture-review.json',bytes=1,sha256='b'*64)],historical_record_manifest=ref,historical_record_sha256=sha256(json.dumps(record,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()).hexdigest())
  admission=dict(schema='Theory408AdditionalHistoricalQualifications-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,qualifications=[item])
  class FixturePlan:
   def __init__(self):self.writes={};self.checked=[]
   def read(self,path):
    if path=='campaign-code/theory408/root/historical-qualification-admission-v1.json':return admission
    if path==ref['path']:return dict(records=[record])
    raise AssertionError('Unexpected fixture read: '+path)
   def check(self,reference):
    if reference['sha256']=='0'*64:raise ValueError('Changed evidence pin')
    self.checked.append(reference)
   def pin(self,path):return dict(path=path,bytes=1,sha256='c'*64)
   def write(self,path,value):self.writes[path]=copy.deepcopy(value)
  plan=FixturePlan();q=dict(qualifications=[dict(record_id='previous-qualification')])
  namespace=dict(p=plan,q=q,H='campaign-code/theory408/root/',authority=assembler.authority,need=assembler.need,sha256=sha256,json=json)
  return compile(body,'actual407-erratum-block','exec'),namespace,admission,plan
 def test_v2_erratum_retains_prefix_and_exact_old_record(self):
  code,namespace,admission,plan=self.erratum_fixture();prefix=copy.deepcopy(namespace['q']['qualifications'])
  exec(code,namespace)
  output=plan.writes['campaign-code/theory408/root/reviewed-record-receiver-qualifications-v1.json']
  self.assertEqual(output['qualifications'][:-1],prefix)
  self.assertEqual(output['qualifications'][-1],admission['qualifications'][0])
  self.assertEqual(len(plan.checked),2)
  self.assertEqual(output['additional_current_qualification_admission']['path'],'campaign-code/theory408/root/historical-qualification-admission-v1.json')
 def test_v2_erratum_rejects_duplicates_native_authority_hashes_and_pins(self):
  for mutate in [lambda a:a.update(root_adjudicated=False),lambda a:a.update(automatic_promotions=False),
                 lambda a:a['qualifications'][0].update(record_id='previous-qualification'),
                 lambda a:a['qualifications'][0].update(native_execution=True),
                 lambda a:a['qualifications'][0].update(historical_record_sha256='0'*64),
                 lambda a:a['qualifications'][0]['evidence'][0].update(sha256='0'*64),
                 lambda a:a.update(qualifications=[])]:
   code,namespace,admission,plan=self.erratum_fixture();mutate(admission)
   with self.assertRaises(ValueError):exec(code,namespace)
   self.assertEqual(plan.writes,{})
 def test_dry_run_ledger_checks_preserve_prefix_and_reject_cap_and_promotion(self):
  old=b'{"sequence":1,"automatic_promotions":0}\n'
  def event(**overrides):return (json.dumps(dict(sequence=2,automatic_promotions=0,**overrides))+'\n').encode()
  valid=old+event()
  with patch.object(publication_io,'ACTIVE',True),patch.object(publication_io,'raw_bytes',return_value=old),patch.object(publication_io,'LEDGER_CHANGE',None):
   publication_io.stage_ledger(old,valid);self.assertEqual(publication_io.LEDGER_CHANGE,(old,valid))
  invalid=[(old,b'changed\n'+event(),10000),(old,valid,len(valid)),(old,old+b'{"sequence":3,"automatic_promotions":0}\n',10000),(old,old+b'{"sequence":2,"automatic_promotions":false}\n',10000),(old,old+b'{"sequence":2,"automatic_promotions":0,"full_parent_closed":true}\n',10000)]
  for previous,new,cap in invalid:
   with patch.object(publication_io,'ACTIVE',True),patch.object(publication_io,'CAP',cap),patch.object(publication_io,'raw_bytes',return_value=previous),patch.object(publication_io,'LEDGER_CHANGE',None):
    with self.assertRaises(Exception):publication_io.stage_ledger(previous,new)
    self.assertIsNone(publication_io.LEDGER_CHANGE)
 def test_baseline_advisory_rejects_unsafe_paths_and_fabricated_clean_observation(self):
  for path in ['/etc/passwd','../poly-assist/sources/a.json','campaign-code//fake.json']:
   with self.assertRaises(ValueError):baseline_advisory.literal(path)
  with patch.object(baseline_advisory,'read',return_value=dict(repository_commit='a'*40,clean_at_initial_turn_inspection=False)):
   with self.assertRaisesRegex(ValueError,'clean observation'):baseline_advisory.proposal('a'*40,'goal','observation','pointer','scope')
 def test_final407_extension_retains_all24_quantified_guards(self):
  from verify_predecessor_v1 import verify
  report=verify()
  self.assertEqual((report['qualification_count'],report['services']),(24,233))
 def test_actual_assembler_copies_all24_from_captured_v2(self):
  text=logic.source_for('publication-engineering/assemble_authorized_inputs_v1.py')
  function=next(n for n in ast.parse(text).body if isinstance(n,ast.FunctionDef) and n.name=='prepare_inputs')
  start=next(i for i,n in enumerate(function.body) if isinstance(n,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='oldref'for t in n.targets))
  stop=next(i for i,n in enumerate(function.body[start:],start) if isinstance(n,ast.Expr) and isinstance(n.value,ast.Call) and ast.unparse(n.value.func)=='p.write')
  body=ast.Module(body=function.body[start:stop+1],type_ignores=[]);ast.fix_missing_locations(body)
  cfg=json.loads((ROOT/'theory407-search-current-v2.json').read_bytes());original=json.loads((ROOT/cfg['reviewed_frontier']['current_receiver_qualifications']['path']).read_bytes())
  class Plan:
   selected_path='campaign-code/theory408/root/selected-records-input-v1.json'
   def __init__(self):self.outputs={}
   def check(self,ref):self.assertion=logic.raw(ref)
   def read(self,path):return json.loads((ROOT/path).read_bytes())
   def math_ref(self):return {'path':'fixture-root-math.md','sha256':'a'*64,'bytes':3}
   def pin(self,path):return {'path':path,'sha256':'b'*64,'bytes':4}
   def write(self,path,value):self.outputs[path]=value
  plan=Plan();exec(compile(body,'actual408-inherited-qualification-block','exec'),dict(p=plan,previous_search=cfg,H='campaign-code/theory408/root/',need=assembler.need))
  out=plan.outputs['campaign-code/theory408/root/reviewed-record-receiver-qualifications-v1.json']
  self.assertEqual(out['qualifications'],original['qualifications']);self.assertEqual(out['previous_qualifications'],cfg['reviewed_frontier']['current_receiver_qualifications'])
 def test_final_closure_snapshot_and_extension_migration_is_explicit(self):
  source=logic.raw(logic.SOURCES['publication-engineering/finish_campaign_v1.py']).decode()
  current=logic.source_for('publication-engineering/finish_campaign_v1.py')
  self.assertEqual(source.count('theory407-search-current-v2.json'),6)
  self.assertEqual(source.count('theory407-search-manual-v2.md'),5)
  self.assertNotIn('theory408-search-current-v2.json',current)
  self.assertNotIn('theory408-search-manual-v2.md',current)
  self.assertIn("current_qualified_record_manifest=read('theory408-search-current-v1.json')['reviewed_frontier']['current_receiver_qualifications']['path']",current)
  self.assertIn("'current_search_deployment_repair','current_qualification_extension'",current)
  self.assertNotIn("current_qualification_extension='campaign-code/theory408",current)
if __name__=='__main__':unittest.main(verbosity=2)
