from sage.all import *
from pathlib import Path
from collections import Counter
import json,time
D=Path(__file__).resolve().parent;start=time.time();K=GF(3**6,'a');g=K.multiplicative_generator();c=g**13
A=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]]);B=matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]])
M=A*B;MD=M*diagonal_matrix(K,[g**416,1,1]);N=M*A
names=['M','MD','N'];maps=[M,MD,N]
Gp=[diagonal_matrix(K,[g**(182*a),g**(52*b),1])for a in range(4)for b in range(14)]
Gq=[diagonal_matrix(K,[g**(52*a),g**(104*b),1])for a in range(14)for b in range(7)]
R=PolynomialRing(K,names=('u','v'));u,v=R.gens();cache={};methods=Counter();controls=[]
def scheme_length(T):
 # Reverse the author's affine chart ordering; thicken by 64 (> plane degree28 * quadratic fixed locus degree2).
 total=0
 for point,cut in [(vector(R,[1,u,v]),[]),(vector(R,[u,1,v]),[u**64]),(vector(R,[u,v,1]),[u**64,v**64])]:
  image=T*point
  equations=[image[i]*point[j]-image[j]*point[i]for i,j in [(0,1),(1,2),(0,2)]]
  I=R.ideal(equations+[sum(t**28 for t in point)]+cut)
  total+=I.vector_space_dimension()
 return total

def trace(T):
 # Normalize by the last nonzero coefficient rather than the first.
 divisor=next(a for a in reversed(T.list())if a)
 key=tuple(t/divisor for t in T.list())
 if key in cache:return cache[key]
 T=matrix(K,3,3,key)
 if T.is_scalar():answer=702;methods['identity']+=1
 else:
  fixed=0;semisimple=True
  for factor,mult in T.charpoly().factor():
   if factor.degree()==1:field=K;ev=-factor[0]
   else:field=K.extension(factor,'e');ev=field.gen()
   space=(T.change_ring(field)-ev*identity_matrix(field,3)).right_kernel()
   if space.dimension()!=mult:semisimple=False;break
   if mult==1:
    v0=space.basis()[0];fixed+=factor.degree()*int(sum(a**28 for a in v0)==0)
   else:
    assert mult==2 and factor.degree()==1
    bs=matrix(K,space.basis());restricted=bs*bs.apply_map(lambda h:h**27).transpose()
    assert restricted.det()!=0
    fixed+=28
  if not semisimple:
   fixed=scheme_length(T);methods['full_nonsemisimple_scheme']+=1
  else:methods['tame_eigenspaces']+=1
  answer=2-fixed
  # Spread independent scheme controls through the unique matrix stream.
  if semisimple and (len(cache)%137==0) and len(controls)<48:
   exact=2-scheme_length(T);assert exact==answer
   controls.append({'matrix_index':len(cache),'trace':int(answer),'matrix':list(map(str,T.list()))})
 cache[key]=answer
 return answer
sums={}
for i in range(3):
 for j in range(i,3):
  left=maps[i].inverse();right=maps[j]
  total=sum(trace(P*left*Q*right)for P in Gp for Q in Gq)
  sums[names[i]+','+names[j]]=int(total)
  print('Rosati trace',names[i],names[j],total,'seconds',time.time()-start,flush=True)
expected={'M,M':72,'M,MD':-12,'M,N':-12,'MD,MD':72,'MD,N':36,'N,N':120}
assert sums==expected
pairings={k:QQ(v)/2 for k,v in sums.items()}
eta=QQ(1)/4*(pairings['M,M']+pairings['MD,MD']+2*pairings['M,MD'])+pairings['N,N']-(pairings['M,N']+pairings['MD,N'])
assert eta==63
out={'schema':'Theory406IndependentRosati-v1','actual_field_modulus':str(K.modulus()),'maps':'M=M12M23; MD=M diag(g416,1,1); N=M12M23M12','all_six_pair_H1_traces':sums,'half_trace_pairings':{k:str(v)for k,v in pairings.items()},'scalar_eta':int(eta),'unique_projective_matrices':len(cache),'methods':dict(methods),'independent_reversed_chart_controls':controls,'scheme_nilpotent_cutoff':64,'seconds':time.time()-start,'automatic_promotions':0,'qualification':'Complete actual pairings independently recomputed. Scalar End(E) conclusion uses the symmetric Rosati part; no full quaternionic Hom classification.'}
(D/'independent-Rosati-v1.json').write_text(json.dumps(out,indent=2)+'\n')
