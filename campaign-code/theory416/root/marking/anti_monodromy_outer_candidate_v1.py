"""Numerical proposals for exact geometric monodromy; no path certification."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,cmath
import numpy as np
D=Path(__file__).parent
sp=D/'anti-family-specialization-v1.json';spec=json.load(open(sp))
initial=np.array([[complex(float(x),float(y)) for x,y in z['centers']] for z in spec['parameters']])
block_indices=[];blocks=[]
for r,b,c,g in initial:
 hits=[i for i,(rr,bb) in enumerate(blocks) if abs(r-rr)<1e-9 and abs(b-bb)<1e-9]
 if not hits:hits=[len(blocks)];blocks.append((r,b))
 block_indices.append(hits[0])
assert len(blocks)==16
def scale(r,b):
 l=r*r+1/(r*r);e=(b**3-6*b*b+(6+3*l)*b-8)/(2*(l-2))
 return r**5/(2*e-3*b)
def quartic(r):
 l=r*r+1/(r*r)
 return [1,-8,6*l+12,-8*l-16,-3*l*l+4*l+20]
cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))
old=json.load(open('campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json'))
indices=list(range(114))+list(range(174,180));A=matrix(QQ,[old['NS_class_matrix'][i] for i in indices]);G=matrix(ZZ,cat['primitive_NS_Gram'])
results=[]
for center in [2]:
 vertices=[2+0j,2+2j,-2+2j,-2-2j,2-2j,2+0j]
 current=list(blocks);logs=np.zeros(16,dtype=complex);steps=0;smallest_ratio=1e99
 for a0,a1 in zip(vertices,vertices[1:]):
  n=int(np.ceil(abs(a1-a0)/.005))
  for k in range(1,n+1):
   prev=a0+(a1-a0)*(k-1)/n;a=a0+(a1-a0)*k/n
   following=[]
   for j,(r,b) in enumerate(current):
    rn=r*cmath.sqrt(a/prev)
    choices=np.roots(quartic(rn));ordered=sorted(choices,key=lambda z:abs(z-b));bn=complex(ordered[0])
    smallest_ratio=min(smallest_ratio,abs(ordered[1]-b)/max(abs(bn-b),1e-300))
    ratio=scale(rn,bn)/scale(r,b);logs[j]+=cmath.log(ratio);following.append((rn,bn))
   current=following;steps+=1
 final=[]
 for i,(r,b,c,g) in enumerate(initial):
  j=block_indices[i];rr,bb=current[j];final.append([rr,bb,c*cmath.exp(logs[j]/3),g*cmath.exp(logs[j]/2)])
 perm=[];errors=[]
 for row in final:
  ds=[max(abs(a-b)/(1+abs(b)) for a,b in zip(row,other)) for other in initial]
  j=int(np.argmin(ds));assert ds[j]<1e-6,(center,len(perm),min(ds));perm.append(j);errors.append(ds[j])
 assert len(set(perm))==96
 images=[]
 for index in indices:
  if index<96:image=perm[index]
  elif center==2:
   if 96<=index<102:image=96+3*((index-96)//3)+(index-96+1)%3
   elif 174<=index<180:image=174+3*((index-174)//3)+(index-174+1)%3
   else:image=index
  elif center in [1,-1]:
   group=0 if center==1 else 1
   if 96+3*group<=index<99+3*group:image=96+3*group+(index-96-3*group+1)%3
   elif 174+3*group<=index<177+3*group:image=174+3*group+(index-174-3*group+1)%3
   else:image=index
  else:image=index
  images.append(image)
 target=matrix(QQ,[old['NS_class_matrix'][i] for i in images]);M=A.solve_right(target)
 assert A*M==target and M*G*M.T==G
 integral=all(x in ZZ for x in M.list())
 results.append(dict(center=center,vertices=[[z.real,z.imag] for z in vertices],steps=steps,minimum_nearest_root_ratio=smallest_ratio,maximum_endpoint_matching_error=max(errors),anti_conic_permutation=perm,all_catalog_indices=indices,all_catalog_images=images,NS18_matrix=[[str(v) for v in row] for row in M],integral_full_NS=integral,characteristic_polynomial=str(M.charpoly()),matrix_order=int(Permutation([indices.index(i)+1 for i in images]).order())))
 print('candidate',center,'integer',integral,'character',M.charpoly(),flush=True)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
o=dict(schema='Theory416AntiConicMonodromyOuterCandidates-v1',status='NUMERICAL_PATH_PROPOSALS_WITH_EXACT_LATTICE_CHECKS',automatic_promotions=0,pins=[pin(sp),pin(__file__)],initial_block_count=16,results=results,guard='Exact matrix integrality/isometry does not certify proposed paths. Interval/Rouche continuation remains required before geometric monodromy promotion.')
(D/'anti-monodromy-outer-candidate-v1.json').write_text(json.dumps(o,indent=2)+'\n')
