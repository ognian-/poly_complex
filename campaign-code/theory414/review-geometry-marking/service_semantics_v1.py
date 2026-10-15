"""Independent direct-service mathematical checks; public dispatcher is separate."""
from pathlib import Path
import json,importlib.util
from copy import deepcopy

D=Path(__file__).parent
def module(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
p=module('principal','campaign-code/theory414/root/marking/principal_function_service_v1.py')
t=module('transport','campaign-code/theory414/root/marking/tau_monodromy_service_v1.py')
c=module('canonical','campaign-code/theory414/geometry/normalization_pluricanonical_service_v1.py')
data=json.loads(Path(p.DATA).read_text()); basis=data['relation_basis']; rows=[]
for j in [0,1,7,13,23,29]:
 coeff=[(-1 if (i+j)%2 else 2)*(int(i==j)+int(i==(j+11)%30)) for i in range(30)]
 v=[sum(coeff[i]*basis[i][k] for i in range(30)) for k in range(48)]
 o=p.construct(dict(schema=p.SCHEMA,receiver=p.RECEIVER,divisor_coefficients=v))
 assert o['status']=='CONSTRUCTED'
 factors=o['function']['factors']; ex={f['index']:f['exponent'] for f in factors}
 rebuilt=[sum(ex.get(i,0)*data['function_divisors'][i][k] for i in range(38)) for k in range(48)]
 assert rebuilt==v
 assert sum(ex.get(i,0)*data['homogeneous_weights'][i] for i in range(38))==0
 rows.append(dict(service='principal',changed_basis_index=j,status='PASS'))
v=[0]*48;v[0]=1
assert p.construct(dict(schema=p.SCHEMA,receiver=p.RECEIVER,divisor_coefficients=v))['status']=='CHECKED-NONRELATION'
for bad in [True,1.0,'1',100001]:
 v=[0]*48;v[0]=bad
 try:p.construct(dict(schema=p.SCHEMA,receiver=p.RECEIVER,divisor_coefficients=v));raise AssertionError('accepted invalid coefficient')
 except ValueError:pass
rows.append(dict(service='principal',case='nonrelation and genuine integer guards',status='PASS'))
matrices=set()
for i in range(3):
 for j in range(3):
  word=['+1']*i+['-1']*j
  o=t.construct(dict(schema=t.SCHEMA,receiver=t.RECEIVER,loops=word))
  assert o['retained_ordered_loops']==word and o['cover_deck_exponents']==[i,j]
  matrices.add(tuple(sum(o['matrix'],[])))
assert len(matrices)==9
word=['+1']*3
o=t.construct(dict(schema=t.SCHEMA,receiver=t.RECEIVER,loops=word));assert o['trivial_on_this_lattice'] and o['retained_ordered_loops']==word
rows.append(dict(service='tau',case='all9deckactions and noncontracted identity word',status='PASS'))
for req in [dict(schema=t.SCHEMA,receiver=t.RECEIVER,loops=[True]),dict(schema=t.SCHEMA,receiver='fullNS18',loops=[]),dict(schema=t.SCHEMA,receiver=t.RECEIVER,loops=['0']*513)]:
 try:t.construct(req);raise AssertionError('accepted invalid transport')
 except ValueError:pass
rows.append(dict(service='tau',case='wrong type receiver and budget guards',status='PASS'))
for m,b in [(True,100),(2,41),(41,100000),(1,False)]:
 assert c.run(dict(schema=c.SCHEMA,receiver=c.RECEIVER,m=m,basis_budget=b))['status']=='guard-rejected'
rows.append(dict(service='canonical',case='type extent and exact basis budget guards',status='PASS'))
(D/'service-semantics-output-v1.json').write_text(json.dumps(dict(schema='Theory414IndependentGeometryMarkingServiceSemantics-v1',status='PASS',checks=rows,qualification='These are direct fixed-snapshot services, not registry admission. In particular tau does not recursively validate its ancestral data pins; public adapter must supply the promised dependency-closure checks.',automatic_promotions=0),indent=2)+'\n')
print('PASS independent direct-service semantics')
