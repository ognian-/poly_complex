from pathlib import Path
from itertools import product
from collections import deque
from sage.all import matrix,vector,ZZ
import json
D=Path(__file__).parent
G=[(a,b,c,d)for a,b,c,d in product(range(5),repeat=4)if(a*d-b*c)%5==1];I=(1,0,0,1);S=(0,4,1,0);T=(1,1,0,1);A=(2,0,0,3)
def mul(g,h):a,b,c,d=g;e,f,k,l=h;return((a*e+b*k)%5,(a*f+b*l)%5,(c*e+d*k)%5,(c*f+d*l)%5)
def inv(g):a,b,c,d=g;return(d,-b%5,-c%5,a)
def cyclic(g):
 H=[I];v=g
 while v!=I:H.append(v);v=mul(v,g)
 return H
def cosets(H):
 cs={tuple(sorted(mul(g,h)for h in H))for g in G};return sorted(cs)
E=cosets(cyclic(mul(S,S)));V4=cosets(cyclic(S));V6=cosets(cyclic(mul(S,T)));V=V4+V6
lookup4={x:i for i,c in enumerate(V4)for x in c};lookup6={x:i+len(V4)for i,c in enumerate(V6)for x in c};d=matrix.zero(ZZ,len(V),len(E))
for j,c in enumerate(E):d[lookup4[c[0]],j]=-1;d[lookup6[c[0]],j]=1
K=d.right_kernel_matrix().row_module().basis_matrix();assert K.nrows()==11 and d.rank()==49
L={};R={}
for g in G:
 perm=[E.index(tuple(sorted(mul(g,x)for x in c)))for c in E];M=matrix(ZZ,len(E),len(E),{(perm[j],j):1 for j in range(len(E))});J=matrix(ZZ,[K.row_module().coordinate_vector(M*v)for v in K.rows()]).transpose();L[g]=J;R[g]=J.inverse().transpose()
assert all(R[mul(g,h)]==R[g]*R[h]for g in[S,T,A]for h in[S,T,A]);Id=matrix.identity(ZZ,11)
words={I:[]};todo=deque([I])
while todo:
 g=todo.popleft()
 for i,h in enumerate([S,T]):
  k=mul(g,h)
  if k not in words:words[k]=words[g]+[i+1];todo.append(k)
assert len(words)==120

def fox(word,gens):
 blocks=[matrix.zero(ZZ,11)for g in gens];g=I
 for a in word:
  j=abs(a)-1
  if a>0:blocks[j]+=R[g];g=mul(g,gens[j])
  else:g=mul(g,inv(gens[j]));blocks[j]-=R[g]
 return matrix.block([blocks]),g

def homology(gens,rels):
 d1=matrix.block([[R[g]-Id]for g in gens]);blocks=[]
 for word in rels:
  F,g=fox(word,gens);assert g==I and F*d1==0;blocks.append(F)
 d2=matrix.block([[F]for F in blocks]);Z=d1.transpose().right_kernel_matrix().row_module().basis_matrix();Q=matrix(ZZ,[Z.row_module().coordinate_vector(row)for row in d2.rows()]).transpose();S,U,V=Q.smith_form();h0=d1.transpose().smith_form()[0]
 return dict(d1=d1,d2=d2,Z=Z,Q=Q,U=U,S=S,h1free=Z.nrows()-Q.rank(),h1tors=[abs(int(x))for x in S.diagonal()if abs(x)>1],h0free=11-d1.rank(),h0tors=[abs(int(x))for x in h0.diagonal()if abs(x)>1])
# Presentation SL2(F5): s4=t5=1,(st)^3=s2. Actual right coefficient action is N_ab fromBassSerre.
g=homology([S,T],[[1]*4,[2]*5,[1,2]*3+[-1,-1]])
b=homology([A,T],[[1]*4,[2]*5,[1,2,-1]+[-2]*4])
F=matrix.block([[fox(words[A],[S,T])[0]],[fox([2],[S,T])[0]]]);assert F*g['d1']==b['d1']
H=matrix(ZZ,[g['Z'].row_module().coordinate_vector(row*F)for row in b['Z'].rows()]).transpose();assert H.nrows()==g['Z'].nrows()
smith_map=g['U']*H*b['U'].inverse(); bi=[i for i,x in enumerate(b['S'].diagonal())if abs(x)>1];gi=[i for i,x in enumerate(g['S'].diagonal())if abs(x)>1]; induced=[[int(smith_map[i,j]%abs(g['S'][i,i]))for j in bi]for i in gi]
# Source boundaries map to actual target boundaries, with integral lattice membership.
for row in b['d2'].rows():assert row*F in g['d2'].row_module()
enc=lambda M:list(map(lambda r:list(map(int,r)),M.rows()))
rows=[]
for name,obj in [('B_F5',b),('SL2_F5',g)]:rows.append(dict(group=name,H0_free=obj['h0free'],H0_torsion=obj['h0tors'],H1_free=obj['h1free'],H1_torsion=obj['h1tors'],d1=enc(obj['d1']),d2=enc(obj['d2']),kernel_basis=enc(obj['Z']),relation_coordinates=enc(obj['Q']),smith=enc(obj['S'])))
out=dict(schema='Theory394ActualSL2CoefficientModule-v1',tests=[4],source_actions=[20],source='A=Z,p5, N=Gamma(5); no claim for arbitrarynumberfieldSintegers.',N_abelianization_rank=11,BassSerre_counts=[50,60],BassSerre_boundary=enc(d),N_module_basis=enc(K),coefficient_actions={name:enc(R[h])for name,h in [('s',S),('t',T),('a',A)]},right_module_convention='R(g)=L(g^-1)^transpose; rowchainsm·g=mR(g). Foxprefixderivativesmake d2d1zero.',homology=rows,inclusion_word_A=words[A],chain1_inclusion=enc(F),cycle_coordinate_inclusion=enc(H),induced_torsion_map=induced,torsion_source_indices=bi,torsion_target_indices=gi,trivial_coefficient_UCT={'B_H1':'Z/4','SL2_H1':'0','B_H2_F2_Tor_contribution':'F2','SL2_H2_F2_Tor_contribution':'0'},source_endpoint_scope='This computes actualE2_(1,1) coefficientmodulemaps forA=Z,p5. E2_(3,0) integral groupH3/incomingd2 still required toidentifythewholecokernel; pprimaryisomorphismdoesnot supplyprime-to5 parts.',automatic_promotions=0)
(D/'sl2-actual-module-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2,default=int)+'\n');print([(r['group'],r['H0_torsion'],r['H1_torsion'],r['H1_free'])for r in rows],flush=True)
