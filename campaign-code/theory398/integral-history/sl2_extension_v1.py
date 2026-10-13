from sage.all import *
from itertools import product
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(5);r=json.load(open(D/'sl2-projective-decomposition-v1.json'));G=[matrix(F,2,2,x)for x in r['group']];key=lambda x:tuple(map(int,x.list()));ix={key(g):i for i,g in enumerate(G)};A=matrix(F,[[1,2],[0,1]]);B=matrix(F,[[1,0],[2,1]]);H=diagonal_matrix(F,[1,-1]);coord=lambda z:vector(F,[z[0,0],z[0,1],z[1,0]])
q=matrix(F,[coord(g*H*g.inverse())for g in G]).transpose();L=lambda g:matrix(F,120,120,{(ix[key(g*h)],j):1 for j,h in enumerate(G)})
E=matrix(F,next(x for x in r['rows']if x['dimension']==10)['basis']);Q=q*E;assert E.rank()==10 and Q.rank()==3
acts=[E.solve_right(L(g)*E)for g in G];assert all(E*a==L(g)*E for g,a in zip(G,acts));gs=[acts[ix[key(g)]]for g in[A,B]]
# Complete endomorphism ring as a linear centralizer in Mat10, then test locality exhaustively.
equations=[]
for a in gs:
 for i,j in product(range(10),repeat=2):
  v=vector(F,100)
  for k in range(10):v[10*i+k]+=a[k,j];v[10*k+j]-=a[i,k]
  equations.append(v)
EB=matrix(F,equations).right_kernel_matrix();ends=[matrix(F,10,10,v)for v in EB.rows()];bad=[];units=0
for c in product(range(5),repeat=len(ends)):
 m=sum((F(a)*e for a,e in zip(c,ends)),matrix.zero(F,10))
 if m.is_invertible():units+=1
 else:bad.append(m)
J=matrix(F,[x.list()for x in bad]).row_space();assert J.cardinality()==len(bad) and all(x**10==0 for x in bad)
for x in ends:
 for y in J.basis():assert vector(F,(x*matrix(F,10,10,y)).list())in J and vector(F,(matrix(F,10,10,y)*x).list())in J
assert 5**len(ends)-len(bad)==units
K=Q.right_kernel_matrix().transpose();section=Q.solve_right(identity_matrix(F,3));assert Q*section==1
rows=[];enc=lambda m:[[int(x)for x in z]for z in m.rows()]
for g,a in zip(G,acts):
 t=matrix(F,[coord(g*x*g.inverse())for x in[H,matrix(F,[[0,1],[0,0]]),matrix(F,[[0,0],[1,0]])]]).transpose();k=K.solve_right(a*K);c=K.solve_right(a*section-section*t);assert K*k==a*K and K*c==a*section-section*t
 rows.append({'g':list(key(g)),'projective_action':enc(a),'kernel_action':enc(k),'target_action':enc(t),'section_defect':enc(c)})
# Cocycle convention c(gh)=K_g c(h)+c(g)T_h, for everypair.
for g,rg in zip(G,rows):
 for h,rh in zip(G,rows):
  rr=rows[ix[key(g*h)]];assert matrix(F,rr['section_defect'])==matrix(F,rg['kernel_action'])*matrix(F,rh['section_defect'])+matrix(F,rg['section_defect'])*matrix(F,rh['target_action'])
# Exact120x120 projection onto P10 through known Re decomposition; complement projective and qzero.
C=diagonal_matrix(F,[2,3]);e=matrix.zero(F,120)
for j,h in enumerate(G):
 for k in range(4):e[ix[key(h*C**k)],j]+=F(4)**-1
other=matrix(F,120,0)
for z in r['rows']:
 if z['dimension']!=10:other=other.augment(matrix(F,z['basis']))
other=other.augment(e.right_kernel_matrix().transpose());U=E.augment(other);assert U.is_invertible() and q*other==0
P=U*diagonal_matrix(F,[1]*10+[0]*110)*U.inverse();assert P*P==P and q*P==q and all(P*L(g)==L(g)*P for g in[A,B]);N=acts[ix[key(A)]]-1;KN=matrix(F,rows[ix[key(A)]]['kernel_action'])-1
(D/'sl2-full-projective-extension-v1.json').write_text(json.dumps(dict(schema='Theory398SL2FullProjectiveExtension-v1',projective_cover_dimension=10,minimal_kernel_dimension=7,projective_complement_dimension=110,fixed_padding_dimension=96,full_kernel_decomposition='Omega(sl2_3) direct_sum P110 direct_sum trivial^96',cover_basis=enc(E),quotient=enc(Q),kernel_basis=enc(K),section=enc(section),regular_projector=enc(P),endomorphism_dimension=int(EB.nrows()),endomorphism_units=units,endomorphism_nonunits=len(bad),radical_dimension=int(J.dimension()),cover_C5_ranks=[int((N**i).rank())for i in range(1,6)],kernel_C5_ranks=[int((KN**i).rank())for i in range(1,6)],all120_actions=rows,all14400_cocycle_identities=True,proof='RightC4averaging is an idempotent inEnd_G(F5[G]), hence its summands are projective. The displayed10summand maps onto the simple adjoint3module. Its complete endomorphism ring has a nilpotent nonunit ideal with fieldquotient, so it is indecomposable; its surjection to the simple target is a projective cover. Exactprojector gives the110projective complement. The saved7x3 section defects and all120actions give the full group extension, with all14400 cocycle identities checked.',guard='All constructions are F5linear on the actualPF diagonal permutation lattice, not positive complex channels. Fullgroup-ring cellular coherence, originalstate/core and integral lifting remain separate.',automatic_promotions=0),indent=2,default=int)+'\n');print('P10 Omega7 P110 triv96; enddim',len(ends),'nonunits',len(bad),'allcocycles',flush=True)
