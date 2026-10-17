from sage.all import RealBallField, QQ
from pathlib import Path
import mpmath as m, json
m.mp.dps=90
D=Path(__file__).resolve().parent;R=RealBallField(260)
def log_matrix(A):
 vals,U=m.eigsy(A)
 return U*m.diag([m.log(x) for x in vals])*U.T
def tr(A):return sum(A[i,i] for i in range(A.rows))
q=m.mpf(2)/5;lam=m.mpf(17)/10;c=m.mpf(1)/8;w=m.mpf(3)/5
d0=[m.mpf(1)/10 if i in [0,10] else m.mpf(2) if i in [1,9] else m.mpf(1) for i in range(27)]
d1=[m.mpf(2) if i==9 else m.mpf(1) for i in range(27)]
scales=[w/sum(d0),(1-w)/sum(d1)]
H=m.mpf(0);EP=m.mpf(0)
for inds in [[1,9]]+[[i] for i in range(27) if i not in [1,9]]:
 states=[]
 for corner,ds in enumerate([d0,d1]):
  A=m.diag([ds[i]*scales[corner] for i in inds])
  if len(inds)==2:A[0,1]=A[1,0]=scales[corner]*(c if corner==0 else m.mpf(1)/5)
  states.append(A)
 S=states[0]+states[1]
 for corner,A in enumerate(states):
  p=q if corner==0 else 1-q
  deph=m.diag([A[i,i] for i in range(len(inds))]);reset=p*S
  fixed=m.diag([p*S[i,i] for i in range(len(inds))]);L=log_matrix(A)-log_matrix(fixed)
  H+=tr(A*L);EP+=tr((lam*(A-deph)+A-reset)*L)
got=json.loads((D/'npt-output-v1.json').read_text());quotient=EP/H
assert R(got['quotient']).lower()<R(str(quotient)).lower() and R(str(quotient)).upper()<R(got['quotient']).upper()
g=json.loads((D/'gamma-output-v1.json').read_text());x=m.mpf(1)/1024
assert R(g['density_score_correction']).lower()<R(str(1/m.expm1(x))).lower() and R(str(1/m.expm1(x))).upper()<R(g['density_score_correction']).upper()
b=json.loads((D/'bits-output-v1.json').read_text());u=QQ(2**32-1)/2**32
assert QQ(b['power_enclosure'][0])<=u**4<=QQ(b['power_enclosure'][1])
assert R(QQ(b['log_enclosure'][0])).upper()<R(u).log().lower() and R(u).log().upper()<R(QQ(b['log_enclosure'][1])).lower()
out=dict(status='PASS',NPT_independent_mpmath_eigendecomposition=str(quotient),NPT_in_published_ball=True,gamma_shape1_expm1_crosscheck=True,extreme_dyadic_power_exact=True,extreme_dyadic_log_ball_check=True,numerical_crosscheck_is_not_independent_analytic_proof=True)
(D/'numeric-crosscheck-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(out)
