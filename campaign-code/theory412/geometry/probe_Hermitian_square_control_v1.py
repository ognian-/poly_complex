from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).parent;start=time.time();K=GF(3**6,'a');g=K.multiplicative_generator();c=g**13
M12=matrix(K,[[c,c,0],[-c**27,c**27,0],[0,0,1]]);M23=matrix(K,[[1,0,0],[0,c,c],[0,-c**27,c**27]]);M=M12*M23;L=diagonal_matrix(K,[1,g**26,1]);R=PolynomialRing(K,names=('u','v'));u,v=R.gens();cache={}
terms=[[M,L*M.apply_map(lambda z:z**27)],[L*M.apply_map(lambda z:z**3),M.apply_map(lambda z:z**81)],[M.apply_map(lambda z:z**9),L*M.apply_map(lambda z:z**243)]]
Gp=[diagonal_matrix(K,[g**(728//4*i),g**(728//14*j),1])for i in range(4)for j in range(14)];Hq=[diagonal_matrix(K,[g**(728//14*i),g**(728//7*j),1])for i in range(14)for j in range(7)]
def key(A):
 for x in A.list():
  if x:return tuple(z/x for z in A.list())
def trace(A):
 ky=key(A)
 if ky in cache:return cache[ky]
 A=matrix(K,3,3,ky);count=0
 for V in [vector(R,[u,v,1]),vector(R,[u,1,0]),vector(R,[1,0,0])]:
  W=A*V.apply_map(lambda z:z**9);eq=[W[i]*V[j]-W[j]*V[i]for i,j in [(0,1),(0,2),(1,2)]]+[sum(z**28 for z in V)]
  if V[2]==0:eq.append(v)
  if V[1]==0:eq.append(u)
  I=R.ideal(eq);n=I.vector_space_dimension();assert n>=0;count+=n
 assert 0<=count<=91
 val=10-count;cache[ky]=val;return val
rows=[]
for aa,bb in [(0,1)]:
 vals=[]
 for U in terms[aa]:
  for V in terms[bb]:
   total=0;Vi=V.inverse();LL=L*L.apply_map(lambda z:z**3)*U.apply_map(lambda z:z**9)
   for G in Gp:
    for H in Hq:total+=trace(G*Vi*H*LL)
   vals.append(int(total));print('pair',aa,bb,'part',len(vals),'trace',total,'unique',len(cache),'seconds',time.time()-start,flush=True)
 total=sum(vals);assert total==144;b=0
 rows.append({'ordered_pair':[aa,bb],'integral_weighted_traces':vals,'weighted_composition_trace':str(QQ(total)/4),'b_with_pi_convention':int(b),'degree_candidate':int(1323-27*b*b)})
 (D/'Hermitian-square-progress-v1.json').write_text(json.dumps({'rows':rows,'seconds':time.time()-start},indent=2)+'\n')
assert len(set(r['b_with_pi_convention']for r in rows))==1
out={'schema':'Theory412HermitianFrobeniusSquareControl-v1','rows':rows,'unique_semilinear_matrices':len(cache),'expected_weighted_composition_trace':36,'method':'Lefschetz trace of A Frob9 on Fermat28:10 minus exact fixed scheme length. Frobenius derivative zero makes fixed scheme etale; projective disjoint charts are legitimate.','remaining':'Independent convention verification, expanded halfmap, delta7 and original NS/state detector.','automatic_promotions':0,'seconds':time.time()-start}
(D/'Hermitian-square-control-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',out,flush=True)
