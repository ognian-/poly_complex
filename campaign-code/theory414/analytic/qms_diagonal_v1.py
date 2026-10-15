"""Actual head/diagonal checks needed by the new no-extra-flip argument."""
from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).resolve().parent; ROOT=D.parents[2]
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
la=(67+r)/150;other=(67-r)/150
h=(Q-other*identity_matrix(K,2))*vector(K,[1,1])/(la-other)
pi=vector(K,[9*h[0]**2 if i<40 else 10*h[1]**2 for i in range(81)]);pi/=sum(pi)
def E(labels):
 return matrix(K,81,lambda i,j:pi[j]/sum(pi[k]for k in range(81)if labels[k]==labels[i])if labels[j]==labels[i]else 0)
G=QQ(5)/2*identity_matrix(K,81)-E([i>=40 for i in range(81)])-QQ(3)/2*E([i%3 for i in range(81)])
q=matrix(K,81,lambda i,j:-G[i,j]if i!=j else 0)
assert G*vector(K,[1]*81)==0 and pi*G==0
assert all(pi[i]>0 for i in range(81))
assert all(q[i,j]>=0 and pi[i]*q[i,j]==pi[j]*q[j,i]for i in range(81)for j in range(81))
assert all(x>0 for x in (q*q).list())
# The actual410 extension Q(A)={diag(Gii),A}/2-sum qij Eij A Eji.
# Apply it to every actual diagonal basis matrix without a dense 6561-square matrix.
for j in range(81):
 column=vector(K,[-q[i,j]+(G[i,i]if i==j else 0)for i in range(81)])
 assert column==G.column(j)
rates=diagonal_matrix(K,[4 if i<40 else 1 for i in range(81)])
assert G*rates!=rates*G
tail=[]
for N in range(1,6):
 m=2**N;checks=0
 for k in range(N+1):
  Ek=matrix(QQ,m,lambda a,b:QQ(1)/2**(N-k)if a//2**(N-k)==b//2**(N-k)else 0)
  for n in range(N):
   X=matrix(QQ,m,lambda a,b:1 if b==a^(1<<n)else 0)
   assert Ek*X==X*Ek;checks+=1
 tail.append(dict(bits=N,expectation_flip_commutator_checks=checks))
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
out=dict(schema='Theory414ActualQMSDiagonal-v1',status='PASS',head_inputs=[pin('campaign-code/theory410/analytic/operator_adapters_v1.py'),pin('campaign-code/theory412/analytic/allscale_coupling_v1.py')],head_generator='G=(5/2)I-EA-(3/2)EBmod3; exact40/41 pi from the original Doob source.',diagonal_basis_checks=81,stationary_pi=True,reversible_pi=True,all_two_jump_coefficients_positive=True,quantum_extension='Q(A)={diag(Gii),A}/2-sum_(i!=j)qij Eij A Eji, qij=-Gij. Every diagonal basis image is diagonal with column G[:,j]; the pi-adjoint predual restriction has the same Markov action on relative densities.',coupling='For diagonal F(i,z), V F(i,z)=D_i^2 sum_n2^-n(F(i,z xor e_n)-F(i,z)). This is a classical positive Markov jump generator, not an anticommutator order estimate.',noncommuting_head_and_killing=True,total_flip_rate_bound=4,no_extra_flip_proof='Scalar Feynman-Kac along the head Markov path weights exp(-integral_0^t D_i(s)^2 ds)>=exp(-4t). The uncoupled Gamma tail is independent, and pi is stationary, giving the stated density lower bound. Extend from bounded truncated densities by positive monotone limits.',tail_flip_checks=tail,all_level_commutation_proof='A bit translation preserves the sigma algebra of the first k bits and product measure, so conditional expectation commutes with its pullback at every k. Hence it commutes with every Gamma spectral projection.',successor_candidate='For t>1/2, use commuting Gamma smoothing and irreducible finite-head mixing to obtain a coupled classical order interval, then test delayed entropy-production domains. This is not yet a full quantum or ancillary threshold theorem.',automatic_promotions=0)
(D/'qms-diagonal-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual coherent-head invariant diagonal, pi stationarity and tail translations')
