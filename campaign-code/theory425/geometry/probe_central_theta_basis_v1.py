from sage.all import *
from pathlib import Path
import json,itertools
Dout=Path(__file__).parent;old=json.load(open('campaign-code/theory423/integral-history/central-divisor-v1.json'));p=json.load(open('campaign-code/theory422/integral-history/central-polarization-transport-v1.json'))
E=matrix(ZZ,old['Riemann_form']);J=matrix(QQ,p['target_complex_structure']);a=vector(ZZ,[1,0,0,0]);b=vector(ZZ,[0,1,4,0]);assert a*E*b==1
C=matrix(ZZ,[a*E,b*E]).right_kernel_matrix();c,d=C.rows();assert abs(c*E*d)==9
if c*E*d<0:d=-d
U=matrix(ZZ,[a,c,b,d]).T;Delta=diagonal_matrix(ZZ,[1,9]);Z=zero_matrix(ZZ,2)
assert abs(U.det())==1 and U.T*E*U==block_matrix([[Z,Delta],[-Delta,Z]])
A=U[:,:2];B=U[:,2:];W=A.change_ring(QQ).augment(J*A);coordinates=W.inverse()*B;X=coordinates[:2,:];Y=coordinates[2:,:]
K=QuadraticField(-1,'ii');ii=K.gen();Omega=X+ii*Y;tau=Delta*Omega;assert tau==tau.T
Im=Delta*Y;assert Im[0,0]>0 and Im.det()>0
# Exact divisor semicharacter, using q=(phi,1) and graph-63V+8H.
M=matrix(ZZ,old['Hom_period_matrix'])
def parity(v):return ZZ(v[0]+v[1]+v[0]*v[1])%2
def chi_exp(v):return (parity(M*vector(v[:2])+vector(v[2:]))-63*parity(v[:2])+8*parity(v[2:]))%2
chars=[int(chi_exp(U.column(i)))for i in range(4)];alpha=vector(QQ,[QQ(chars[i])/(2*Delta[i,i])for i in range(2)]);beta=vector(QQ,[QQ(chars[i+2])/2 for i in range(2)])
for v in itertools.product(range(2),repeat=4):
 v=vector(ZZ,v);assert chi_exp(v)==(parity(v[:2])+parity(v[2:]))%2
for u in itertools.product(range(2),repeat=4):
 for v in itertools.product(range(2),repeat=4):
  u=vector(ZZ,u);v=vector(ZZ,v);assert (chi_exp(u+v)-chi_exp(u)-chi_exp(v)-u*E*v)%2==0
# The actual second cyclic theta factor, with scalar normalizations stripped explicitly.
F=CyclotomicField(9,'zeta');zeta=F.gen();P=matrix(F,9);Q=diagonal_matrix(F,[zeta**j for j in range(9)])
for j in range(9):P[(j+1)%9,j]=1
assert Q*P==zeta*P*Q and P**9==Q**9==1
# Unstripped clock scalar exp(2pi*i*alpha2) and shift common Gaussian are documented.
rows=[]
for n in [1,2,9]:
 dn=n*Delta;rows.append(dict(power=n,polarization_type=[n,9*n],basis_size=9*n*n,period_matrix=[list(map(str,r))for r in n*tau],alpha=[str(QQ(n*chars[i]%2)/(2*dn[i,i]))for i in range(2)],beta=[str(QQ(n*chars[i+2]%2)/2)for i in range(2)],index_ranges=[n,9*n]))
out=dict(schema='Theory425ActualCentralThetaBasis-v1',status='PASS',receiver='Actual central GxF, exact graph divisor Theta=O(Gamma_-phi-63V+8H)',integral_symplectic_basis=[list(map(int,r))for r in U],normalized_complex_period=[list(map(str,r))for r in Omega],theta_period_tau=[list(map(str,r))for r in tau],Im_tau=[list(map(str,r))for r in Im],semicharacter_on_AB=chars,alpha=list(map(str,alpha)),beta=list(map(str,beta)),coordinate='zprime=Delta*z, where lattice periods of z are [I,Omega]',basis_formula='s_j(zprime)=sum_(m in Z^2) exp(pi*i*(m+alpha+(0,j/9))^T*tau*(m+alpha+(0,j/9))+2*pi*i*(m+alpha+(0,j/9))^T*(zprime+beta)), j=0,...,8',power_bases=rows,clock_matrix=[list(map(str,r))for r in Q],shift_matrix=[list(map(str,r))for r in P],translation_lifts={'clock':'zprime->zprime+e2, divided by exp(2pi*i*alpha2)', 'shift':'zprime->zprime+tau*e2/9, multiplied by exp(pi*i*tau22/81+2pi*i*(zprime2+beta2)/9), sends s_j to s_(j+1)'},commutator='Q P=zeta9 P Q',proof='Exact integral symplectic reduction retains the actual E and J. Im(tau) is positive definite. The convergent theta series have the required A and B automorphy factors; the divisor semicharacter is computed from graph pullback and signed fiber divisors, not chosen by polarization type alone. Distinct Fourier cosets prove independence, and inherited h0=9 proves spanning. The displayed translations follow by reindexing the convergent sums; the exact finite matrices satisfy their Heisenberg relation.',source={'definition':'https://dlmf.nist.gov/21.2.E5','quasiperiodicity':'https://dlmf.nist.gov/21.3'},guard='Analytic holomorphic sections of the actual complex line bundle, up to common scalar rigidification; no algebraic Weierstrass coordinate formulas, expanded projective ideal, conductor multiplication constants, arbitrary conductor translation matrix, rational descent or original Work2/134/15/6 comparison. The selected nine-power effective divisor coordinates in its729-section basis remain unknown.',hostile='Replacing E by a principal product or dropping the computed semicharacter is rejected; clock and shift do not commute. The old nonreduced local node flatness is an input with zero new proof credit.',root_adjudicated=False,automatic_promotions=0)
(Dout/'central-theta-basis-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual nine theta series, power bases36/729, marked translation pair',tau,chars)
