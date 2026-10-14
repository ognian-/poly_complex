from pathlib import Path
from hashlib import sha256
import ast,copy,gzip,json,os,sys,tempfile,unittest
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'campaign-code/theory411/publication-prep'))
from compact_questions_v1 import resolve_questions,current_contexts,context_inventory
source=Path(__file__).with_name('prepare_opening_scope_v1.py').read_text()
module=ast.parse(source)
names={'read','pin','checked','derive_inventory','validate_routing','apply_opening'}
ns=dict(Path=Path,sha256=sha256,json=json,gzip=gzip,R=R,PLANNED={},os=os,
        resolve_questions=resolve_questions,current_contexts=current_contexts,context_inventory=context_inventory)
exec(compile(ast.Module(body=[n for n in module.body if isinstance(n,ast.FunctionDef) and n.name in names],type_ignores=[]),'pure-opening-functions','exec'),ns)
class Opening(unittest.TestCase):
 @classmethod
 def setUpClass(cls):
  capture=json.loads((R/'campaign-code/theory411/publication-engineering/predecessor-input-pins-v1.json').read_bytes());roles=capture['roles']
  cls.scope=ns['checked'](roles['complete_successor']);cls.portfolio=ns['checked'](roles['successor_portfolio'])
  cls.quals=ns['checked'](roles['qualifications'])
  cls.docs={k:ns['checked'](cls.portfolio[k]) for k in ('source_followups','source_consumer_probes','new_discovery_handoff','complete_receiver_routing')}
  continuity=ns['checked'](roles['continuity_advisory'])
  cls.docs['complete_literal_variants']=ns['checked'](continuity['literal_variant_adjudications'])
 def test_actual_complete_inventory_without_fixed_counts(self):
  c=ns['derive_inventory'](self.scope,self.portfolio,self.quals,self.docs['source_followups'],self.docs['source_consumer_probes'],self.docs['new_discovery_handoff'],self.docs['complete_receiver_routing'],self.docs['complete_literal_variants'])
  self.assertEqual(c['tests'],len(self.portfolio['tests']));self.assertEqual(c['qualifications'],len(self.quals['qualifications']))
  self.assertEqual(c['source_consumer_pairs'],self.docs['source_consumer_probes']['current_consumer_pairs'])
  print(json.dumps({'actual_derived_inventory':c},sort_keys=True))
 def test_routing_cannot_drop_duplicate_or_bool_an_ordinal(self):
  tests=self.portfolio['tests'];routing={r:v['ordinal_list'] for r,v in self.scope['assignments'].items()}
  self.assertEqual(ns['validate_routing'](routing,tests),routing)
  role=next(iter(routing))
  for mutation in ('drop','duplicate','bool'):
   bad=copy.deepcopy(routing)
   if mutation=='drop':bad[role]=bad[role][1:]
   elif mutation=='duplicate':bad[role].append(bad[role][0])
   else:bad[role][0]=True
   with self.assertRaises(AssertionError):ns['validate_routing'](bad,tests)
 def test_exact_suffix_recovery_and_conflict_rejection(self):
  oldroot,oldplanned=ns['R'],ns['PLANNED']
  try:
   with tempfile.TemporaryDirectory(prefix='opening-fixture-') as td:
    root=Path(td);ns['R']=root;ns['PLANNED']={'campaign/root/receipt.json':b'{}\n'}
    (root/'ledger.jsonl').write_bytes(b'old\n')
    args=('ledger.jsonl',b'old\n',b'old\nnew\n',b'new\n',b'{"open":true}\n')
    ns['apply_opening'](*args);ns['apply_opening'](*args)
    self.assertEqual((root/'ledger.jsonl').read_bytes(),b'old\nnew\n')
    (root/'ledger.jsonl').write_bytes(b'changed\n')
    with self.assertRaises(AssertionError):ns['apply_opening'](*args)
  finally:ns['R']=oldroot;ns['PLANNED']=oldplanned
if __name__=='__main__':unittest.main()
