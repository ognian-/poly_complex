"""Actual rational spherical-building adapter for the index-seven SL3Z correspondence."""
from pathlib import Path
from fractions import Fraction as Q
from math import gcd,lcm
from functools import reduce
import argparse,json,sys
def det(A):return sum(A[0][j]*(A[1][(j+1)%3]*A[2][(j+2)%3]-A[1][(j+2)%3]*A[2][(j+1)%3])for j in range(3))
def tr(A):return list(map(list,zip(*A)))
def inv(A):
 d=det(A);C=[]
 for i in range(3):
  row=[]
  for j in range(3):
   rr=[r for r in range(3)if r!=i];cc=[c for c in range(3)if c!=j]
   row.append(Q((-1)**(i+j)*(A[rr[0]][cc[0]]*A[rr[1]][cc[1]]-A[rr[0]][cc[1]]*A[rr[1]][cc[0]]),d))
  C.append(row)
 return tr(C)
def mv(A,v):return[sum(x*y for x,y in zip(r,v))for r in A]
def primitive(v):
 vv=list(map(Q,v));den=reduce(lcm,(x.denominator for x in vv),1);w=[int(x*den)for x in vv];d=reduce(gcd,map(abs,w),0)
 if not d:raise ValueError('Nonzero projective vector required')
 w=[x//d for x in w]
 if next(x for x in w if x)<0:w=[-x for x in w]
 return w
def flag_action(A,u,v):return primitive(mv(A,u)),primitive(mv(tr(inv(A)),v))
def building(u,v):return primitive([u[0],2*u[1],2*u[2]]),primitive([2*v[0],v[1],v[2]])
def execute(d):
 if type(d)is not dict or set(d)!={'schema','line','plane_normal','subgroup_element'}or d['schema']!='SL3FlagBuildingInput-v1':raise ValueError('Exact schema required')
 u,v,A=d['line'],d['plane_normal'],d['subgroup_element']
 for x in [u,v]:
  if type(x)is not list or len(x)!=3 or any(type(c)is not int or abs(c)>1000 for c in x)or not any(x):raise ValueError('Nonzero bounded literal integral three-vector required')
 if sum(x*y for x,y in zip(u,v)):raise ValueError('Line must lie in the supplied plane')
 if type(A)is not list or len(A)!=3 or any(type(r)is not list or len(r)!=3 or any(type(c)is not int or abs(c)>100 for c in r)for r in A):raise ValueError('Bounded literal three-by-three matrix required')
 if det(A)!=1 or A[0][1]%2 or A[0][2]%2:raise ValueError('Element of H={h in SL3Z:h12,h13 even} required')
 u,v=primitive(u),primitive(v);B=[[Q(A[i][j])*(2 if j==0 else 1)/(2 if i==0 else 1)for j in range(3)]for i in range(3)]
 assert all(x.denominator==1 for r in B for x in r);B=[[int(x)for x in r]for r in B]
 x,y=building(u,v);lhs=building(*flag_action(A,u,v));rhs=flag_action(B,x,y);assert lhs==rhs and sum(a*b for a,b in zip(x,y))==0
 back=(primitive([2*x[0],x[1],x[2]]),primitive([y[0],2*y[1],2*y[2]]));assert back==(u,v)
 return dict(schema='SL3FlagBuildingResult-v1',status='checked',source_flag=[u,v],target_flag=[x,y],subgroup_element=A,twisted_subgroup_element=B,equivariant_left=lhs,equivariant_right=rhs,inverse_flag=back,coefficient_field='Q',receiver='Rational spherical building of SL3, vertices rational lines and planes; chambers incident complete flags',map='g^-1 on subspaces, g=diag(2,1,1)',subgroup_index_each_side=7,geometric_real_flag_extension=True,extended_Bruhat_Tits_or_integral_framing_map=False,original_Work2_group_identification=False,native_composable=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Input byte limit')
  z=execute(json.loads(f.read_text()))
 except(ValueError,TypeError,KeyError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(z,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
