"""Fresh changed M7 episodes using unchanged, pinned parser definitions only."""
from support_v1 import *
from fractions import Fraction as Q
import ast
SOURCE='campaign-code/theory371/integral-history/check_budgeted_signed_AST_v2.py'
def load():
 tree=ast.parse(core.read_pin(pin(SOURCE)),filename=SOURCE);kept=[]
 for node in tree.body:
  if isinstance(node,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='base'for t in node.targets):break
  kept.append(node)
 # Exact original prefix; excludes all historical test/output code. Source remains unchanged.
 env={'__file__':str(R/SOURCE),'__name__':'_frozen_m7_definitions'};exec(compile(ast.Module(body=kept,type_ignores=[]),SOURCE,'exec'),env);return env

def freeze():
 env=load();tag=env['TAG'];dg=env['digest'];packets=[]
 for index in (2,43):
  node=dict(op='signed_conjugations',domain=tag,codomain=tag,source_digest=dg,operator_kind='signed_operator',indices=[index],weights=['1'])
  packets.append(dict(schema='Theory371BudgetedM7AST-v1',source_digest=dg,budget=dict(complex_multiply=735,complex_add=588),root='action',nodes=dict(action=node)))
 a=[[str(Q((i+1)*(j+1),23))for j in range(7)]for i in range(7)]
 changed=[[str(Q(((i+4)*(j+4))%19,29))for j in range(7)]for i in range(7)]
 save('m7/prospective-suite-v1.json',dict(schema='Theory402FreshSignedM7Episodes-v1',source=pin(SOURCE),operator_source=pin('campaign-code/theory369/review/integral/twirl/exact-operators-and-twirls-v1.json'),packets=packets,initial_matrix=a,heldout_matrix=changed,policies=['forward','reverse'],checker_budget=2,primitive_budget=dict(complex_multiply=1470,complex_add=1176),target='Image under literal signed operator index43; selection policies do not read target or results.',mathematical_family='actual signed induced M7 carrier',heldout_scope='New exact rational matrix, known mathematical carrier; not independent lineage or unseen theorem.',automatic_promotions=0,before_execution=True))
 print('FROZEN M7',flush=True)
def run():
 f=read('m7/prospective-suite-v1.json');[core.read_pin(f[k])for k in ('source','operator_source')];env=load();parse=env['parse'];evaluate=env['evaluate'];Reject=env['Reject'];u=env['U'][43]
 def mm(a,b):return [[sum(a[i][k]*b[k][j]for k in range(7))for j in range(7)]for i in range(7)]
 traces=[]
 for kind in('initial_matrix','heldout_matrix'):
  a=[list(map(Q,row))for row in f[kind]];target=mm(mm(u,a),list(map(list,zip(*u))))
  for policy in f['policies']:
   outputs=[];cost=dict(complex_multiply=0,complex_add=0);first=None
   for j,packet in enumerate(f['packets']if policy=='forward'else list(reversed(f['packets'])),1):
    parsed,pred=parse(packet);out,actual=evaluate(packet,a);need(pred==actual,'Measured primitive budget');cost={k:cost[k]+actual[k]for k in cost};need(all(cost[k]<=f['primitive_budget'][k]for k in cost),'Shared budget');matched=out==target
    if matched and first is None:first=j
    need(sum(out[i][i]for i in range(7))==sum(a[i][i]for i in range(7)),'Normalized trace')
    outputs.append(dict(operator=packet['nodes']['action']['indices'][0],actual_primitive_cost=actual,target_matched=matched,output=[[str(x)for x in r]for r in out]))
   need(first is not None,'Target action missing');traces.append(dict(kind=kind,policy=policy,actual_checker_calls=2,allocated_checker_budget=2,actual_primitive_cost=cost,allocated_primitive_budget=f['primitive_budget'],first_useful_call=first,outputs=outputs))
 hostiles=[]
 edits=[('unknown',lambda p:p['nodes']['action'].update(op='native_cycle')),('extra-field',lambda p:p['nodes']['action'].update(guess=True)),('boolean-index',lambda p:p['nodes']['action'].update(indices=[True])),('wrong-field',lambda p:p['nodes']['action'].update(domain='integral-chain')),('budget-mul',lambda p:p['budget'].update(complex_multiply=734)),('budget-add',lambda p:p['budget'].update(complex_add=587)),('cycle',lambda p:p['nodes'].update(action=dict(op='compose',domain=env['TAG'],codomain=env['TAG'],first='action',second='action')))]
 for label,edit in edits:
  p=copy.deepcopy(f['packets'][0]);edit(p)
  try:parse(p)
  except Reject as e:hostiles.append(dict(kind=label,reason=str(e),checker_calls=0,primitive_evaluation_calls=0))
  else:raise ValueError('Hostile accepted')
 save('m7/results-v1.json',dict(schema='Theory402ChangedSignedM7Runtime-v1',status='PASS',freeze=pin(D/'m7/prospective-suite-v1.json'),traces=traces,hostile_controls=hostiles,equal_checker_and_measured_primitive_budget=True,executed_family_count=1,training_effective_sample_size=0,gain_claim=False,scope='Two actions on the same signed M7 carrier; fixed order trivially changes first target hit but both use equal2 checker calls and1470/1176 measured primitives. No learned or cross-lineage gain.',automatic_promotions=0))
 print('PASS M7 changed episodes',len(traces),'hostiles',len(hostiles),flush=True)
if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
