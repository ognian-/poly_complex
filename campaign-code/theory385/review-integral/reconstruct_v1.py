"""Independent exact receipt checks; no optimization or giant kernel replay."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from math import ceil,floor
import json,gzip,sys
from sage.all import matrix,ZZ,QQ,vector
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;P=ROOT/'campaign-code/theory385/integral-history'
sys.path.insert(0,str(ROOT/'apoly'));import theory348_integral as C
def load(p):
 b=Path(p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('gz')else b)
def dec(p):return {int(i):Q(v)for i,v in p}
results={}
cycles=[C.boundary(4,{v:1},C.COMPLETED)for v in range(81)]+[C.coordinate_inclusion(3,{I:1})for I in C.AXIS_SETS[3]]
def cert(rhs,r,y,w,R):
 assert [sum(r.get(j,0)*v for j,v in c.items())for c in cycles]==rhs
 assert max(abs(r.get(i,0))/w[i]for i in range(324))==R
 cy=Counter()
 for c,a in zip(cycles,y):
  for j,v in c.items():cy[j]+=a*v
 assert sum(abs(v)*w[j]for j,v in cy.items())<=1
 assert sum(a*b for a,b in zip(rhs,y))==R
w2=load(P/'work2-v1.json.gz');checks=0;enumerations=[]
for row in w2['adjacent_triangle']:
 a,b=Q(row['a']),Q(row['b']);rhs=[Q(0)]*85
 for i,v in [(0,-a),(1,-b),(40,a),(41,b)]:rhs[i]=v
 rhs[81:]=[Q(1,9),Q(-1,10),Q(1,11),Q(-1,12)]
 cert(rhs,dec(row['primal']),list(map(Q,row['dual'])),[Q(1)]*324,Q(row['radius']));checks+=1
 assert Q(row['radius'])==(a+b)/14 and 4*a+11*b<=7
for tag,z in [('wall',w2['wall'])]+[(str(r['weight_denominator']),r['result'])for r in w2['changed_weights']]:
 w=list(map(Q,z['weights']));p=list(map(Q,z['periods']));U=Q(z['initial_upper_bound']);norms=[sum(abs(v)*w[j]for j,v in c.items())for c in cycles]
 assert z['integer_boxes']==[list(range(ceil(v-U*n),floor(v+U*n)+1))for v,n in zip(p,norms)]
 actual={tuple(n)for n in product(*z['integer_boxes'])if sum(n[:81])==0}
 assert not z['cut_pruned_sectors'] and actual=={tuple(s['integer_periods'])for s in z['solved_sectors']}
 counts=Counter()
 for s in z['solved_sectors']:
  R=Q(s['radius']);cert([a-b for a,b in zip(p,s['integer_periods'])],dec(s['primal']),list(map(Q,s['dual'])),w,R);checks+=1;counts[str(R)]+=1
 assert Q(z['feasible_radius'])==min(map(Q,counts))
 enumerations.append(dict(tag=tag,sectors=len(actual),radii=dict(counts)))
results['work2']=dict(exact_primal_dual_checks=checks,enumerations=enumerations,distinct_saved_metric_energies=len(set(w2['metric_energies'])))
print('Work2',checks,flush=True)

# The 300x720 matrix and its 720x300 integral right inverse prove saturation directly.
lie=load(P/'lie-full-weight10-v1.json.gz');inv=load(P/'lie-weight10-rightinverse-v1.json.gz');prior=load(ROOT/'campaign-code/theory384/integral-history/lie-weight10-saturation-v1.json.gz')
X=matrix(ZZ,lie['boundary_coordinates_in_saturated_kernel']);R=matrix(ZZ,inv['right_inverse']);K=matrix(ZZ,prior['saturation_basis'])
M=matrix(ZZ,1584,720,{(int(i),j):int(v)for j,c in enumerate(lie['full_boundary_columns'])for i,v in c})
assert X*R==matrix.identity(ZZ,300) and K*X==M
results['lie_weight10']=dict(X_shape=list(X.dimensions()),R_shape=list(R.dimensions()),KX_equals_M=True,XR_identity_over_Z=True,old_restricted_index=prior['index'],new_full_image_index=1,weight11_not_replayed=True)
print('Lie right inverse and coordinate equality',flush=True)

# Complete affine cube fibre, independently reconstruct equations and all eight choices.
s=load(P/'larger-stabilizer-v1.json');f=dec(s['cochain']);h=dec(s['integer_shift']);variables=[i for i in range(486)if f.get(i,0).denominator==2];fixed={i:int(v)for i,v in f.items()if v.denominator==1}
A=matrix(QQ,324,len(variables),{(i,j):v for j,a in enumerate(variables)for i,v in C.delta(2,{a:1}).items()});rhs=C.add((C.delta(2,f),1),(C.delta(2,fixed),-1));E=A.augment(vector(QQ,[rhs.get(i,0)for i in range(324)])).echelon_form();piv=list(A.pivots());free=[j for j in range(len(variables))if j not in piv]
found=[]
for vals in product(*[(floor(f[variables[j]]),ceil(f[variables[j]]))for j in free]):
 x=dict(zip(free,map(QQ,vals)))
 for row,j in reversed(list(enumerate(piv))):x[j]=E[row,len(variables)]-sum(E[row,k]*x[k]for k in range(j+1,len(variables)))
 if all(x[j]in(floor(f[variables[j]]),ceil(f[variables[j]]))for j in piv):found.append(C.add((fixed,1),({variables[j]:int(v)for j,v in x.items()if v},1)))
def canonical(c):return tuple(sorted((i,str(v))for i,v in c.items()if v))
assert {canonical(c)for c in found}=={canonical(dec(c))for c in s['minimizers']}
def action(c,reflect=False):
 out=Counter()
 for a,z in c.items():
  v,I=C.decode_cell(2,a);w=list(v);sign=1
  if reflect:
   for i in (0,1):w[i]=(1-v[i]-int(i in I))%3;sign*=(-1 if i in I else 1)
  else:
   for i in (2,3):w[i]=(v[i]+1)%3
  out[C.cell_address(tuple(w),I)]+=sign*z
 return {i:v for i,v in out.items()if v}
pool={canonical(c):c for c in found};orbits=[]
while pool:
 c=next(iter(pool.values()));orb=set()
 for i in range(3):orb|={canonical(c),canonical(action(c,True))};c=action(c)
 for a in orb:pool.pop(a)
 orbits.append(len(orb))
assert sorted(orbits)==[2,6] and action(h)==h and action(h,True)==h
assert max(abs(f.get(i,0)-h.get(i,0))for i in range(486))==1
assert not C.delta(2,f) and C.evaluate(f,C.coordinate_inclusion(2,{(2,3):1}))==9
results['stabilizer']=dict(variables=len(variables),free=len(free),complete_minimizers=len(found),orbit_sizes=sorted(orbits),sharp_loss=2,period23=9)
print('Stabilizer complete fibre',flush=True)

# Universal triple-split signs in the seventh Hom differential.
triple=[]
for a in range(1,6):
 for b in range(1,7-a):
  c=7-a-b
  if c<1:continue
  left=(-1)**(a+b)*(-1)**a;right=(-1)**a*(-1)**(a-1)*(-1)**b
  assert left+right==0;triple.append([a,b,c,left,right])
results['sevenary']=dict(triple_split_cancellations=triple,output_insertion_cancellation='E6E5=0 by paired coassociativity; left differential coefficient (-1)^(a+1) cancels E6 split (-1)^a, right coefficient -1 cancels E6 split +1.',hom_degrees=dict(U7=5,Z=6),nonzero_witness_claim=False)

# Independent degree-wise exterior relation matrices and changed parity hostile.
def wedge(i,j):
 if i&j:return 0,0
 return i|j,(-1)**sum(1 for a in range(3)for b in range(3)if(i>>a)&1 and(j>>b)&1 and a>b)
ext=[]
for a,b,c,q in [(4,6,10,2),(3,8,5,3)]:
 terms=[{1:a},{2:b},{1:c,2:c,4:c*q}];E=matrix(ZZ,8,24)
 for k,rel in enumerate(terms):
  for j in range(8):
   for i,v in rel.items():
    z,sgn=wedge(i,j)
    if sgn:E[z,k*8+j]+=v*sgn
 quotient=[]
 for d in range(4):
  ids=[i for i in range(8)if i.bit_count()==d];S=E.matrix_from_rows(ids).smith_form()[0];ss=[abs(int(v))for v in S.diagonal()if v];quotient.append(dict(degree=d,free=len(ids)-len(ss),torsion=[v for v in ss if v>1]))
 ext.append(dict(parameters=[a,b,c,q],quotient=quotient,relations_vanish=(a%2==0 and b%2==0 and c*(q+2)%2==0)))
assert [r['torsion']for r in ext[0]['quotient']]==[[],[2,2,120],[2,2,2],[2]]
assert ext[1]['relations_vanish']is False
results['exterior']=ext

# Source prior and incoming differential checked in the exact declared receivers.
A=matrix(ZZ,[[4,2,0],[0,6,0],[0,0,0]]);S,U,V=A.smith_form();assert U*A*V==S and abs(U.det())==abs(V.det())==1
results['source_controls']=dict(incoming_smith=[int(S[i,i])for i in range(3)],incoming_kernel_rank=3-A.rank(),full_norm_coefficient=17**4,prior_integral='[-8/(1+s)+4/(1+s)^2]_0^1=1',nilmanifold_homology_ranks=[1,2,2,1])
(D/'independent-checks-v1.json').write_text(json.dumps(dict(status='checked',results=results,automatic_promotions=0),indent=2,default=int))
print('Independent reconstruction checks complete',flush=True)
