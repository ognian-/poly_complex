from pathlib import Path
from collections import defaultdict
from fractions import Fraction as Q
from math import floor
import json,sys
import sympy as S
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent;P=D.parent/'integral-history'
j=json.load(open(P/'larger-stabilizer-v1.json'));f={i:Q(a)for i,a in j['cochain']};variables=[i for i,a in sorted(f.items())if a.denominator!=1];base={i:floor(a)for i,a in f.items()if floor(a)};z=C.delta(2,base);columns=[C.delta(2,{i:1})for i in variables];last=0;valid=[]
for index in range(1<<len(variables)):
 gray=index^(index>>1)
 if index:
  changed=(gray^last).bit_length()-1;sg=1 if gray>>changed&1 else-1
  for i,a in columns[changed].items():
   z[i]=z.get(i,0)+sg*a
   if not z[i]:del z[i]
 if not z:
  v=dict(base)
  for k,i in enumerate(variables):
   v[i]=v.get(i,0)+(gray>>k&1)
   if not v[i]:del v[i]
  valid.append(v)
 last=gray
expected=[{i:int(a)for i,a in x if int(a)}for x in j['minimizers']];assert len(valid)==4 and all(v in expected for v in valid)
fixed=[{i:int(a)for i,a in x if int(a)}for x in j['fixed_minimizers']];assert len(fixed)==2
s=Path('campaign-code/theory383/integral-history/degree2_cellular_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('rows=[]')],ns)
def shift(z,axis):
 out={}
 for i,a in z.items():
  v,I=C.decode_cell(2,i);vv=list(v);vv[axis]=(vv[axis]+1)%3;out[C.cell_address(tuple(vv),I)]=a
 return out
assert all(shift(v,2)==v and shift(v,3)==v and ns['reflection'](2,v)==v for v in fixed)
h={i:Q(a)for i,a in j['integer_shift']};f0=C.add((f,1),(h,-1))
for q in [Q(1,3),Q(2,5),Q(2,3)]:
 target=C.add((f0,1),(h,q))
 for v in valid:
  w=C.add((v,1),(h,int(q>Q(1,2))-1));assert not C.delta(2,w)and max(abs(a)for a in C.add((target,1),(w,-1)).values())==Q(1,2)
p=json.load(open(P/'physical-ruled-bridge-v1.json'));eps=Q(p['common_neighborhood_radius']);clearances=[]
for route in p['routes']:
 points=[tuple(map(Q,x))for x in route['path']];obs=[tuple(map(Q,x))for x in route['stationary_obstacles']];dist=[]
 for a,b in zip(points,points[1:]):
  v=[b[i]-a[i]for i in range(2)];den=sum(t*t for t in v)
  for c in obs:
   t=max(Q(0),min(Q(1),sum((c[i]-a[i])*v[i]for i in range(2))/den))if den else Q(0);dist.append(sum((a[i]+t*v[i]-c[i])**2 for i in range(2)))
 assert min(dist)==Q(route['minimum_squared_clearance'])and min(dist)>0;clearances+=dist
# The literal machine has 4 instruction records, 6 history symbols, 24 tape symbols and radix49.
B=49;assert all((10*B*eps)**2<d for d in clearances)
x,y,al,bx,by=S.symbols('x y alpha bx by',nonzero=True);phi=S.Matrix([al*x+bx/8,(y-x*x)/al+by+(al*x+bx/8)**2]);J=phi.jacobian([x,y]);assert S.simplify(J.det())==1
v1,v2,a1,a2,b1,b2=S.symbols('v1 v2 a1 a2 b1 b2');vv=S.Matrix([v1,v2]);aa=S.Matrix([a1,a2]);bb=S.Matrix([b1,b2]);V=J*vv;A=J*aa+S.Matrix([(vv.T*S.hessian(f,[x,y])*vv)[0]for f in phi]);BB=J*bb+S.Matrix([3*(vv.T*S.hessian(f,[x,y])*aa)[0]for f in phi]);W=v1*a2-v2*a1;F=S.Matrix([v1*(v1*b2-v2*b1)-3*a1*W,v2*(v1*b2-v2*b1)-3*a2*W]);subs=dict(zip([v1,v2,a1,a2,b1,b2],list(V)+list(A)+list(BB)));delta=F.xreplace(subs)-J.det()*J*F;assert all(not(S.expand(z).free_symbols&{b1,b2})for z in delta)
out=dict(status='checked',stabilizer=dict(all_binary_choices=1<<len(variables),complete_minimizers=4,group_fixed_minimizers=2,rational_period_members=3,loss=1),local_routes=dict(paths=6,exact_segment_obstacle_distances=len(clearances),positive_clearance=True,epsilon_stretch_bound=True,radix=B),ruled=dict(determinant=1,full_third_derivatives_reconstructed=True,weight5_highest_block='det(J)J',lower_remainder_independent_of_third_derivatives=True,chart_correction='chart-domain-correction-v1.md'),automatic_promotions=0,native_ports=0)
(D/'independent-geometry-history-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out,flush=True)
