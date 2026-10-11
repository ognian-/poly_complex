from sage.all import *
import json, pathlib, importlib.util, copy
P=pathlib.Path(__file__).parent;G=P.parent/'geometry'
spec=importlib.util.spec_from_file_location('cm11',G/'cm11_tate_weights_v2.py')
m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
checked=[]
for name in ('positive','changed','non-tate'):
 d=json.loads((G/f'cm11-{name}-input-v1.json').read_text())
 got=m.check(d);expected=json.loads((G/f'cm11-{name}-output-v2.json').read_text())
 assert got==expected;checked.append(name)
d=json.loads((G/'cm11-positive-input-v1.json').read_text())
for prime in (23,67):
 for copies in (1,3,8):
  for ex in ([copies]*10,[0]*10,[copies,0,0,0,0,0,0,0,0,copies]):
   inp=copy.deepcopy(d);inp.update(prime=prime,copies=copies,exponents=ex)
   got=m.check(inp);assert got['pair_condition'] and got['exact_frobenius_weight_p_power']
   assert not got['finite_extensions_add_Tate_weights'];checked.append({'prime':prime,'copies':copies,'exponents':ex})
hostiles=[]
for change in ({'prime':11},{'prime':True},{'copies':9},{'copies':True},{'exponents':[True]*10},{'exponents':[1]+[0]*9},{'exponents':[2]*10}):
 inp=copy.deepcopy(d);inp.update(change)
 try:m.check(inp)
 except ValueError as e:hostiles.append({'changed':change,'reason':str(e)})
 else:raise AssertionError(change)
data={'status':'PASS','positive_and_changed_checks':len(checked),'stored_v2_outputs_reproduced':['positive','changed','non-tate'],'hostiles':hostiles,'all_power_written_proof_separate':True,'automatic_promotions':0}
(P/'cm11-service-review-v1.json').write_text(json.dumps(data,indent=2)+'\n')
print(json.dumps({'status':'PASS','positive_checks':len(checked),'hostiles':len(hostiles)}))
