"""Changed-dependency regressions; no publication or mathematical replay."""
from pathlib import Path
from hashlib import sha256
import ast,copy,json,sys,tokenize,unittest
ROOT=Path(__file__).resolve().parents[3]
sys.path[:0]=[str(ROOT/'campaign-code/theory406/publication-prep'),str(Path(__file__).resolve().parent)]
import inherited_logic_v1 as logic
import preflight_v1 as preflight
import compact_questions_v1 as compact
from finish_campaign_v1 import final_state_assertions,independent_review_path
import finish_campaign_v1 as finish
from json_command_output_v1 import parse_stream

class Engineering(unittest.TestCase):
 def test_flattened_all_roles_compile_and_digest_reject(self):
  self.assertEqual(len(logic.SOURCES),23)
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
  self.assertIn('evidence/Theory406-work-42274-v1.json',evaluated)
  self.assertTrue(any('Theory406 root-adjudicated mathematical phase.' in value for value in evaluated))
  publish=logic.source_for('publication-prep/publish_scoped_math_v1.py')
  node=next(n for n in ast.walk(ast.parse(publish)) if isinstance(n,ast.JoinedStr) and 'publishes' in ast.get_source_segment(publish,n))
  value=eval(compile(ast.Expression(node),'test','eval'),dict(records=[1,2],services=[1,2,3],previous_services=[1],capture=dict(native_rules=427,native_interfaces=439,current_entrypoint_rule_union=430,current_entrypoint_interface_union=440)))
  self.assertTrue(value.startswith('Theory406 publishes 2 root-adjudicated scoped records and 2 new'))
 def test_token_boundaries_and_real_current_tokenizer(self):
  text='number=405\nname="Theory405 theory404 t406 abc404x 405"\nf=f"Theory405 publishes {405}; hash a404b"\n'
  actual=logic.advance(text)
  namespace={};exec(actual,namespace)
  self.assertEqual(namespace['number'],406)
  self.assertEqual(namespace['name'],'Theory406 theory405 t407 abc404x 406')
  self.assertEqual(namespace['f'],'Theory406 publishes 406; hash a404b')
  self.assertEqual(logic.advance_token('a404b'+'0'*60),'a404b'+'0'*60)
 def test_opening_root_path_no_compatibility_alias(self):
  self.assertIn('campaign-code/theory406/root/execution-scope-v1.json',preflight.REQUIRED)
  self.assertNotIn('campaign-code/theory406/execution-scope-v1.json',preflight.REQUIRED)
  support=logic.source_for('publication-engineering/prepare_support_advisory_v1.py')
  self.assertIn("default=D+'root/execution-scope-v1.json'",support)
 def test_literal_source_role_retained_without_copy(self):
  text=logic.source_for('publication-engineering/prepare_support_advisory_v1.py')
  self.assertIn("source_obligations=prior['source_followups']",text)
  self.assertNotIn("source_obligations=pin(D+'opening-continuity/source-obligations-v1.json')",text)
 def test_actual_blind_override_import_and_cli_order(self):
  path='campaign-code/theory406/blind-halo/advisory-packet-v1.json'
  ref=dict(path=path,bytes=3,sha256='0'*64)
  packet=dict(schema='Theory406BlindHaloRootAdjudication-v1',adjudicated_by='root',automatic_promotions=0,packet=ref)
  oldread,oldpin=preflight.read,preflight.pin
  preflight.read=lambda _:packet;preflight.pin=lambda _:ref
  try:
   self.assertEqual(preflight.blind_packet_path(),path)
   packet['schema']='Theory405BlindHaloRootAdjudication-v1'
   with self.assertRaises(Exception):preflight.blind_packet_path()
  finally:preflight.read,preflight.pin=oldread,oldpin
  text=logic.source_for('publication-prep/preflight_v1.py')
  self.assertEqual(text.count('def blind_packet_path('),1)
  self.assertLess(text.index('def blind_packet_path('),text.index("if __name__"))
 def test_explicit_independent_positive_version_routing(self):
  ref=dict(path='campaign-code/theory406/review-continuity/local-binding-review-v7.json',bytes=10,sha256='0'*64)
  decision=dict(path='campaign-code/theory406/root/publication-decisions-v3.json',bytes=1,sha256='1'*64)
  old=(finish.read,finish.pin,finish.checked_pin_tree)
  finish.read=lambda _:dict(local_binding_independent_review=ref)
  finish.pin=lambda _:ref
  finish.checked_pin_tree=lambda _:None
  try:
   self.assertEqual(independent_review_path(dict(root_publication_decisions=decision)),ref['path'])
   ref['path']='campaign-code/theory405/review-continuity/local-binding-review-v7.json'
   with self.assertRaises(Exception):independent_review_path(dict(root_publication_decisions=decision))
  finally:finish.read,finish.pin,finish.checked_pin_tree=old
 def test_zero_one_and_ambiguous_current_context_addenda(self):
  historical=[dict(commitment_id='p',facet_id='a',occurrence_index=0),dict(commitment_id='q',facet_id='b',occurrence_index=0)]
  scope=dict(complete_inputs=dict(historical_contexts=dict(path='fixture-history.json')),question_addenda=[])
  questions=[dict(commitment_id='p',current_facet_receiver_interpretations=[dict(facet_id='a')]),dict(commitment_id='q',current_facet_receiver_interpretations=[dict(facet_id='b')])]
  current=dict(path='fixture-current.json',bytes=1,sha256='0'*64)
  second=dict(path='fixture-second.json',bytes=1,sha256='1'*64)
  addon=dict(campaign=406,rows=[dict(commitment_id='p',additions=dict(root_theory406_discussion_contexts=[dict(facet_id='c')]))])
  oldpin,oldresolve=compact.pinned,compact.resolve_questions
  compact.pinned=lambda _:addon;compact.resolve_questions=lambda _:questions
  try:
   zero=compact.context_inventory(scope,lambda _:dict(contexts=historical))
   self.assertIsNone(zero['discussion_context_addendum']);self.assertEqual(zero['contexts'],historical)
   scope['question_addenda']=[current];questions[0]['root_theory406_discussion_contexts']=[dict(facet_id='c')]
   one=compact.context_inventory(scope,lambda _:dict(contexts=historical))
   self.assertEqual(one['discussion_context_addendum'],current);self.assertEqual(one['contexts'][:2],historical)
   self.assertEqual(one['contexts'][2]['occurrence_index'],2)
   scope['question_addenda'].append(second)
   with self.assertRaisesRegex(Exception,'At most one'):compact.context_inventory(scope,lambda _:dict(contexts=historical))
  finally:compact.pinned,compact.resolve_questions=oldpin,oldresolve
 def test_actual_predecessor_all_contexts_preserved_without_new_addendum(self):
  scope=json.loads((ROOT/'planning/after-theory405/scope-v1.json').read_bytes())
  view=compact.context_inventory(scope)
  self.assertIsNone(view['discussion_context_addendum'])
  self.assertEqual(len(view['contexts']),5353)
  expected=json.loads((ROOT/'campaign-code/theory404/root/complete-opening-context-inventory-v1.json').read_bytes())['contexts']
  self.assertEqual(view['contexts'],expected)
 def test_final_actual_state_is_not_goal_completion(self):
  row=dict(campaign=406,successor_campaign=407,head='a'*40,upstream_head='a'*40,remote_head='a'*40,automatic_promotions=0,**{k:True for k in ('clean_tree','actual_clean_receipt_verified','complete_successor_verified','documentary_receipt_committed','baseline_is_ancestor','synthesis_is_ancestor')})
  self.assertTrue(final_state_assertions(row)['eligible_for_tool_goal_completion'])
  self.assertFalse(final_state_assertions(row)['goal_complete'])
  for k,v in [('campaign',405),('successor_campaign',406),('remote_head','b'*40),('clean_tree',False)]:
   with self.assertRaises(ValueError):final_state_assertions(dict(row,**{k:v}))
 def test_full_output_json_stream_preserves_both_values(self):
  self.assertEqual(parse_stream('{"status":"PASS"}\n {"applied":false}\n'),[dict(status='PASS'),dict(applied=False)])
  with self.assertRaises(json.JSONDecodeError):parse_stream('{"status":"PASS"}\nnot-json')
if __name__=='__main__':unittest.main(verbosity=2)
