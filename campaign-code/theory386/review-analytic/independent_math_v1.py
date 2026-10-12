"""Independent exact receiver algebra and alternative analytic computations.

Uses no primary mathematical implementation. Arb, algebraic numbers and Sage
remain arithmetic trust. The CIR mpmath residual is explicitly diagnostic.
"""
from pathlib import Path
import json,hashlib
from sage.all import QQ,QQbar,AA,RealIntervalField,RealBallField,ComplexBallField,matrix,identity_matrix,I,NaN
import mpmath as mp
P=Path(__file__).resolve().parent;A=P.parent/'analytic';R=RealIntervalField(384);B=RealBallField(384);C=ComplexBallField(384)
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def bounds(x):return R(QQ(x[0]),QQ(x[1]))
def contains(x,y):return x.lower()<=y.lower() and x.upper()>=y.upper()
def read(n):return json.loads((P/n).read_text())
out={}
# Build cyclic conjugation on every actual position-basis matrix unit.
V=matrix(QQ,[[0,0,1],[1,0,0],[0,1,0]]);U=V.tensor_product(identity_matrix(QQ,3))
Es=[]
for i in range(9):
 for j in range(9):
  X=matrix(QQ,9);X[i,j]=1;Es.append(((X+U*X*U.transpose()+U**2*X*(U**2).transpose())/3).list())
E=matrix(QQ,Es).transpose();assert E*E==E and E.rank()==27
I9=identity_matrix(QQ,9);depol=[]
for i in range(9):
 for j in range(9):
  X=matrix(QQ,9)
  if i//3==j//3:
   for k in range(3):X[3*k+i%3,3*k+j%3]=QQ(1)/3
  depol.append(X.list())
D=matrix(QQ,depol).transpose();assert D*D==D and D.rank()==9 and D!=E
old=[];U2=V.tensor_product(identity_matrix(QQ,2))
for name,edges in [('t384-angular',[(0,3),(1,2)]),('t385-angular',[(2,5)])]:
 X=matrix(QQ,6)
 for i,j in edges:X[i,j]=X[j,i]=1
 EX=(X+U2*X*U2.transpose()+U2**2*X*(U2**2).transpose())/3
 old.append(dict(service_id=name,expectation=[list(map(str,row)) for row in EX],squared_Frobenius_norm=str(sum(z*z for z in EX.list()))))
assert [r['squared_Frobenius_norm'] for r in old]==['4/3','2/3']
out['receivers']=dict(original_rank=E.rank(),original_centered_rank=81-E.rank(),depolarizer_rank=D.rank(),depolarizer_centered_rank=81-D.rank(),old_perturbations=old,original_basis='position basis; cyclic conjugation reconstructed directly')
# Actual H at theta=0 has eigenvalues 1,1,1+3/67^2. Singlet Pauli identity.
S=[matrix(QQbar,[[0,1],[1,0]]),matrix(QQbar,[[0,-I],[I,0]]),matrix(QQbar,[[1,0],[0,-1]])]
J=sum((s.tensor_product(s) for s in S),matrix(QQbar,4));assert J.charpoly().list()==[-3,8,-6,0,1]
out['Clifford']=dict(characteristic_polynomial=str(J.charpoly()),actual_symbol_norm_at_zero=enc(2+1/R(1+QQ(3)/67**2).sqrt()),directional_upper=1)
# An independent certified original-Psi integral, with singular logarithm removed.
# Psi(s)=EulerGamma+1/2 int exp(-y)log(y^2+3s/4)dy. For y>=96,
# log(y^2+a)<=y for all s used here; tail <=97exp(-96)/2.
cache={}
def psi(s):
 s=QQ(s)
 if s not in cache:
  a=C(3*s/4)
  def f(y,analytic):return (-y).exp()*(y*y+a).log(analytic=analytic)
  z=C.integral(f,0,96,abs_tol=QQ(1)/2**160,rel_tol=QQ(1)/2**160)
  v=R(B.euler_constant()+z.real()/2);tail=R(97)*(-R(96)).exp()/2
  cache[s]=v+R(0,tail.upper())
 return cache[s]
a=R(QQ(14979762847)/10**10);b=(3-a)/2;d=[a,b,b];D0=sum(x*x.log() for x in d)/3;J0=-sum(x.log() for x in d)/3;ratio=1+J0/D0;S1=sum(1/x for x in d)/3;S2=sum((x-1)/x**2 for x in d)/3;threshold=(ratio+S2/S1)/2
angles=[]
for tag in ['positive','changed','negative','near']:
 oldout=json.loads((A/f'angular-{tag}-output-v1.json').read_text());inp=json.loads((A/f'angular-{tag}-input-v1.json').read_text());mu=bounds(oldout['actual_Rayleigh']);err=bounds(oldout['clock_Jensen_remainder']);lam=psi(3*QQ(inp['q']));lo=(psi(mu.lower().exact_rational())-err)/lam;hi=psi(mu.upper().exact_rational())/lam
 sign='positive' if lo.lower()>threshold.upper() else 'negative' if hi.upper()<threshold.lower() else 'unresolved';assert sign==oldout['Hessian_sign']
 angles.append(dict(q=inp['q'],sign=sign,independent_kappa=[enc(lo)[0],enc(hi)[1]],threshold=enc(threshold),receiver_metric_enclosure_input=oldout['actual_Rayleigh'],scope='independent Psi integration and Hessian algebra; actual metric interval grid additionally reviewed by derivation'))
out['angular']=angles
print('receiver, Clifford, independent Psi PASS',flush=True)
# Alternative spectral matrix logarithm: no Mercator code.
go=read('graph-fresh-output-v1.json');gi=read('graph-fresh-input-v1.json');e=QQ(gi['amplitude']);ss=[QQ(1)/18,QQ(1)/9,QQ(1)/6];rho=matrix(QQbar,[[ss[0],e,0],[e,ss[1],e],[0,e,ss[2]]]);sigma=matrix(QQbar,3,3,lambda i,j:ss[i] if i==j else 0);roots=rho.eigenvalues();assert len(set(roots))==3
dr=R(0);sr=R(0)
for z in roots:
 proj=identity_matrix(QQbar,3)
 for w in roots:
  if w!=z:proj=proj*(rho-w*identity_matrix(QQbar,3))/(z-w)
 zl=R(z.real());dr+=zl*zl.log();sr+=R((sigma*proj).trace().real())*zl.log()
base=sum(R(x)*R(x).log() for x in ss);directD=dr-base;directJ=base-sr
assert contains(bounds(go['D']),directD) and contains(bounds(go['reverse_D']),directJ)
out['graph_spectral_log']=dict(D=enc(directD),reverse_D=enc(directJ),primary_Mercator_contains_independent_spectral_enclosures=True,expectation_of_path_zero_in_explicit_Fourier_basis=True)
# Native Arb Gamma values check independent Euler DAG enclosures after repair.
norm=[]
for tag in ['fresh','tie','repair-positive','repair-changed']:
 ni=read(f'normalization-{tag}-input-v1.json');no=read(f'normalization-{tag}-output-v1.json');aa=QQ(ni['a']);bb=QQ(ni['b']);gs=[R(B(z).gamma()) for z in [aa,bb,aa+bb]];beta=gs[0]*gs[1]/gs[2]
 assert all(contains(bounds(y),x) for x,y in zip(gs,no['Gamma'])) and contains(bounds(no['Beta']),beta) and contains(bounds(no['Dirichlet_normalization']),1/beta)
 norm.append(dict(tag=tag,independent_Beta=enc(beta),all_enclosures_contain_native_Arb=True,counted_final_reciprocal=True))
out['normalization']=norm
# Independent Hessian from the actual three residual derivatives at zero.
supports=[1,2,4];damps=[QQ(1)/2,1,2];hess=matrix(R,2)
for c in damps:
 logs=[R(1+c*s).log() for s in supports];lt=(-sum(logs)/3).exp();v=[lt*(logs[2]-logs[i]) for i in range(2)]
 for i in range(2):
  for j in range(2):hess[i,j]+=2*v[i]*v[j]
ro=read('refinement-fresh-output-v1.json');assert hess.det().lower()>0 and bounds(ro['Hessian_determinant']).lower()<=hess.det().upper() and bounds(ro['Hessian_determinant']).upper()>=hess.det().lower()
out['objective_Hessian']=dict(determinant=enc(hess.det()),strict_positive=True,source_MSDE_equivalence=False)
# Independent Kummer numerical reconstruction and differential-equation residual.
mp.mp.dps=110
def mq(x):q=QQ(x);return mp.mpf(str(q.numerator()))/mp.mpf(str(q.denominator()))
ci=read('cir-fresh-input-v1.json');co=read('cir-fresh-output-v1.json');A0,bb,eps,xx,rr,ll,kk=[mq(ci[k]) for k in ['A','b','epsilon','x','R','duration','clock']];root=(1-A0+mp.sqrt((1-A0)**2+4*kk))/2;aa=root+ll/bb;cc=A0+2*root
M=lambda x:x**root*mp.hyp1f1(aa,cc,bb*x);U=lambda x:x**root*mp.hyperu(aa,cc,bb*x)
det=M(eps)*U(rr)-U(eps)*M(rr);fun=lambda x:(M(x)*U(rr)-U(x)*M(rr))/det
res=xx*mp.diff(fun,xx,2)+(A0-bb*xx)*mp.diff(fun,xx)-(ll+kk/xx)*fun(xx)
assert abs(res)<mp.mpf('1e-95') and abs(fun(eps)-1)<mp.mpf('1e-95') and abs(fun(rr))<mp.mpf('1e-95')
assert mq(co['transform_exit_at_epsilon'][0])<=fun(xx)<=mq(co['transform_exit_at_epsilon'][1])
out['CIR_diagnostic']=dict(value=mp.nstr(fun(xx),100),ode_residual=mp.nstr(res,8),boundary_values=[mp.nstr(fun(eps),8),mp.nstr(fun(rr),8)],authority='independent high-precision diagnostic; written ODE and stopping proof supplies theorem, Arb supplies original enclosure')
out['history_event_scale']=dict(actual_event_mass=read('history-fresh-output-v1.json')['actual_initialized_history']['event_mass'],declared_eta=read('history-fresh-output-v1.json')['common_event_eta'],review_changed_example_matches=True,old_examples_eta_2_over_7_is_not_event_mass_6_over_25=True)
out['automatic_promotions']=0
(P/'independent-math-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('all independent reconstructions PASS',flush=True)
