from sage.all import *
import json,pathlib,time
P=pathlib.Path(__file__).parent;K=GF(3**6,'a');g=K.multiplicative_generator();c=g**13
M12=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]]);M23=matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]])
R=PolynomialRing(K,names=('u','v'));u,v=R.gens(); eye=identity_matrix(K,3);cache={}; hist={}
def key(M):
 for x in M.list():
  if x:return tuple(M.list()[i]/x for i in range(9))
def trace(M):
 ky=key(M)
 if ky in cache:return cache[ky]
 N=matrix(K,3,3,ky)
 if N.is_scalar():val=702
 else:
  lens=[]
  for V,extra in [(vector(R,[u,v,1]),[]),(vector(R,[u,1,v]),[v**56]),(vector(R,[1,u,v]),[u**56,v**56])]:
   W=N*V;E=[W[i]*V[j]-W[j]*V[i] for i,j in [(0,1),(0,2),(1,2)]]+[sum(x**28 for x in V)]+extra
   I=R.ideal(E); gb=I.groebner_basis();n=I.vector_space_dimension();assert n>=0;lens.append(int(n))
  val=2-sum(lens);hist[str(lens)]=hist.get(str(lens),0)+1
 cache[ky]=val;return val
Gp=[diagonal_matrix(K,[g**(728//4*i),g**(728//14*j),1])for i in range(4)for j in range(14)]
Hq=[diagonal_matrix(K,[g**(728//14*i),g**(728//7*j),1])for i in range(14)for j in range(7)]
rows=[];start=time.time()
for mi,M in enumerate([M12,M23,M12*M23,M23*M12,M12*M23*M12]):
 miinv=M.inverse();s=0
 for i,G in enumerate(Gp):
  for H in Hq:s+=trace(G*miinv*H*M)
  if i%14==0:print(mi,i,'cache',len(cache),'seconds',time.time()-start,flush=True)
 assert s%2==0 and s>=0
 # p* andq* are integral; TrE(F Fdag)=s, degreequadraticnorm=s/2.
 rows.append({'matrix_index':mi,'composition_H1_trace':int(s),'Rosati_norm_scalar':int(s//2),'hom_zero_iff_norm_zero':s==0,'CRT_coprime10':gcd(s//2,10)==1})
 print('RESULT',rows[-1],flush=True)
out={'schema':'Theory401HermitianCompositionDegree-v1','method':'Exact scheme-theoretic fixed loci of all tame-cover double-coset product automorphisms; Lefschetz trace 2-length, identity702. Three disjoint projective charts retain nilpotents to degree56, the Bezout bound from a nonzero quadratic minor and degree28 curve.','p_degree':56,'q_degree':98,'source_H1_dimension':702,'rows':rows,'unique_automorphisms_checked':len(cache),'fixed_scheme_length_histogram':hist,'automatic_promotions':0,'remaining':'Integral Hom basis, exact cross-compositions and target CRT/delta7 constraints are not inferred from scalar norms.'};(P/'hermitian-composition-degrees-v1.json').write_text(json.dumps(out,indent=2)+'\n')
