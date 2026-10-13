from pathlib import Path
from sage.all import QQ,ZZ,matrix,vector,PolynomialRing,NumberField,AA,GF
import json
import sympy as S
D=Path(__file__).parent
RR=PolynomialRing(QQ,['w','u','v']);FF=RR.fraction_field();w,u,v=FF.gens();cs=[QQ(1)/3,QQ(2)/3,QQ(4)/3]
m=[w*u/(1+(c-1)*u)+(1-w)*v/(1+(c-1)*v)for c in cs];J=matrix(FF,[[f.derivative(z)for z in [w,u,v]]for f in m]);raw=J.det();det=str(raw.numerator().factor())+'/'+str(raw.denominator().factor());assert raw!=0
# Fresh Q-process window (H9,d5) independent of saved windows.
P=PolynomialRing(QQ,'r');K=NumberField(P.gen()**2-1609,'r',embedding=AA(1609).sqrt());r=K.gen();Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]]);mu=vector(K,[QQ(3)/7,QQ(4)/7]);one=vector(K,[1,1]);lp=(67+r)/150;lm=(67-r)/150;proj=(Q-lm*matrix.identity(K,2))/(lp-lm);a=proj*one;b=one-a;assert Q**9*one==lp**9*a+lm**9*b
import itertools,math
H,d=9,5;eps=(QQ(1)/3**(H-d+1)+QQ(1)/3**H)/(1-QQ(1)/3**H);assert 0<eps<1;Pq=matrix(K,2,2,lambda i,j:Q[i,j]*a[j]/(lp*a[i]));pi=vector(K,[mu[i]*a[i]/(mu*a)for i in range(2)]);err=K(0)
for word in itertools.product([0,1],repeat=d):
 path=math.prod(Q[word[i-1],word[i]]for i in range(1,d));f=mu[word[0]]*path*(Q**(H-d+1)*one)[word[-1]]/(mu*(Q**H*one));g=pi[word[0]]*math.prod(Pq[word[i-1],word[i]]for i in range(1,d));assert abs(AA(f/g-1))<=eps;err+=abs(f-g)
assert AA(err/2)<=eps/2
# Witt critical inverse by coefficient recurrence, independent of ghost implementation.
F=GF(4,'a');a=F.gen();coeff=[F(1),F(1),a,F(0),F(1)]+[F(0)]*5;inv=[F(1)]
for j in range(1,10):inv.append(-sum(coeff[k]*inv[j-k]for k in range(1,j+1)))
assert any(inv[j]for j in range(1,10,2));assert all(sum(coeff[k]*inv[j-k]for k in range(j+1))==(1 if j==0 else 0)for j in range(10))
# H0 and kernel serialization controls from independently corrected SL2 output.
x=json.load(open(D/'sl2-corrected-independent-v1.json'));h0=[]
for rec in x['homology']:
 d1=matrix(ZZ,rec['d1']);z=matrix(ZZ,rec['kernel_basis']);assert z*d1==0 and all(abs(c)==1 for c in z.smith_form()[0].diagonal());h0.append([abs(int(t))for t in d1.transpose().smith_form()[0].diagonal()if abs(t)>1])
assert h0==[[2],[12]]
out={'schema':'Theory394IndependentAnalyticStructural-v1','compactification_interpolation_Jacobian':str(det),'Jacobian_nonzero_scope':'0<w<1,0<u<v<1; all denominators positive; factor formula supplies full rank, so an interior objective critical point must interpolate all three targets.','fresh_Q_window':{'H':H,'d':d,'relative_bound':str(eps),'cylinders':32,'epsilon_below_one':True},'Witt_length1_inverse_coefficients':list(map(str,inv)),'odd_dlog_nonexact_observer':[[j,str(inv[j])]for j in range(1,10,2)if inv[j]],'corrected_SL2_H0':h0,'corrected_saturated_kernels':True,'automatic_promotions':0}
(D/'analytic-structural-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('structural checks PASS')
