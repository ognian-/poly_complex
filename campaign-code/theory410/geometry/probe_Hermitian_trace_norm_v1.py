from sage.all import *
from pathlib import Path
import json,time
P=Path(__file__).parent;start=time.time();K=GF(3**6,'a');g=K.multiplicative_generator();c=g**13
M12=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]]);M23=matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]])
M=M12*M23; N=diagonal_matrix(K,[1,g**26,1])*M.apply_map(lambda x:x**27);R=PolynomialRing(K,names=('u','v'));u,v=R.gens();cache={};method={'semisimple':0,'scheme':0,'scalar':0}
def key(M):
 for x in M.list():
  if x:return tuple(a/x for a in M.list())
def slow(N):
 count=0
 for V,extra in [(vector(R,[u,v,1]),[]),(vector(R,[u,1,v]),[v**56]),(vector(R,[1,u,v]),[u**56,v**56])]:
  W=N*V;I=R.ideal([W[i]*V[j]-W[j]*V[i]for i,j in [(0,1),(0,2),(1,2)]]+[sum(x**28 for x in V)]+extra);count+=I.vector_space_dimension()
 return 2-count
def trace(M):
 ky=key(M)
 if ky in cache:return cache[ky]
 N=matrix(K,3,3,ky)
 if N.is_scalar(): val=702;method['scalar']+=1
 else:
  count=0;semi=True
  for f,m in N.charpoly().factor():
   if f.degree()==1:L=K;lam=-f[0]
   else:L=K.extension(f,'b');lam=L.gen()
   NN=N.change_ring(L);V=(NN-lam).right_kernel();dim=V.dimension()
   if dim!=m:semi=False;break
   if dim==1:
    v0=V.basis()[0];count+=f.degree()*int(sum(q**28 for q in v0)==0)
   elif dim==2:count+=28*f.degree()
   else:raise AssertionError('scalar escaped')
  if semi:val=2-count;method['semisimple']+=1
  else:val=slow(N);method['scheme']+=1
 cache[ky]=val;return val
Gp=[diagonal_matrix(K,[g**(728//4*i),g**(728//14*j),1])for i in range(4)for j in range(14)];Hq=[diagonal_matrix(K,[g**(728//14*i),g**(728//7*j),1])for i in range(14)for j in range(7)]
s=0
for i,G in enumerate(Gp):
 for H in Hq:s+=trace(G*M.inverse()*H*N)
 if i%14==0:print('mixed',i,'cache',len(cache),'seconds',time.time()-start,flush=True)
# Independent exact scheme controls of the new fast trace rule.
controls=[]
for ky in list(cache)[:8]:
 A=matrix(K,3,3,ky)
 if A.is_scalar():continue
 val=slow(A);assert val==cache[ky];controls.append(val)
G=matrix(QQ,[[36,QQ(s)/2],[QQ(s)/2,36]]);assert G.det()>=0
out={'schema':'Theory410HermitianTwistedTraceNorm-v1','literal_maps':'F_M and F_N for N=diag(1,g26,1)*M^(27); psi under j identification is(F_M+F_N)/2, retaining q^(27)=−q onJacobians','half_map_sum_norm':str((QQ(72)+s)/4),'mixed_H1_trace':int(s),'half_trace_pairing':str(QQ(s)/2),'two_map_Rosati_Gram':[list(map(str,r))for r in G.rows()],'determinant':str(G.det()),'rank':int(G.rank()),'method':'Lefschetz intersection trace on all56x98 deck products, eigenspace fixed-point count for semisimple matrices; exact nilpotent fixed schemes for others.','method_counts':method,'new_fast_method_exact_scheme_controls':controls,'full_quaternionic_composition':False,'saturated_integral_Hom':False,'CRT2_5_delta7':False,'automatic_promotions':0,'seconds':time.time()-start};(P/'Hermitian-twisted-trace-norm-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS mixedGram',G,flush=True)
