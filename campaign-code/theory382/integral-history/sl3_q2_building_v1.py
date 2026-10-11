"""Actual Q2 lattice/apartment isometry for g^-1 and the retained index7 twist."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
import runpy,json,argparse,sys
O=runpy.run_path('campaign-code/theory381/integral-history/sl3_flag_building_v1.py');det,inv,mv=O['det'],O['inv'],O['mv']
def mm(A,B):return[[sum(A[i][k]*B[k][j]for k in range(3))for j in range(3)]for i in range(3)]
def v2(x):
 x=Q(x)
 if not x:raise ValueError('Nonzero valuation input')
 a,b=abs(x.numerator),x.denominator;n=0
 while a%2==0:a//=2;n+=1
 while b%2==0:b//=2;n-=1
 return n
def invariants(A):
 a=min(v2(x)for r in A for x in r if x);b=min(v2(A[i][j]*A[k][l]-A[i][l]*A[k][j])for i,k in combinations(range(3),2)for j,l in combinations(range(3),2)if A[i][j]*A[k][l]!=A[i][l]*A[k][j]);c=v2(det(A));return[a,b-a,c-b]
def parse(x):
 if type(x)is not str or len(x)>30:raise ValueError('Exact bounded rational strings required')
 q=Q(x)
 if abs(q)>10000 or q.denominator>1024:raise ValueError('Rational bound')
 return q
def enc(A):return[[str(x)for x in r]for r in A]
def execute(d):
 if type(d)is not dict or set(d)!={'schema','frame','weights','subgroup_element','ray'}or d['schema']!='SL3Q2BuildingInput-v1':raise ValueError('Exact schema required')
 B=d['frame'];ks=d['weights'];H=d['subgroup_element'];ray=d['ray']
 if type(B)is not list or len(B)!=3 or any(type(r)is not list or len(r)!=3 for r in B):raise ValueError('Three by three frame')
 B=[[parse(x)for x in r]for r in B]
 if not det(B):raise ValueError('Invertible lattice frame')
 for x in(ks,ray):
  if type(x)is not list or len(x)!=3 or any(type(t)is not int or abs(t)>8 for t in x):raise ValueError('Three bounded literal integer weights')
 if sum(ray)or not any(ray):raise ValueError('Nonzero traceless ray required')
 if type(H)is not list or len(H)!=3 or any(type(r)is not list or len(r)!=3 or any(type(t)is not int or abs(t)>100 for t in r)for r in H)or det(H)!=1 or H[0][1]%2 or H[0][2]%2:raise ValueError('Retained H subgroup required')
 G=[[Q(1,2),0,0],[0,Q(1),0],[0,0,Q(1)]];Gi=[[Q(2),0,0],[0,Q(1),0],[0,0,Q(1)]];Bt=mm(G,B);phi=mm(mm(G,H),Gi)
 L=[[B[i][j]*Q(2)**ks[j]for j in range(3)]for i in range(3)];Lt=mm(G,L);assert mm(G,mm(H,L))==mm(phi,Lt)
 rel=invariants(mm(inv(B),L));rel2=invariants(mm(inv(Bt),Lt));assert rel==rel2==sorted(ks)
 rays=[]
 for scale in(1,2,3):
  R=[[B[i][j]*Q(2)**(scale*ray[j])for j in range(3)]for i in range(3)];Rt=mm(G,R);rr=invariants(mm(inv(L),R));tt=invariants(mm(inv(Lt),Rt));assert rr==tt
  rays.append(dict(scale=scale,relative_invariant_valuations=rr,distance=rr[-1]-rr[0]))
 return dict(schema='SL3Q2BuildingResult-v1',status='checked',field='Q_2',lattice='B diag(2^weights) Z_2^3',source_frame=enc(B),target_frame=enc(Bt),source_lattice_frame=enc(L),target_lattice_frame=enc(Lt),twisted_subgroup_element=enc(phi),relative_invariant_valuations=rel,homothety_distance=rel[-1]-rel[0],vertex_type_source=v2(det(L))%3,vertex_type_target=v2(det(Lt))%3,vertex_type_shift=-1,extended_volume_shift=-1,scaled_ray_checks=rays,all_apartments_map_by_frame=True,rational_boundary_flag_map='The g^-1 action on nested spans is exactly the Theory381 spherical flag map; for unique extremal weight its ray boundary line maps accordingly.',source_complex_toric_bundle_framing_supplied=False,source_scaled_stacky_ray_condition_supplied=False,original_Work2_group_identification=False,native_composable=False,automatic_promotions=0)
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  f=Path(a.input)
  if f.stat().st_size>10000:raise ValueError('Input byte limit')
  r=execute(json.loads(f.read_text()))
 except(ValueError,TypeError,KeyError,ZeroDivisionError)as e:print(json.dumps(dict(status='guard-rejected',reason=str(e))));return 2
 print(json.dumps(r,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
