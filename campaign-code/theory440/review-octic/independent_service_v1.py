"""Independent positive/changed/zero/hostile CLI checks. No author imports."""
from pathlib import Path
import json, subprocess, hashlib, copy
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2]
P=ROOT/'campaign-code/theory440/octic';run=HERE/'runtime';run.mkdir(exist_ok=True)
base=json.loads((P/'requests/positive.json').read_text())
data=json.loads((P/'plane-arithmetic-output-v2.json').read_text())
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def mul(a,M):return [sum(x*r[j]for x,r in zip(a,M))for j in range(len(M[0]))]
def case(name,obj,valid,raw=None):
 path=run/(name+'-input.json');path.write_text(raw if raw is not None else json.dumps(obj))
 p=subprocess.run(['python3','-B',str(P/'plane_cycle_checker_v1.py'),'--input',str(path)],capture_output=True,text=True)
 (run/(name+'-stdout.json')).write_text(p.stdout);(run/(name+'-stderr.json')).write_text(p.stderr)
 if valid:
  assert p.returncode==0 and p.stderr==''
  v=obj['target_fixed_coordinates'];o=json.loads(p.stdout);a=data['all_plane_orbit_descent']
  coords=mul(v,a['fixed_basis']);weights=o['orbit_cycle_coefficients']
  assert mul(weights,a['orbit_cycles_in_fixed_basis'])==v
  assert o['plane_basis_coordinates']==coords
  deg=sum(coords[:-1])+8*coords[-1]
  assert o['degree']==deg==8*sum(weights)
  assert o['self_intersection']==dot(mul(coords,data['plane_sector']['Gram']),coords)
  assert o['primitive']==(deg==0)
  assert o['native_ports']==o['automatic_promotions']==0
  assert o['atlas_mutated'] is False and o['Aoki_index256_gap_repaired'] is False
 else:
  assert p.returncode==2 and p.stdout==''
  o=json.loads(p.stderr);assert o['status']=='guard-rejected'
 return {'case':name,'expected':'checked'if valid else'guard-rejected','returncode':p.returncode,'PASS':True}
cases=[]
for name,v in [('basis-positive',[1]+[0]*34),('changed-mixed',[(-1)**j*(j+1)for j in range(35)]),('zero',[0]*35),('correlated',data['correlated_Q_cycle']['primitive_fixed_coordinates']),('twice-correlated',[2*x for x in data['correlated_Q_cycle']['primitive_fixed_coordinates']])]:
 q=copy.deepcopy(base);q['target_fixed_coordinates']=v;cases.append(case(name,q,True))
for name,field,value in [('schema','schema','wrong'),('receiver','receiver','all-plus'),('orientation','Omega','negative'),('basis','basis','rational35'),('coefficient-action','action_kind','coefficient'),('authority','automatic_promotions',1),('native','native_ports',1),('unknown','extra',0),('rank','target_fixed_coordinates',[0]*34),('bool','target_fixed_coordinates',[True]+[0]*34),('float','target_fixed_coordinates',[1.0]+[0]*34),('limit','target_fixed_coordinates',[1000001]+[0]*34),('null','target_fixed_coordinates',None)]:
 q=copy.deepcopy(base);q[field]=value;cases.append(case(name,q,False))
cases.append(case('duplicate',None,False,'{"schema":"wrong",'+json.dumps(base)[1:]))
cases.append(case('nonfinite',None,False,json.dumps(base).replace('"target_fixed_coordinates": [','"target_fixed_coordinates": [NaN,',1)))
cases.append(case('oversized',None,False,' '*65537+json.dumps(base)))
receipt={'schema':'Theory440IndependentOcticServiceReview-v1','status':'PASS','cases':cases,'positive_count':5,'hostile_count':16,
 'primitive_output_semantics':'degree-zero Lefschetz primitive; does not assert an indivisible lattice vector (the twice-correlated control is true).',
 'native_ports':0,'automatic_promotions':0,'unchanged':'No constructor or authority changes; finite supplied-vector algebra only.'}
(HERE/'independent-service-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({'status':'PASS','cases':len(cases)}))
