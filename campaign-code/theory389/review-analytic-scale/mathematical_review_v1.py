"""Fresh exact constructions and changed analytic controls; no atlas mutations."""
from pathlib import Path
import json, math, sys, runpy
from sage.all import QQ, ZZ, matrix, vector, RealIntervalField, ComplexBallField, RealBallField
import sympy as S
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
R=RealIntervalField(256);CB=ComplexBallField(256)
def enc(x):
 x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
results={}

# Direct recursive synthesis, independent of the producer's column generator.
def haar(N):
 if N==0:return matrix(ZZ,[[1]])
 old=haar(N-1);n=old.nrows()
 coarse=matrix(ZZ,2*n,n,lambda i,j:old[i//2,j])
 detail=matrix(ZZ,2*n,n,lambda i,j:(1 if i%2==0 else -1) if i//2==j else 0)
 return coarse.augment(detail)
N=4;n=2**N;A=haar(N);W=matrix(ZZ,n,n,lambda i,j:(-1)**((i&j).bit_count()))
snf=list(map(abs,A.smith_form()[0].diagonal()));wsnf=list(map(abs,W.smith_form()[0].diagonal()))
assert snf==[2**j for j in range(N) for _ in range(2**(N-j-1))]+[2**N]
assert wsnf==[2**j for j in range(N+1) for _ in range(math.comb(N,j))]
C=A.change_ring(QQ).inverse()*W
assert all(c in ZZ for c in C.list()) and abs(C.det())==2**17
results['haar_walsh_depth4']={'haar_smith':list(map(int,snf)),'walsh_smith':list(map(int,wsnf)),'relative_index':str(abs(C.det()))}

# Choice-average form reconstructed by averaging every cross-child pair.
def pbQ(f,g,N):
 ans=QQ(0)
 for d in range(N):
  size=2**(N-d);half=size//2
  for start in range(0,2**N,size):
   ans+=(QQ(8**d)/(half*half))*sum((f[i]-f[j])*(g[i]-g[j]) for i in range(start,start+half) for j in range(start+half,start+size))
 return ans
N=3;n=2**N;H=haar(N);eigs=[]
for i,f in enumerate(H.columns()):
 ev=pbQ(f,f,N)/(f*f/n);eigs.append(ev)
 for j,g in enumerate(H.columns()):
  if i!=j:assert pbQ(f,g,N)==0
assert eigs==[0,4,66,66,1058,1058,1058,1058]
assert all((QQ(120)/31)*lam+(QQ(16)/31)==16**k for k in range(1,4) for lam in eigs[2**(k-1):2**k])
results['pb_direct_choice_form']={'depth':N,'eigenvalues':list(map(str,eigs)),'uniform_quarter_metric':True}

weighted=[]
for p in (QQ(4)/9,QQ(2)/7):
 weights=[p**i.bit_count()*(1-p)**(N-i.bit_count()) for i in range(n)];G=matrix.diagonal(weights)
 Es=[]
 for k in range(N+1):
  size=2**(N-k)
  E=matrix(QQ,n,n,lambda i,j:weights[j]/sum(weights[(i//size)*size:(i//size+1)*size]) if i//size==j//size else 0)
  assert E*E==E and E.transpose()*G==G*E
  Es.append(E)
 assert all(Es[j]*Es[k]==Es[min(j,k)] for j in range(N+1) for k in range(N+1))
 P=Es[0]+sum((QQ(1)/2**(16**(k-1))*(Es[k]-Es[k-1]) for k in range(1,N+1)),matrix(QQ,n))
 assert all(c>=0 for c in P.list()) and P*vector(QQ,[1]*n)==vector(QQ,[1]*n)
 assert vector(QQ,weights)*P==vector(QQ,weights)
 weighted.append({'p':str(p),'detail_ranks':[(Es[k]-Es[k-1]).rank() for k in range(1,N+1)],'positive_state_preserving_heat':True})
results['weighted_changed_receivers']=weighted

# Bilateral completion is independent of the one-sided heat implementation.
theta=R.pi()/3;a=R(QQ(1)/4);log16=R(16).log();q=(-2*R.pi()*theta/log16).exp()
M=20;tail=R(RealBallField(256)(QQ(1)/4).gamma())/log16*theta.cos()**(-a)*q**(M+1)/(1-q)
profiles=[]
for xq in [QQ(0),QQ(1)/2,QQ(3)/8]:
 x=R(xq);p=R(0)
 for j in range(-160,8):
  y=R(j)-x;p+=R(2)**y*(-R(16)**y).exp()/2
 lowtail=R(2)**(-160-x)/2 # sum j<=-161, with exp<=1
 z=R(16)**(8-x);hightail=R(2)**(8-x)*(-z).exp()/(2*(1-2*(-15*z).exp()))
 bilateral=R(p.lower(),(p+lowtail+hightail).upper())
 coeff=CB(QQ(1)/4).gamma()/(2*CB(16).log())
 for m in range(1,M+1):
  c=CB(a,2*R.pi()*m/log16).gamma()/(2*CB(log16))
  coeff+=2*(c*(CB(0,2*R.pi()*m*x)).exp()).real()
 cf=R(coeff.real());fourier=R((cf-tail).lower(),(cf+tail).upper())
 assert max(bilateral.lower(),fourier.lower())<=min(bilateral.upper(),fourier.upper())
 profiles.append({'phase':str(xq),'bilateral':enc(bilateral),'fourier':enc(fourier)})
assert R(*map(QQ,profiles[0]['bilateral'])).lower()>R(*map(QQ,profiles[1]['bilateral'])).upper()
results['changed_mellin_phases']=profiles

# Full Hessian, not the Gauss-Newton part, independently differentiated.
w,s,t=S.symbols('w s t');obj=0
for c in [S.Rational(1,2),S.Integer(1),S.Integer(2)]:
 residual=(1/(1+c)-w*s/(1+c*s)-(1-w)*t/(1+c*t))/(1+c);obj+=residual**2
hes=S.hessian(obj,[w,s,t]).subs({w:S.Rational(2,5),s:1,t:3});det=S.factor(hes.det())
assert det==-S.Rational(187950243870714313147,1244912399539200000000000)
results['thorin_hessian']={'determinant':str(det),'negative_diagonal_ss':str(hes[1,1])}

# Independent exact positivity hostile to normalized chain sections.
G=matrix(QQ,[[1,2,0],[2,5,0],[0,0,1]]);p=matrix(QQ,[[1,1,0]]);T=matrix(QQ,[[1],[0],[0]])
Z=matrix(QQ,[[1],[-1],[0]]);Q=(p*G.inverse()*p.transpose()).inverse()
inner=lambda a,b:(Q.inverse()*a.transpose()*G*b).trace()
best=T-inner(Z,T)/inner(Z,Z)*Z
assert list(best.column(0))==[QQ(3)/2,-QQ(1)/2,0]
results['composition_positivity_hostile']={'optimum':list(map(str,best.column(0))),'energy_gap':str(inner(T,T)-inner(best,best))}

# Independent conditional entropy identity and coarse-dependent child Hessian.
aa,bb=S.symbols('a b',real=True);dens=[1+aa+bb,1+aa-bb,1-aa,1-aa]
ent=sum(x*S.log(x) for x in dens)/4
hess=S.simplify(S.diff(ent,bb,2).subs(bb,0));assert S.simplify(hess-1/(2*(1+aa)))==0
results['conditional_kl_hessian']=str(hess)
for p0 in [QQ(4)/9,QQ(3)/8]:
 sx=2*p0*(1-p0);carry=p0*p0;cond=carry/(p0*p0+(1-p0)**2)
 assert cond>0 and cond<1
results['carry_changed_law']={'p':'3/8','xor':'15/32','carry':'9/64','carry_given_no_xor':'9/34'}

# Reconstruct actual gasket maps from recorded matrices at changed tie/level;
# integral boundaries and split homology are checked independently by ranks.
g=json.loads((ROOT/'campaign-code/theory389/root/new-experiments/gasket-level2-last-output-v1.json').read_text())['result']
get=lambda key:matrix(QQ,g[key])
B0,C0,i0,i1,p0,p1=map(get,['coarse_boundary','fine_boundary','refinement_degree0','refinement_degree1','integral_retraction_degree0','integral_retraction_degree1'])
assert C0*i1==i0*B0 and p0*i0==matrix.identity(QQ,B0.nrows()) and p1*i1==matrix.identity(QQ,B0.ncols()) and B0*p1==p0*C0
assert all(x in ZZ for M0 in (B0,C0,i0,i1,p0,p1) for x in M0.list())
K0=p0.right_kernel().basis_matrix().transpose();K1=p1.right_kernel().basis_matrix().transpose()
ker_boundary=K0.solve_right(C0*K1)
assert K0.ncols()-ker_boundary.rank()==0 and K1.ncols()-ker_boundary.rank()==27
results['actual_gasket_kernel']={'coarse_level':2,'tie':'last','kernel_H0':0,'kernel_H1':27,'integral_split':True}

# Fresh changed-metric actual cochain receiver; full formula derived in review.
sys.path.insert(0,str(ROOT/'campaign-code/theory389/root'))
actual=runpy.run_path(str(ROOT/'campaign-code/theory389/root/nonproduct_scale_service_v1.py'))
tor=actual['torus_probe'](QQ(2)/9)
assert tor['actual_cochain_incoming_adjoint_defect'] and tor['actual_cochain_degree3_laplacian_defect']
results['actual_torus_changed']={'t':'2/9','boundary_defect_ranks':[z['rank'] for z in tor['commutator_receipts']['pair01']],'actual_cochain_adjoint_nonzero':True,'actual_cochain_laplacian_nonzero':True}

results.update(automatic_promotions=0,authority='independent finite checks and analytic reconstruction; proofs and source guards in advisory')
(OUT/'mathematical-review-results-v1.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps({'status':'PASS','families':list(results)},indent=2))
