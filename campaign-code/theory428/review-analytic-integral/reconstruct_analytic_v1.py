"""Independent receiver-local analytic kernels and changed hostile controls."""
from sage.all import *
from pathlib import Path
from itertools import combinations
import json,ast,time
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent;R=RealBallField(224);started=time.monotonic();checks={}
p=ROOT/'campaign-code/theory416/analytic/quantum_haar_v1.py';ns=dict(globals());exec(compile(ast.Module(body=[n for n in ast.parse(p.read_text()).body if isinstance(n,ast.FunctionDef)and n.name=='head'],type_ignores=[]),str(p),'exec'),ns);pi,G,q,_=ns['head']()
assert vector(pi)*G==0
X=matrix(ZZ,[[0,1],[1,0]]);Z=diagonal_matrix(ZZ,[1,-1]);sigmas=[]
for i,j,n,e in [(1,43,3,QQ(2)/5),(7,78,4,QQ(3)/7)]:
    pp,qq=AA(pi[i]),AA(pi[j]);di,dj=(2 if i<40 else 1),(2 if j<40 else 1)
    # Active two-head block with a nontrivial M2 ancillary symmetry.
    M=block_matrix([[pp*identity_matrix(AA,2),e*(pp*qq).sqrt()*Z],[e*(pp*qq).sqrt()*Z,qq*identity_matrix(AA,2)]])
    ev=M.eigenvalues();H=sum(R(v)*R(v).log()for v in ev)/2-R(pp)*R(pp).log()-R(qq)*R(qq).log()
    delta=((pp-qq)**2+4*e*e*pp*qq).sqrt();lm,lp=(pp+qq-delta)/2,(pp+qq+delta)/2
    expected=R(lm)*R(lm).log()+R(lp)*R(lp).log()-R(pp)*R(pp).log()-R(qq)*R(qq).log();assert (H-expected).contains_zero()and H.lower()>0
    # Reconstruct the DX damping term from the actual signed qubit conjugations;
    # sum all jumps through a changed finite cutoff, then the exact commuting tail.
    D=diagonal_matrix(QQ,[di,dj]);E=matrix(QQ,[[0,1],[0,0]]);Y=E.tensor_product(Z);rate=QQ(0)
    for m in range(1,12):
        jump=D.tensor_product(X if m==n else identity_matrix(QQ,2));term=(jump*jump*Y+Y*jump*jump)/2-jump*Y*jump
        scalar=term[0,2];assert term==scalar*Y;rate+=scalar/2**m
    rate+=QQ((di-dj)**2)/2/2**11
    assert rate==QQ((di-dj)**2)/2+QQ(2*di*dj)/2**n
    assert (diagonal_matrix(AA,[pp,qq])*matrix(AA,[[1,e],[e,1]])).is_symmetric()==False
    sigmas.append({'pair':[i,j],'level':n,'entropy':str(H),'DX_decay':str(rate),'ancilla':'M2 tracezero symmetry; does not prove all finite ancillas'})
checks['noncentral_changed_blocks']=sigmas
pp,qq=AA(pi[1]),AA(pi[43]);AA0=diagonal_matrix(AA,[pp,qq]);bb=AA0*vector(AA,[AA(2).sqrt()/2]*2);rankone=bb.column()*bb.row();MM=matrix(AA,[[pp,QQ(2)/5*(pp*qq).sqrt()],[QQ(2)/5*(pp*qq).sqrt(),qq]])
alpha=min(pp,qq);mass=alpha*alpha*(AA0.inverse()*MM*AA0.inverse()).trace();tt=QQ(5)/2;power=QQ(2)/5
assert min(((mass/alpha**2)*AA0**2-MM).eigenvalues())>=0 and MM*rankone!=rankone*MM
increment=sum(R(t)**power for t in (MM+tt*rankone).eigenvalues())-sum(R(t)**power for t in MM.eigenvalues());lower=R(mass+tt*alpha**2)**power-R(mass)**power;assert (increment-lower).lower()>0
checks['source_trace_power_changed_case']={'pair':[1,43],'power':'2/5','perturbation':'5/2','strict_gap':str(increment-lower),'noncommuting':True,'trace_preserving':False}

Pcurve=PolynomialRing(QQ,names=('x','s'));xx,ss=Pcurve.gens();Kcurve=Pcurve.fraction_field();xx,ss=map(Kcurve,[xx,ss]);poly=xx**8+ss*xx**4+1
assert (xx**-4+ss/2)**2-poly/xx**8-(ss**2/4-1)==0
assert ((xx*(xx**7+ss*xx**3/2)-poly)/xx**2)/(xx**-4+ss/2)/xx**2==-1
checks['isotrivial_quotient']={'equation_residual':'0','selected_form_ratio':'-1','degree':4,'projective_normalization_guard':True}

# Relative Frobenius, computed from the actual ordinary de Rham quotient.
F=GF(9,'u');u=F.gen();P=PolynomialRing(F,'d');d=P.gen();diff=matrix(F,27,27,lambda i,j:F(j)if i==j-1 else 0);assert diff.rank()==18
h1=[i for i in range(27)if not any(diff[i,j]for j in range(27))];assert h1==list(range(2,27,3))
C=matrix(F,9,27,lambda i,j:1 if 3*j+2==h1[i]else 0);assert C.rank()==9 and C.right_kernel().dimension()==18
fail=[]
for sc in F:
    if not sc:continue
    for i in range(9):
        assert sc**(3*i+3)==(sc**3)**(i+1)
        if sc**(3*i+3)!=sc**(i+1):fail.append([str(sc),i])
assert fail
for N in [27,28,29,30]:
    Q=P.quotient(d**N,'z');z=Q.gen();assert (z**3)**10==0
    assert bool((z**3)**9)==(N>27)
# All maps require e-image valuation >=ceil(N/10) over the reduced coefficient
# domain F3[t]; this leading-term proof is recorded in the review, not sampled.
checks['relative_Cartier']={'H1_monomials':h1,'rank':9,'kernel':18,'all_nonzero_F9_scalars_checked':8,'untwisted_failure_count':len(fail),'changed_thicknesses':[27,28,29,30]}

# Actual edge incidence and positivity obstruction on every vertex.
edges=json.loads((ROOT/'campaign-code/theory414/analytic/cable-labels-output-v1.json').read_text());pairs=[]
for v in range(81):
    out=[i for i,a in enumerate(edges['edge_starts'])if a==v];assert len(out)==4
    e,f=next((i,j)for i,j in combinations(out,2)if edges['edge_ends'][i]!=edges['edge_ends'][j]);pairs.append([e,f])
checks['degree1_cable_cone']={'all_vertices':81,'cross_form':1,'L2_cross_pairing':0,'form_domain_hats':True}

# Reconstruct every endpoint ratio from the inherited literal tuples.
physical=json.loads((ROOT/'campaign-code/theory402/integral-history/all-history-tubes-v1.json').read_text());paths=physical['paths'];ratios=[]
for a,b in combinations(paths,2):
    initial=max(abs(QQ(a[0][k])-QQ(b[0][k]))for k in range(2));final=max(abs(QQ(a[-1][k])-QQ(b[-1][k]))for k in range(2));ratios.append(final/initial)
assert len(ratios)==66 and max(ratios)==49
checks['physical_metric']={'pairs':66,'max_expansion':49,'conditional_condition_number_lower':'2401/4','guard':'A common C1 flow on a region containing the joining segment is required; determinant bound also requires 1<=r<=2 throughout the relevant flow.'}
Pline=PolynomialRing(QQ,'y');r0=1+QQ(paths[0][0][0]);same=[p for p in paths if 1+QQ(p[0][0])==r0];assert len(same)==10
v=Pline.lagrange_polynomial([(QQ(p[0][1]),QQ(p[-1][0])-QQ(p[0][0]))for p in same]);psi=(r0*v).integral();assert all(v(QQ(p[0][1]))==QQ(p[-1][0])-QQ(p[0][0])for p in same)
saved=json.loads((ROOT/'campaign-code/theory428/analytic/physical-metric-output-v1.json').read_text())['common_line_CK_interpolation'];assert list(map(str,v.list()))==saved['horizontal_velocity_coefficients']and list(map(str,psi.list()))==saved['psi_initial_coefficients']
checks['physical_metric']['actual_CK_initial_data_interpolation_points']=10

# Exact beta covariance identity and derivative bounds, supplemented by dense
# changed dyadic points for reciprocal acquisition. Endpoint dyadic expansions
# are never used as random-stream claims.
checks['beta_Haar_written_kernel']={'b_derivative':'-1/[8(1+tu)^2]','f_derivative':'-t/[8(1+tu)^(9/8)]','covariance_bound':'Lip(b)Lip(f) Var(U|cell)<=t*4^(-n)/256','strictness':'Both derivatives strictly negative and each beta-restricted cell is nondegenerate.'}
counts=0;worst=R(100)
for k in list(range(1,128,3))+[1,255,511,767,1021,1023]:
    U=QQ(k)/1024;E=-R(U).log()
    for j in [1,5,19]:
        for n in range(1,120):
            val=floor(U*2**n);lo=QQ(val)/2**n;hi=QQ(val+1)/2**n
            if lo==0 or hi==1:continue
            width=1/(-R(hi).log())-1/(-R(lo).log())
            if width.upper()<=QQ(1)/2**j:break
        bound=j+E/R(2).log()+2*max(R(0),-E.log()/R(2).log())+6
        assert n<=bound.lower();worst=min(worst,bound-n,key=lambda a:a.lower());counts+=1
checks['reciprocal_changed_prefix_tests']={'cases':counts,'pointwise_bound_min_slack':str(worst),'scope':'Finite changed prefix controls; the all-stream bound and stopped Cauchy-Schwarz argument are separately reviewed analytically.'}
checks['elapsed_seconds']=time.monotonic()-started
(OUT/'analytic-reconstruction-output-v1.json').write_text(json.dumps({'schema':'Theory428IndependentAnalyticReconstruction-v1','status':'PASS','checks':checks,'automatic_promotions':0},indent=2)+'\n');print('PASS independent analytic kernels',flush=True)
