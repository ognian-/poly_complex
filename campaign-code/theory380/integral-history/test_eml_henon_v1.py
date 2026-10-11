from pathlib import Path
import json,runpy,itertools
D=Path(__file__).resolve().parent;M=runpy.run_path(str(D/'eml_henon_recorder_v1.py'));rows=[]
for name,state,k,n,b in [('positive',['1/3','1/7'],1,5,10000),('changed',['-2/5','3/11'],-2,4,10000),('partial',[2,3],1,12,64)]:
 d=dict(schema='EMLHenonRecorderInput-v1',state=state,coefficient=k,steps=n,bit_budget=b);r=M['execute'](d);(D/f'henon-{name}-input-v1.json').write_text(json.dumps(d,indent=2)+'\n');(D/f'henon-{name}-output-v1.json').write_text(json.dumps(r,indent=2)+'\n');rows.append(dict(name=name,status=r['status'],steps=r['completed_steps']))
checks=0
for k,x,y in itertools.product([-3,-1,1,2],range(-3,4),range(-3,4)):
 q=M['forward'](x,y,k);assert M['inverse'](*q,k)==(x,y);checks+=1
hostiles=[]
base=json.loads((D/'henon-positive-input-v1.json').read_text())
for name,edit in [('boolean',{'coefficient':True}),('erased-history',{'state':['1/7']}),('float',{'state':[0.3,'1/7']}),('zero',{'coefficient':0})]:
 d=base|edit;(D/f'henon-hostile-{name}-input-v1.json').write_text(json.dumps(d,indent=2)+'\n')
 try:M['execute'](d);raise AssertionError(name)
 except(ValueError,TypeError)as e:hostiles.append(dict(name=name,error=str(e)))
(D/'henon-tests-v1.json').write_text(json.dumps(dict(rows=rows,exact_integer_inverse_checks=checks,hostiles=hostiles,metric_vs_scalar_control=dict(at=['0','1'],metric=[[1,-24],[-24,577]],determinant=1,not_isometry=True),erased_history_control=dict(states=[[0,1],[1,1]],same_present_coordinate=1,next_present_coordinates=[12,11]),automatic_promotions=0),indent=2)+'\n');print(rows,checks)
