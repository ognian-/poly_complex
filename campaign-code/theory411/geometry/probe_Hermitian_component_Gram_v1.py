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

# Actual three Galois-conjugate components, identified with E using j.
LL=diagonal_matrix(K,[1,g**26,1])
terms=[[M,LL*M.apply_map(lambda z:z**27)],[LL*M.apply_map(lambda z:z**3),M.apply_map(lambda z:z**81)],[M.apply_map(lambda z:z**9),LL*M.apply_map(lambda z:z**243)]]
rows=[];Gram=15*identity_matrix(QQ,3)
for a,b in [(0,1),(0,2),(1,2)]:
 vals=[]
 for U in terms[a]:
  for V in terms[b]:
   total=0;Ui=U.inverse()
   for G in Gp:
    for H in Hq: total+=trace(G*Ui*H*V)
   vals.append(int(total))
   print('pair',a,b,'part',len(vals),'trace',total,'seconds',time.time()-start,flush=True)
 pairing=QQ(sum(vals))/8;Gram[a,b]=Gram[b,a]=pairing
 rows.append({'component_pair':[a,b],'four_integral_H1_traces':vals,'Rosati_real_pairing':str(pairing)})
assert Gram.is_positive_definite()
# Every nonzero real part certifies nonzero quaternionic cross composition.
nonzero=any(Gram[a,b] for a in range(3)for b in range(a))
controls=[]
for ky in list(cache)[-8:]:
 A=matrix(K,3,3,ky)
 if not A.is_scalar():
  slowval=slow(A);assert slowval==cache[ky];controls.append(slowval)
out={'schema':'Theory411ActualTwistedTracePolarization-v1','actual_source':'J7/F3','actual_target':'Res_F27/F3(Eprime), Eprime:y²=x³+x','completed_diagonal_norm_input':15,'components':'j^-1 psi_i=(F_Ai+F_Bi)/2, with(A0,B0)=(M,L M27),(A1,B1)=(L M3,M81),(A2,B2)=(M9,L M243)','rows':rows,'real_Rosati_Gram':[list(map(str,r))for r in Gram],'real_Gram_det':str(Gram.det()),'nonzero_cross_composition':bool(nonzero),'full_quaternionic_polarization_matrix':False,'degree_exact':None,'degree_upper_bound':3375,'strict_upper_bound_if_nonzero_cross':bool(nonzero),'degree_bound_proof':'Moore-Hadamard for positive quaternionic Hermitian f fdagger with diagonal15 gives deg(f)<=15³; equality forces all offdiagonal compositions0. A nonzero scalar trace disproves equality. Odddegree remains inherited.','hostile':'Replacing f fdagger by15I discards the newly evaluated cross composition; scalarrealGram is not the quaternionicmatrix and itsdeterminant isnotdeg(f).','controls':controls,'source_scope':'Actual finite-field correspondence intersection calculation, no imported complex singular-value formula','remaining':'Other quaternionic components, exactodddegree, expandedrationalhalfmap, delta7andoriginalNS/statecomparison','seconds':time.time()-start,'automatic_promotions':0}
(P/'Hermitian-Galois-component-Gram-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualGaloiscomponentGram',Gram,flush=True)
