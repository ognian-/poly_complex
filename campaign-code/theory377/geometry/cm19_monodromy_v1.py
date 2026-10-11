from sage.all import *
import pathlib,json
P=pathlib.Path(__file__).resolve().parent
assert (P/'CM19-monodromy-source-first-v1.json').exists()
E=CyclotomicField(19);z=E.gen();alpha=[15,16];beta=[0,13]
A=matrix(E,[[0,-z**sum(alpha)],[1,sum(z**k for k in alpha)]])
B=matrix(E,[[0,-z**sum(beta)],[1,sum(z**k for k in beta)]])
assert (A.inverse()*B-1).rank()==1
assert set(alpha).isdisjoint(beta)
columns=[]
for i in range(4):
 X=matrix(E,2,2);X[i//2,i%2]=1;columns.append((X*A-A*X).list()+(X*B-B*X).list())
assert matrix(E,columns).transpose().right_kernel().dimension()==1
# Independent irreducibility: every A eigenline fails B-invariance.
fails=[]
for k in alpha:
 v=(A-z**k).right_kernel().basis()[0];fails.append(matrix(E,[v,B*v]).det()!=0)
assert all(fails)
import sympy as s
x,t=s.symbols('x t');a=s.Rational(15,19);b=s.Rational(16,19);c=s.Rational(32,19)
L=a*(a+1)*x*(1-x)*t*t/(1-x*t)**2+(c-(a+b+1)*x)*a*t/(1-x*t)-a*b
R=-a*t*(1-t)/(1-x*t)
logdt=(b-1)/t-(c-b-1)/(1-t)+a*x/(1-x*t)
assert s.factor(L-s.diff(R,t)-R*logdt)==0
out=dict(schema='Theory377CM19ActualEulerPeriodMonodromy-v1',character_k=16,j=3,hypergeometric_alpha=['15/19','16/19'],hypergeometric_beta=['1','32/19'],coordinate='z=1/lambda',scalar_twist='(-lambda)^(-15/19)',Euler_integrand='t^(-3/19)(1-t)^(-3/19)(1-z*t)^(-15/19)',differential_equation_certificate='L_z w = d_t[-(15/19)t(1-t)/(1-zt) w]',companion_A=[[str(v)for v in r]for r in A.rows()],companion_B=[[str(v)for v in r]for r in B.rows()],reflection_rank=1,simultaneous_centralizer_dimension=1,both_A_eigenlines_rejected=fails,full_base_flat_E_rank_one_subsystem=False,individual_special_fibres_excluded=False,finite_base_change_exclusion_claimed=False,source='Beukers-Heckman Propositions3.2,3.3 Theorem3.5',automatic_promotions=0)
(P/'CM19-actual-period-monodromy-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items()if not k.startswith('companion')}))
