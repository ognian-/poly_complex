"""Changed inputs and boundary guards of the new finite family recipe."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction
import importlib.util,json
P=Path('campaign-code/theory422/root')
s=importlib.util.spec_from_file_location('family',P/'octic_family_recipe_v1.py')
m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
rows=[]
for sig,tau,r,t in [(1,1,'1','0'),(-1,1,'3/7','-5/11'),(1,-1,'0','0'),(-1,-1,'-2','9/5')]:
    x=dict(receiver=m.RECEIVER,r=r,s=t,sigma=sig,tau=tau);v=m.construct(x)
    for term in v['line_terms']:
        assert (Fraction(term['coefficient'])*v['bounds']['clears_every_displayed_coefficient']/1024).denominator==1
    assert v['family_parameters']['r_iso']!='0'
    rows.append(dict(input=x,bounds=v['bounds'],line_terms=len(v['line_terms'])))
bad=[dict(x,receiver='arbitrary-Hodge-class'),dict(x,sigma=True),dict(x,r='1.5'),dict(x,s='2/4'),dict(x,bad_fiber=True)]
for q in bad:
    try:m.construct(q)
    except ValueError:continue
    raise AssertionError(q)
out=dict(schema='Theory422OcticFamilyRecipeChecks-v1',automatic_promotions=0,changed_inputs=rows,
    rejected_malformed_requests=len(bad),expanded_ideal_computation_claimed=False)
p=P/'octic-family-recipe-checks-v1.json';b=(json.dumps(out,indent=2,sort_keys=True)+'\n').encode()
if p.exists():assert p.read_bytes()==b
else:p.write_bytes(b)
print(json.dumps(dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest(),status='PASS')))
