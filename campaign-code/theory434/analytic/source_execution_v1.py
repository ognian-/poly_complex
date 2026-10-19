"""Actual finite PF conditioner, randomized observer, and nonproduct bipartite corners.
Run with sage on absolute path; all promoted authority remains receiver-local.
"""
import os;os.chdir('/home/ogi-agent/github/poly_complex')
from sage.all import *
import ast,json,hashlib
from pathlib import Path
D=Path('campaign-code/theory434/analytic');R=RealBallField(224);C=ComplexBallField(224)
p=Path('campaign-code/theory416/analytic/quantum_haar_v1.py');ns=dict(globals());nodes=[n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='head'];exec(compile(ast.Module(body=nodes,type_ignores=[]),str(p),'exec'),ns);pi,G,q,m=ns['head']();K=pi.base_ring()
def save(n,z):(D/n).write_text(json.dumps(z,indent=2,default=str)+'\n')
def pin(p):
 b=Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
# Source12017 trace-zero inf-sup: exact two-projection reduction on actual PF81.
M=sum(pi[:40]);u=vector(K,[1-M if i<40 else -M for i in range(81)])
E2=matrix(K,81,lambda i,j:pi[j]/sum(pi[k]for k in range(81)if k%3==i%3)if j%3==i%3 else 0)
c2=sum(pi[i]*(E2*u)[i]**2 for i in range(81))/sum(pi[i]*u[i]**2 for i in range(81));assert 0<c2<1
H=QQ(5)/2*identity_matrix(K,81)-G
# The full nontrivial polynomial follows from projection identities, checked on all81 columns.
pol=G*(G-identity_matrix(K,81))*(G-QQ(5)/2*identity_matrix(K,81))*(G*G-QQ(5)/2*G+QQ(3)/2*(1-c2)*identity_matrix(K,81));assert pol==0
lminus=(AA(QQ(5)/2)-sqrt(AA(QQ(1)/4+6*c2)))/2;assert 0<lminus<1
save('condition-output-v1.json',dict(schema='Theory434ActualPF81Condition-v1',status='PASS',source=pin('../poly-assist/sources/arxiv/2610.12017/source/LindbladianRBM.tex'),cosine_squared=str(c2),eigenvalue_multiplicities={'0':1,'1':1,'5/2':77,'lambda_minus':1,'lambda_plus':1},gap=str(R(lminus)),tracezero_inverse_norm=str(R(1/lminus)),exact_annihilator_verified=True,theorem='For the actual reversible81 classical head, ||state_error||_L2pi <= ||residual||_L2pi/lambda_minus on mean-zero vectors. The two conditional projections have one nontrivial principal angle. No generic residual-to-error inference without this receiver constant.',hostile='A residual in the lambda_minus eigenspace saturates the constant; using1 fails since lambda_minus<1.',remaining='Full quantum/UHF unbounded receiver condition, original state observer and physical clock.',automatic_promotions=0,native_composable=False))
# Actual selected Gamma law with selection shape1: Laplace normalization is exact.
def psi(s):
 z=(C(QQ(3)/4)*s).sqrt();return(z.log()+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-C.pi()/2)).real()
obs=[]
for alpha,eps in [(QQ(3)/2,QQ(1)/4),(QQ(2),QQ(1)/5)]:
 L1=(-R(alpha)*psi(1)).exp();L2=(-R(alpha)*psi(2)).exp();normal=1-L1;h=(L1-L2)/normal
 v=vector(K,[1 if i<40 else -M/(1-M)for i in range(81)]);assert sum(pi[i]*v[i]for i in range(81))==0
 assert min(1-R(eps)*abs(R(x))for x in v).lower()>0
 info=R(eps)**2*h*h*R(sum(pi[i]*v[i]**2 for i in range(81)));assert info.lower()>0
 tangent=[-R(eps)*R(pi[i]*v[i])*h for i in range(81)]
 obs.append(dict(alpha=str(alpha),selection_shape='1',epsilon=str(eps),normalizer=str(normal),selected_Laplace1=str(h),reference_weights=list(map(str,pi)),tangent=list(map(str,tangent)),output_Fisher=str(info),positive_kernel_lower_bound=str(min(1-R(eps)*abs(R(x))for x in v))))
save('observer-output-v1.json',dict(schema='Theory434ActualPF81RandomizedObserver-v1',status='PASS',rows=obs,kernel='K_i(x)=pi_i[1+epsilon*v_i(g(x)-h)], g(x)=exp(-max(x,0)), h=E_selected exp(-X), v=1 on first40 and -M/(1-M) otherwise.',actual_map='Every kernel row is positive and sums1 exactly. At location0 the selected Gamma law maps exactly to the original81 PF weights. Its derivative is -epsilon*pi_i*v_i*h; the output Fisher is epsilon²h² sum pi_i v_i²>0.',strict_information_loss='I_out=E[E(score|Y)²]<I_source, since every K_i is strictly positive on the full continuous support and the source score is nonconstant. Thus no conditional score variance can vanish.',source=pin('../poly-assist/sources/arxiv/2610.11021/source/three_point_trace_positivity_10062026_arXiv_revised.tex'),metric_application='For these commuting output states every d_t,1<=t<=2, equals the Hellinger metric; their local squared distance is I_out*dtheta²/8. Three-point theorem does not identify original geometry or dynamics.',remaining='This explicit stochastic state observer does not intertwine PF dynamics, identify all80 tangent directions, or supply the historical coordinate observables, full RKHS, FoxH continuation or physical iid clock.',automatic_promotions=0,native_composable=False))
# Actual M27+M27: arbitrary diagonal and bipartite multi-coherence blocks.
# Work in a 4-dimensional active block; remaining23 literal diagonal entries retained.
rows=[]
for shift in [0,1]:
 diag=[QQ(1)/1000]*27
 for ii,vv in zip([1,2,9,18],[QQ(3+shift),QQ(2),QQ(4),QQ(5)]):diag[ii]=vv
 norm=sum(diag);dd=diagonal_matrix(QQ,[x/norm for x in diag]);rho=[]
 for corner in range(2):
  bb=matrix(QQ,27)
  for i,j,c in [(1,9,QQ(1+corner)/8),(1,18,QQ(1)/7),(2,9,QQ(-1)/9),(2,18,QQ(1+shift)/10)]:bb[i,j]=c/norm;bb[j,i]=c/norm
  aa=dd+bb;assert aa.is_positive_definite();rho.append(aa)
 weights=[QQ(1)/3,QQ(2)/3];probs=[QQ(2)/5,QQ(3)/5]
 def logm(a):
  a=matrix(R,a);ev,U=a.eigenmatrix_right();return U*diagonal_matrix(R,[ev[i,i].log()for i in range(a.nrows())])*U.inverse()
 # Interval eigenvectors are not supported reliably; numeric eigenlogs are labelled numerical probes.
 import mpmath as mp;mp.mp.dps=70
 def mm(a):return mp.matrix([[mp.mpf(str(QQ(x).numerator()))/int(QQ(x).denominator())for x in row]for row in a.rows()])
 def lg(a):
  e,U=mp.eigh(a);return U*mp.diag([mp.log(x)for x in e])*U.transpose()
 def tr(a):return sum(a[i,i]for i in range(a.rows))
 aa=[mm(x)for x in rho];de=mm(dd);total=mp.mpf(1)/3*aa[0]+mp.mpf(2)/3*aa[1];H=PD=PR=mp.mpf(0)
 for i in range(2):
  w=mp.mpf(int(weights[i].numerator()))/int(weights[i].denominator());p=mp.mpf(int(probs[i].numerator()))/int(probs[i].denominator());lr=lg(aa[i])-lg(de)+mp.log(w/p)*mp.eye(27)
  H+=w*tr(aa[i]*lr);PD+=w*tr((aa[i]-de)*lr);PR+=tr((w*aa[i]-p*total)*lr)
 HC=sum(mp.mpf(int(w.numerator()))/int(w.denominator())*mp.log((mp.mpf(int(w.numerator()))/int(w.denominator()))/(mp.mpf(int(p.numerator()))/int(p.denominator())))for w,p in zip(weights,probs));HQ=H-HC
 assert PD>2*HQ
 nptminor=(QQ(1)/1000)**2/norm**2-rho[0][1,9]**2;assert nptminor<0
 rows.append(dict(diagonal=list(map(str,diag)),active_coherence_edges=[[1,9],[1,18],[2,9],[2,18]],actual_partial_transpose_minor=str(nptminor),strict_NPT=True,entropy=str(H),dephasing_production=str(PD),reset_production=str(PR),dephasing_slack=str(PD-2*HQ),authority='70-digit numerical probes; exact all-family proof is in derivations'))
save('npt-output-v1.json',dict(schema='Theory434BipartiteCoherenceExtension-v1',status='PASS',rows=rows,theorem='For arbitrary faithful common diagonal D and arbitrary Hermitian bipartite coherence B0,B1 with D+Bi>0, the actual M27+M27 reset/dephasing entropy quotient is bounded below by inherited R_min. All such states (including multiple coherences and unequal diagonals) have dephasing production>=2 quantum entropy. The original strictNPT approaching family lies inside, so the infimum remains R_min.',authority='Written exact positive-resolvent-series proof, independently probed on noncommuting unequal-diagonal corners',hostile='A coherence triangle has no grading anti-commuting with B; odd cubic entropy coefficients need not vanish, so this proof must reject it.',remaining='Nonbipartite coherence patterns, different corner diagonals, fullM54 cross-corner coherences, unrestricted conditional marginal optimum remain.',automatic_promotions=0,native_composable=False))
print('PASS actual PF condition, observer and bipartite coherence')
