"""Close the actual three-periodic normal direction, keeping integral H1."""
from pathlib import Path
from itertools import product
import json,sys
from sage.all import QQ,ZZ,matrix,vector,gcd
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).with_name('experiments')
sys.path.insert(0,str(ROOT/'campaign-code/theory391/root'))
from adjacent_cube_gluing_v1 import C,cells,differential,homology,enc

def basis(labels,axes,origin,mode):
 normal=('v0','v1','v2','e0','e1','e2') if mode=='tangential' else (('v0','d0','d1','e0','e1','z') if mode=='primitive' else ('a3','d0','d1','e0','e1','z'))
 tang=('v0','d','e') if mode=='primitive' else ('a','d','e')
 words=list(product(normal,*[tang for _ in axes[1:]]));ix={c:i for i,c in enumerate(labels)};A=matrix(ZZ,len(labels),len(words))
 def choices(s,first):
  if first:
   if s=='a3':return [(i,False,1) for i in range(3)]
   if s=='z':return [(i,True,1) for i in range(3)]
   if s[0]=='v':return [(int(s[1]),False,1)]
   if s[0]=='e':return [(int(s[1]),True,1)]
   k=int(s[1]);return [(k,False,-1),(k+1,False,1)]
  return [(0,True,1)] if s=='e' else ([(0,False,1)] if s=='v0' else [(0,False,-1 if s=='d' else 1),(1,False,1)])
 for j,w in enumerate(words):
  for combo in product(*[choices(s,i==0) for i,s in enumerate(w)]):
   o=list(origin);face=[];coef=1
   for ax,(pos,edge,c) in zip(axes,combo):
    o[ax]=(o[ax]+pos)%3;coef*=c
    if edge:face.append(ax)
   A[ix[len(face),C.cell_address(tuple(o),tuple(face))],j]+=coef
 return A,words

def run(axes,origin):
 n=len(axes);pieces=[]
 for k in range(3):
  o=list(origin);o[axes[0]]=(o[axes[0]]+k)%3;pieces.append(cells(C.cell_address(tuple(o),tuple(axes)),n))
 labels=sorted(set.union(*pieces));D=differential(labels);assert len(labels)==6*3**(n-1);assert homology(D,labels)==[1,1]+[0]*(n-1)
 A,words=basis(labels,axes,origin,'tangential');inv=A.change_ring(QQ).inverse();levels=[max([j for j,s in enumerate(w) if j and s!='a'],default=0) for w in words]
 checks=[]
 for lev in range(n):
  E=A*matrix.diagonal(QQ,[int(k<=lev) for k in levels])*inv;assert E*E==E and E*D==D*E
  checks.append(dict(level=lev,rank=int(E.rank()),chain_commutes=True))
 prim,pw=basis(labels,axes,origin,'primitive');normal,nw=basis(labels,axes,origin,'global');assert abs(prim.det())==1
 # Tangential/normal modes leave z; integral homology computed by exact kernel
 # plus saturated image index in each actual chain module.
 def hindices(B,ww):
  Db=B.inverse()*D*B;assert Db.denominator()==1
  ds=[labels[i][0] for i in range(len(labels))];ans=[]
  for k in [0,1]:
   cols=[j for j in range(B.ncols()) if any(B[i,j] for i,d in enumerate(ds) if d==k)]
   K=(D*B.matrix_from_columns(cols)).change_ring(ZZ).right_kernel().basis_matrix().transpose();Z=B.matrix_from_columns(cols)*K
   if k==0:vals=[sum(Z[i,j] for i,d in enumerate(ds) if d==0) for j in range(Z.ncols())]
   else:
    # Integral coordinate period: cross the normal cut at origin+2.
    vals=[sum(Z[i,j] for i,(deg,a) in enumerate(labels) if deg==1 and C.decode_cell(deg,a)[1]==(axes[0],) and C.decode_cell(deg,a)[0][axes[0]]==(origin[axes[0]]+2)%3) for j in range(Z.ncols())]
   ans.append(abs(int(gcd(vals))))
  return ans
 tangidx=hindices(A,words);normalidx=hindices(normal,nw);primidx=hindices(prim,pw)
 assert tangidx==[2**(n-1)]*2 and normalidx==[3*2**(n-1),2**(n-1)] and primidx==[1,1]
 exponent=6*(n-1)*3**(n-2) if n>1 else 0
 assert abs(A.det())==2**exponent and abs(normal.det())==3**(3**(n-1))*2**exponent
 # Integral primitive contraction to normal circle, retaining chosen vertex.
 pl=[max([j for j,s in enumerate(w) if j and s!='v0'],default=0) for w in pw];P=prim*matrix.diagonal(ZZ,[int(k==0) for k in pl])*prim.inverse();assert P.denominator()==1 and P*D==D*P
 z=matrix(ZZ,len(labels),1)
 for k in range(3):
  o=list(origin);o[axes[0]]=(o[axes[0]]+k)%3;z[labels.index((1,C.cell_address(tuple(o),(axes[0],)))),0]=1
 assert D*z==0 and P*z==z
 # An endpoint average from successive local cubes still conflicts on a face.
 left=vector(QQ,len(labels));right=vector(QQ,len(labels))
 for j in range(2):
  for arr,shift in [(left,0),(right,1)]:
   o=list(origin);o[axes[0]]=(o[axes[0]]+j+shift)%3;arr[labels.index((0,C.cell_address(tuple(o),())))]+=QQ(1)/2
 assert left!=right
 return dict(axes=axes,origin=origin,cell_count=len(labels),cells=[list(x) for x in labels],boundary=enc(D),homology=[1,1]+[0]*(n-1),tangential_scales=checks,tangential_lattice_index=str(abs(A.det())),normal_average_lattice_index=str(abs(normal.det())),tangential_H0_H1_indices=tangidx,normal_average_H0_H1_indices=normalidx,primitive_H0_H1_indices=primidx,primitive_change_basis=enc(prim),primitive_integral_projection=enc(P),retained_primitive_normal_cycle=enc(z),local_full_average_face_defect=list(map(str,left-right)))
def main():
 rows=[run(list(range(n)),[0,0,0,0]) for n in [1,2,3]]+[run([1,3],[2,2,1,2])]
 out=dict(schema='Theory392PeriodicScaleGluing-v1',automatic_promotions=0,rows=rows,guards=['Actual three-edge periodic addressed subcomplex, not a circle inferred from binary terminology.','Asymmetric primitive integral repair retains a base vertex and is not normalized Haar averaging.','Full85/95 geometric attachment remains a separate receiver adapter.'])
 (OUT/'periodic-scale-gluing-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print([(r['cell_count'],r['homology'],r['tangential_H0_H1_indices'],r['normal_average_H0_H1_indices']) for r in rows])
if __name__=='__main__':main()
