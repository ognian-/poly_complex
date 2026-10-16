from pathlib import Path
from hashlib import sha256
import importlib.util,json
P=Path('campaign-code/theory422/root')
s=importlib.util.spec_from_file_location('ns',P/'ns_differential_recipe_v1.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
cases=[(1,1,0,['1','-2','3/7','0']),(1,2,2,['2/3','0','-5','11/13']),(0,0,0,['1']),(1,0,0,[])]
rows=[]
for e,j,k,c in cases:
    x=dict(receiver=m.RECEIVER,epsilon=e,j=j,k=k,coefficients=c);r=m.construct(x)
    rows.append(r)
assert rows[3]['zero_differential'] and not rows[0]['zero_differential']
x=rows[0]['input']
bad=[dict(x,receiver='arbitrary-Prym'),dict(x,epsilon=True),dict(x,k=3),dict(x,coefficients=['1']),dict(x,coefficients=['0.1','0','0','0'])]
for q in bad:
    try:m.construct(q)
    except ValueError:continue
    raise AssertionError(q)
p=P/'ns-differential-recipe-checks-v1.json'
b=(json.dumps(dict(schema='Theory422NSDifferentialRecipeChecks-v1',automatic_promotions=0,changed_inputs=rows,hostile_rejections=len(bad)),indent=2,sort_keys=True)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print(json.dumps(dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest(),status='PASS')))
