#!/usr/bin/env python3
"""Exact inverse on the six-dimensional primitive marked plane sector."""
from pathlib import Path
from fractions import Fraction as Q
import json,sys,re,hashlib
D=Path(__file__).resolve().parent
FILES=['plane-inverse-matrices-v1.json','octic-moving-planes-output-v1.json','octic-normalization-qualification-v1.json']
def fail(s):raise ValueError(s)
def pairs(xs):
 d={}
 for k,v in xs:
  if k in d:fail('duplicate key')
  d[k]=v
 return d
def rat(s):
 if not isinstance(s,str)or len(s)>128 or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',s):fail('canonical bounded rational required')
 x=Q(s)
 if str(x)!=s:fail('noncanonical rational')
 return x
def mv(A,v):return [sum((Q(a)*b for a,b in zip(row,v)),Q(0))for row in A]
def run(x):
 if set(x)!={'schema','receiver','marked64_coefficients','s','t'}or x['schema']!='Theory429OcticPlaneRequest-v1'or x['receiver']!='native-octic-primitive-original64':fail('exact schema and primitive receiver required')
 if not isinstance(x['marked64_coefficients'],list)or len(x['marked64_coefficients'])!=64:fail('64 marked coefficients required')
 c=list(map(rat,x['marked64_coefficients']));s,t=rat(x['s']),rat(x['t'])
 if abs(s)>=1 or abs(t)>=1:fail('declared simply connected real parameter box |s|,|t|<1 required')
 pins=json.loads((D/'plane-service-dependencies-v1.json').read_text())['pins']
 def guard():
  for p in pins:
   b=(D/p['name']).read_bytes()
   if len(b)!=p['bytes']or hashlib.sha256(b).hexdigest()!=p['sha256']:fail('dependency changed')
 guard();M=json.loads((D/FILES[0]).read_text());Y=mv(M['source_matrix'],c);b=mv(M['pivot_inverse'],[Y[i]for i in M['pivot_rows']])
 if mv(M['basis_matrix'],b)!=Y:fail('marked primitive class outside exact six-dimensional plane sector')
 basis=json.loads((D/FILES[1]).read_text())['basis'];w=[Q(0)]*512
 for a,row in zip(b,basis):
  for r in row['plane_weights']:w[r['index']]+=a*Q(r['coefficient'])
 if sum(w):fail('internal ambient-degree inconsistency')
 out=dict(schema='Theory429OcticPlaneOutput-v1',status='PASS',receiver=x['receiver'],basis_coordinates=list(map(str,b)),input_primitive_ambient_correction=str(2*sum(c)),parameter=dict(s=str(s),t=str(t)),cycle=[dict(root_exponents=[i//64,(i//8)%8,i%8],coefficient=str(q),ideal=[f'x0-r_{i//64}(s)*x1',f'x3-q_{(i//8)%8}(t)*x4',f'x2-eta_{i%8}*x5'],degree=1,multiplicity=1)for i,q in enumerate(w)if q],coefficient_denominator=__import__('math').lcm(*(q.denominator for q in w)),cohomology_equality='Sum c_j[Z_j]−2(sum c_j)h² equals the displayed rational plane cycle under the retained flat primitive marking.',root_equations=['r_a(s)^8+s*r_a(s)^4+1=0','q_b(t)^8+t*q_b(t)^4+1=0','eta_c^8+1=0'],branch='Continue labels from r*z^a,r*z^b,r*z^c along the real parameter box, with r²=z in the retained central field.',guard='Specified primitive six-sector only; coefficients rational but root fields retained. No Chow equality, integral original24/Pham map, or remaining four CM constant construction. This service covers the six seed classes only; the joint36 transport-word construction is a separate written/exact record. The enlarged40/42 Hodge counts are germwise and must not be interpreted as uniform per-fibre dimensions.',automatic_promotions=0,root_adjudicated=False)
 guard();return out
if __name__=='__main__':
 try:
  b=Path(sys.argv[1]).read_bytes()if len(sys.argv)==2 else sys.stdin.buffer.read(16385)
  if len(b)>16384:fail('input too large')
  x=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda _:fail('nonfinite JSON'));print(json.dumps(run(x),sort_keys=True))
 except Exception as e:print(json.dumps(dict(schema='Theory429OcticPlaneOutput-v1',status='REFUSED',reason=str(e),automatic_promotions=0)));sys.exit(2)
