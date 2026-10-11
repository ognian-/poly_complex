from pathlib import Path
from itertools import product
import json,subprocess,runpy
D=Path(__file__).resolve().parent;K=runpy.run_path(str(D/'initialized_tag_v1.py'))
base=dict(schema='InitializedRetainedTagInput-v1',alphabet_size=2,deletion=2,productions=[[1,0],[0,0,1]],initial_word=[0,0,1],step_budget=24)
changed=dict(base,alphabet_size=3,deletion=2,productions=[[2,0],[1],[0,2,1]],initial_word=[2,0,1,0,2],step_budget=30)
cases={'positive':base,'changed':changed,'hostile-leading-symbol':dict(base,initial_word=[2,0,1]),'hostile-budget-Boolean':dict(base,step_budget=True),'hostile-threshold':dict(base,deletion=1)};rows=[]
for name,data in cases.items():
 f=D/f'tag-{name}-input-v1.json';f.write_text(json.dumps(data,indent=2)+'\n');r=subprocess.run(['python3',str(D/'initialized_tag_v1.py'),'--input',str(f)],capture_output=True,text=True);o=json.loads(r.stdout);(D/f'tag-{name}-output-v1.json').write_text(json.dumps(o,indent=2)+'\n');rows.append(dict(name=name,returncode=r.returncode,status=o['status'],steps=len(o.get('steps',[]))));assert(r.returncode==0)==('hostile'not in name)
checks=0;outputs={};collision=None
for m,P in [(2,base['productions']),(3,changed['productions'])]:
 for n in range(2,7):
  for w in product(range(m),repeat=n):
   s=K['enc'](w,m);new=K['step'](s,1,m,2,P);assert K['undo'](*new,m,2,P)==(s,1);checks+=1
   key=(m,new[0])
   if key in outputs and outputs[key]!=w:collision=dict(m=m,first=outputs[key],second=w,erased_state=str(new[0]))
   outputs[key]=w
assert collision
(D/'tag-tests-v1.json').write_text(json.dumps(dict(cases=rows,all_word_inverse_checks=checks,erased_history_collision=collision,automatic_promotions=0),indent=2)+'\n');print(rows,checks,collision)
