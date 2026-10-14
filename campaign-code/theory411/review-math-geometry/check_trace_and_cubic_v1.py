"""Selective independent reconstruction of changed finite-field trace and cubic component."""
from sage.all import *
from pathlib import Path
from itertools import combinations
import json,time
D=Path(__file__).parent;start=time.time();out={'schema':'Theory411IndependentTraceCubicReview-v1','automatic_promotions':0}
K=GF(3**6,'a');g=K.multiplicative_generator();c=g**13
M=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]])*matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]])
L=diagonal_matrix(K,[1,g**26,1]);U=M;V=L*M.apply_map(lambda a:a**3)
R=PolynomialRing(K,names=('x','y','z'));xyz=R.gens();F=sum(x**28 for x in xyz);cache={};methods={'scalar':0,'semisimple':0,'projective_fixed_scheme':0}
def tr(A):
 first=next(x for x in A.list()if x);key=tuple(x/first for x in A.list())
 if key in cache:return cache[key]
 A=matrix(K,3,3,key)
 if A.is_scalar():res=702;methods['scalar']+=1
 else:
  count=0;semisimple=True
  for factor,mul in A.charpoly().factor():
   if factor.degree()==1:E=K;lam=-factor[0]
   else:E=K.extension(factor,'b');lam=E.gen()
   space=(A.change_ring(E)-lam).right_kernel()
   if space.dimension()!=mul:semisimple=False;break
   if mul==1:count+=factor.degree()*int(sum(x**28 for x in space.basis()[0])==0)
   elif mul==2:count+=28*factor.degree()
   else:raise AssertionError('scalar case')
  if semisimple:methods['semisimple']+=1
  else:
   # One projective homogeneous fixed scheme; Hilbert polynomial removes irrelevant-supported terms.
   X=vector(R,xyz);Y=A*X;I=R.ideal([X[i]*Y[j]-X[j]*Y[i]for i,j in combinations(range(3),2)]+[F]);hp=I.hilbert_polynomial();assert hp.degree()<=0
   count=ZZ(hp);methods['projective_fixed_scheme']+=1
  res=2-count
 cache[key]=res;return res
P=[diagonal_matrix(K,[g**(182*i),g**(52*j),1])for i in range(4)for j in range(14)]
Q=[diagonal_matrix(K,[g**(52*i),g**(104*j),1])for i in range(14)for j in range(7)]
Ui=U.inverse();total=sum(tr(G*Ui*H*V)for G in P for H in Q);assert total==-12
out['trace']={'component_pair':[0,1],'term':'M versus L*M^3','sum':int(total),'group_terms':len(P)*len(Q),'distinct_projective_matrices':len(cache),'methods':methods,'remaining_trace_terms':'Other11 numerical totals source-code audited and pinned, not independently replayed.'}
print('PASS independently reconstructed trace',total,time.time()-start,flush=True)
# Verify actual cubic linkage and smoothness with all Jacobian minors.
p=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,6,'x');x=R.gens();F=R(p['integral_cubic']);S=R.ideal([R(z)for z in p['scroll_ideal']]);qs=list(S.gens())[1:]
Q=F.reduce(R.ideal(qs).groebner_basis())//x[5];T=R.ideal(qs+[Q]);I=R.ideal([F,qs[0],qs[1]]);B=R.ideal([x[0],x[1],F])
assert I==S.intersection(T).intersection(B) and F in T
assert 2*T.hilbert_polynomial().leading_coefficient()==6
J=matrix(R,[[f.derivative(v)for v in x]for f in T.gens()]);sing=T+R.ideal([J.matrix_from_rows_and_columns(a,b).det()for a in combinations(range(4),3)for b in combinations(range(6),3)])
assert sing.dimension()==0 and T.quotient(R.ideal(x[5]))==T
assert not any(R(f).degree()==1 for f in T.groebner_basis())
out['cubic']={'smooth_projectively':True,'degree':6,'height':3,'no_linear_equations':True,'non_CI_proof':'A codimension-three projective complete intersection without a linear equation has degree at least8; this smooth surface has degree6.','class':'3h^2-S','decomposition':'(F,q0,q1)=I_S intersect I_T intersect (F,x0,x1)','no_outside_span_claim':True}
out['elapsed_seconds']=time.time()-start
(D/'trace-cubic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS literal cubic component',time.time()-start,flush=True)
