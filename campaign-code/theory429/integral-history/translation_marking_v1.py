"""All actual A[3] translations on original compact/residue H3 marking."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
D=Path(__file__).resolve().parent;R=D.parents[2];vs=list(product(range(3),repeat=4));index={v:i for i,v in enumerate(vs)};p=json.load(open(R/'campaign-code/theory428/integral-history/affine-q8-full-output-v1.json'));Q=[matrix(ZZ,r['linear'])for r in p['rows']];Fq=[matrix(ZZ,r['full84'])for r in p['rows']]
Bs=[];Ps=[];Fs=[]
for a in vs:
 B=matrix(ZZ,80,4,lambda j,i:int(vs[j+1][i]<a[i])-int(a[i]>0));P=zero_matrix(ZZ,80)
 for k in range(1,81):
  dest=index[tuple((vs[k][i]+a[i])%3 for i in range(4))]
  if dest:P[dest-1,k-1]=1
  else:
   for j in range(80):P[j,k-1]=-1
 Bs.append(B);Ps.append(P);Fs.append(block_matrix([[identity_matrix(ZZ,4),zero_matrix(ZZ,4,80)],[B,P]]))
count=0
for a in range(81):
 for b in range(81):
  c=index[tuple((vs[a][i]+vs[b][i])%3 for i in range(4))];assert Bs[a]+Ps[a]*Bs[b]==Bs[c] and Ps[a]*Ps[b]==Ps[c];count+=1
K=sum(Bs,zero_matrix(QQ,80,4))/81;assert K==matrix(QQ,80,4,lambda j,i:-QQ(vs[j+1][i])/3)
E=block_matrix([[identity_matrix(QQ,4),zero_matrix(QQ,4,80)],[K,zero_matrix(QQ,80)]]);assert sum(Fs,zero_matrix(QQ,84))/81==E and E*E==E
for iq,q in enumerate(Q):
 assert Fq[iq]*E==E*Fq[iq]
 for ia,a in enumerate(vs):
  qa=index[tuple(int(z%3)for z in q*vector(ZZ,a))];assert Fq[iq]*Fs[ia]==Fs[qa]*Fq[iq]
old=json.load(open(D/'q8-splitting-output-v1.json'));Ki=matrix(ZZ,old['rows'][0]['section_shear']);delta=K-Ki;assert delta!=0 and delta.denominator()==3
# Integral image of E is lattice graph with q in3Z4; compact projection index3^4.
assert matrix(ZZ,[[int(-3*K[j,i])%3 for i in range(4)]for j in range(80)]).change_ring(GF(3)).rank()==4
out=dict(schema='Theory429OriginalTranslationMarking-v1',status='PASS',receiver='Original H3(U,Z), H_i=PD(dx_i), positive puncture spheres S_j with S_0=-sum_jne0 S_j',translation_formula='a in{0,1,2}^4: B_a(j,i)=1[j_i<a_i]-1[0<a_i]; P_a S_j=S_(j+a), with S0 relation',all6561_translation_products=True,all648_Q8_semidirect_squares=True,average_projector_formula='E=[[I4,0],[K,0]], K_(j,i)=-j_i/3',average_denominator=3,projector_rank=4,compact_image_integral_index=81,integral_fixed_lattice='graph(K) over3Z4 in retained compact marking',integral_Q8_shear_not_translation_invariant=True,comparison_denominator=int(delta.denominator()),K=[list(map(str,row))for row in K],difference_from_retained_integral_Q8_shear=[list(map(str,row))for row in delta],guard='Literal homology matrices and rational projector. Root separately supplies complex/MHS variance and algebraicity oftranslations; this computation is not the Hodge proof. Integral Q8 module splitting is distinct from rational translation-invariant splitting.',automatic_promotions=0)
(D/'translation-marking-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');(D/'translation-matrices-v1.json.gz').write_bytes(gzip.compress(json.dumps([dict(a=a,B=[list(map(int,r))for r in B],P=[list(map(int,r))for r in P])for a,B,P in zip(vs,Bs,Ps)],separators=(',',':')).encode(),mtime=0));print('PASS translations6561 Q8squares648 denominator3 index81',flush=True)
