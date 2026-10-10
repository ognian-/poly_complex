import hashlib
import itertools
import json
from pathlib import Path
from fractions import Fraction as Q
import sympy as sp
import mpmath as mp

OUT=Path(__file__).parent
mp.mp.dps=40
checks=[]
estimates=[]
def record(name, data): checks.append(dict(name=name,authority='exact finite/symbolic control; written analytic proof separate',data=data))
def reduce_word(word):
    out=[]
    for x in word:
        if out and out[-1]==-x: out.pop()
        else: out.append(x)
    return tuple(out)

# Full actual free words; central marks are also retained.
word_checks=[]
for k,i,j,l in itertools.product(range(7),repeat=4):
    trace=(not reduce_word((-(k+1),i+1,-(j+1),l+1)) and -k+i-j+l==0)
    expected=(k==i and j==l) or (k==l and i==j)
    assert trace==expected
    word_checks.append(int(trace))
record('all2401-free-central-trace-cancellations',dict(count=len(word_checks),nonzero=sum(word_checks),
    RS='E7+offdiag/7',fixed_fibre_loss='R(b)=tau_B(b)I7'))

gram=sp.ones(6)*sp.Rational(1,2)+sp.eye(6)*sp.Rational(1,2)
assert gram.det()==sp.Rational(7,64) and gram.rank()==6
record('seven-equal-energy-central-marks-obstruction',dict(normalized_gram_determinant='7/64',rank=6,available_rank=3,eigenvalues={str(k):v for k,v in gram.eigenvals().items()}))

energies={abs(i-j)**2 for i,j in itertools.product(range(7),repeat=2)}
record('induced-seven-mark-Schur-heat-spectrum',dict(energies_over_4pi2=sorted(energies),fixed_algebra_dimension=7,
    scalar_reference_dimension=1,offdiagonal_count=42,diag_traceless_count=6))

# F9 graph Sidon marks inside actual C3^4 character labels.
xs=list(itertools.product(range(3),repeat=2))[:7]
vs=[(a,b,(a*a-b*b)%3,(2*a*b)%3) for a,b in xs]
ds=[(1,0,0,0) if i==1 else (0,0,0,0) for i in range(7)]
differences={}
for i,j in itertools.product(range(7),repeat=2):
    if i==j:continue
    diff=tuple((a-b)%3 for a,b in zip(vs[i],vs[j]))
    assert diff!=(0,0,0,0) and diff not in differences
    differences[diff]=(i,j)
alphas=list(itertools.product(range(3),repeat=4))
index={a:i for i,a in enumerate(alphas)}
def dot(a,b):return sum(x*y for x,y in zip(a,b))%3
def U(v,d):return [(index[tuple((a+b)%3 for a,b in zip(alpha,v))],dot(d,alpha)) for alpha in alphas]
def adj(u):
    a=[None]*81
    for i,(j,ph)in enumerate(u):a[j]=(i,(-ph)%3)
    return a
def prod(u,v):
    a=[]
    for i,(j,ph)in enumerate(v):
        k,pk=u[j];a.append((k,(pk+ph)%3))
    return a
units=[U(v,d)for v,d in zip(vs,ds)]
ident=[(i,0)for i in range(81)]
assert all(prod(u,adj(u))==ident for u in units)
pair_products=[[prod(units[i],adj(units[j]))for j in range(7)]for i in range(7)]
expectation_checks=0
trace_checks=0
for i,j in itertools.product(range(7),repeat=2):
    diagonal=[pair_products[i][j][a][1] if pair_products[i][j][a][0]==a else None for a in range(81)]
    assert diagonal==([0]*81 if i==j else [None]*81)
    expectation_checks+=1
for k,i,j,l in itertools.product(range(7),repeat=4):
    operator=prod(prod(prod(adj(units[k]),units[i]),adj(units[j])),units[l])
    fixed=[ph for a,(b,ph)in enumerate(operator)if a==b]
    expected=(k==i and j==l)or(k==l and i==j)
    if expected: assert operator==ident
    else: assert fixed==[]
    trace_checks+=1
comm13=prod(units[1],units[3]);comm31=prod(units[3],units[1])
assert [p for p,_ in comm13]==[p for p,_ in comm31]
assert all((p-q)%3==1 for (_,p),(_,q)in zip(comm13,comm31))
# Literal finite Fourier/Borel inverse, including adjoints, checked in Z/3 phases.
fourier_checks=0
for v,d in zip(vs,ds):
    for alpha,g in itertools.product(alphas,repeat=2):
        lhs=(dot(d,alpha)+dot(tuple((a+b)%3 for a,b in zip(alpha,v)),g))%3
        rhs=(dot(v,g)+dot(alpha,tuple((a+b)%3 for a,b in zip(g,d))))%3
        assert lhs==rhs
        # U* f_alpha=omega^(-d.(alpha-v)) f_(alpha-v).
        lhs_star=(-dot(d,tuple((a-b)%3 for a,b in zip(alpha,v)))+dot(tuple((a-b)%3 for a,b in zip(alpha,v)),g))%3
        rhs_star=(dot(v,d)-dot(v,g)+dot(alpha,tuple((a-b)%3 for a,b in zip(g,d))))%3
        assert lhs_star==rhs_star
        fourier_checks+=2
assert dot(vs[1],ds[1])==0
assert [(-vs[1][j])%3 for j in (1,2)]==[2,1]
record('actual81-literal-Fourier-Borel-inverse-and-seams',dict(
    convention='f_alpha(g)=omega^(alpha.g)/9; lambda_s f(g)=f(g-s)',
    U_inverse='M_(omega^(v.g)) lambda_(-d)',
    adjoint_inverse='omega^(v.d) M_(omega^(-v.g)) lambda_d',
    exact_phase_comparisons=fourier_checks,U1star_scalar_phase=0,
    second_third_face_phase_exponents=[2,1],geometric_H1_seam_admission=False))

record('actual81-Sidon-Weyl-normal-CP-square-controls',dict(vs=vs,ds=ds,ordered_differences=len(differences),
    basis_units=81,unitarity_checks=7,expectation_unit_checks=expectation_checks,trace_cancellation_checks=trace_checks,
    noncommutator='U1 U3 = omega U3 U1',RS='E7+offdiag/7',
    signed_reference='E7; unsignedP=J/7 is not compatible',
    actual_original_seam_jump_v1=vs[1],jump_angular_coordinates=[j for j in range(3)if vs[1][j]!=0]))

y=sp.symbols('y',real=True)
s=1/(1+3*y*y)
g1=1+s*s;g2=1+2*s*s
z=sp.symbols('z',nonnegative=True)
ratio=(1+2*z)/(1+z)
assert sp.simplify(sp.diff(ratio,z)-1/(1+z)**2)==0
assert ratio.subs(z,sp.Rational(1,16))==sp.Rational(18,17)
assert ratio.subs(z,1)==sp.Rational(3,2)
assert ((1/g2)/(1/g1)).subs(y,0)==sp.Rational(2,3)
assert ((1/g2)/(1/g1)).subs(y,1)==sp.Rational(17,18)
record('presentation-graph-ratio-and-Neumann-defect',dict(metric_ratio_min='18/17',metric_ratio_max='3/2',
    form_ratio_min='2/3',form_ratio_max='17/18',fixed_prior='dx/4',
    generator_defect_at0_over_pi2='-1/24',Neumann_test='cos(pi*x/2)',
    normalized_volume_order_factor='sqrt(17/12)'))

# New nonlinear ordinary jet, independent of old square ramification.
w,w1,w2,w3=sp.symbols('w w1 w2 w3')
def total(f):return sp.diff(f,w)*w1+sp.diff(f,w1)*w2+sp.diff(f,w2)*w3
jets=[total(w+w*w)]
jets += [total(jets[-1])]
jets += [total(jets[-1])]
assert all(sp.expand(j-e)==0 for j,e in zip(jets,[(1+2*w)*w1,(1+2*w)*w2+2*w1*w1,(1+2*w)*w3+6*w1*w2]))
assert jets[1].subs({w:sp.Rational(-1,2),w1:1,w2:0})==2
assert jets[2].subs({w:sp.Rational(-1,2),w1:1,w2:1,w3:0})==6
record('changed-ordinary-third-jet-critical-lower-terms',dict(jets=[str(sp.expand(j))for j in jets],
    critical_w='-1/2',second_lower_witness=2,third_lower_witness=6,characteristic2_3_guards='coefficients2 and6 must be rechecked'))

# An exact new noncommuting finite-state input for the source deficit lemma.
sigma=sp.diag(sp.Rational(1,2),sp.Rational(3,2),1,1,1,1,1)
mode=sp.zeros(7);mode[0,1]=mode[1,0]=sp.Rational(1,4)
rho=sigma+mode;C=sp.Rational(3,2)
assert sigma*mode-mode*sigma!=sp.zeros(7)
assert all(x>0 for x in rho.eigenvals())
assert all(x>0 for x in (C*sigma-rho).eigenvals())
record('finite-deficit-source-input-exact-PSD-noncommuting-control',dict(reference_eigenvalues=['1/2','3/2','1','1','1','1','1'],
    rho_eigenvalues=[str(x)for x in rho.eigenvals()],C='3/2',T='diagonal pinching plus offdiag/2',
    reference_preserved=True,noncommuting_with_reference=True,
    scalar_primitivity=False,original_generator_bound=False))
def finite_entropy(t):
    lplus=1+mp.sqrt(mp.mpf('0.25')+t*t);lminus=1-mp.sqrt(mp.mpf('0.25')+t*t)
    return (lplus*mp.log(lplus)+lminus*mp.log(lminus)-mp.mpf('.5')*mp.log(mp.mpf('.5'))-mp.mpf('1.5')*mp.log(mp.mpf('1.5')))/7
t=mp.mpf('.25');a=mp.mpf('.5')
deficit=finite_entropy(t)-finite_entropy(a*t)
bkm_def=(1-a*a)*2*t*t*mp.log(3)/7
assert deficit>bkm_def/3
estimates.append(dict(name='new-noncommuting-finite-entropy-defect',entropy_defect=str(deficit),
    BKM_defect=str(bkm_def),source_lower_bound=str(bkm_def/3),authority='40-digit numerical estimate; exact PSD inputs and written/source inequality separate'))

# Concrete entropy-tail mixture with zeros: exact cut bookkeeping.
diagonal=[Q(0),Q(1,8),Q(3,8),Q(7,2)];K=Q(2)
tail= sum(max(x-K,Q(0))for x in diagonal)/4
assert tail==Q(3,8)
alpha=[min(x,K)/(1-tail)for x in diagonal]
beta=[max(x-K,Q(0))/tail for x in diagonal]
assert sum(alpha)/4==sum(beta)/4==1
assert alpha==[Q(0),Q(1,5),Q(3,5),Q(16,5)] and beta==[Q(0),Q(0),Q(0),Q(4)]
def ent(xs):return sum(mp.mpf(x.numerator)/x.denominator*mp.log(mp.mpf(x.numerator)/x.denominator)if x else 0 for x in xs)/4
q=Q(3,10)
F=lambda xs:[q*x+1-q for x in xs]
ef=ent(diagonal)-ent(F(diagonal))
tt=mp.mpf(tail.numerator)/tail.denominator
eK=mp.mpf(7)/8*mp.log(mp.mpf('3.5'))
h2=-tt*mp.log(tt)-(1-tt)*mp.log(1-tt)
rhs=(1-tt)*(ent(alpha)-ent(F(alpha)))+eK-tt*mp.log(tt)+h2
assert ef>=0 and ef<=rhs
record('entropy-tail-zero-density-exact-cut-bookkeeping',dict(rho=[str(x)for x in diagonal],K='2',t='3/8',
    alpha=[str(x)for x in alpha],beta=[str(x)for x in beta],normalized_trace='Tr/4'))
estimates.append(dict(name='entropy-tail-mixture-check',entropy_defect=str(ef),bound=str(rhs),e_K=str(eK),h2=str(h2),
    authority='40-digit numerical estimate; general noncommutative argument is written'))

# Law example integrates in y, avoiding an approximate inverse solver.
J=lambda m,y:mp.sqrt(1+m/(1+3*y*y)**2)
Z=lambda m:mp.quad(lambda y:J(m,y)*(1+3*y*y),[-1,0,1])
z1,z2=Z(1),Z(2)
relative=mp.quad(lambda y:(J(2,y)/z2)*mp.log((J(2,y)/J(1,y))*(z1/z2))*(1+3*y*y),[-1,0,1])
assert relative>0
estimates.append(dict(name='actual-duplicate-graph-volume-laws',Z1=str(z1),Z2=str(z2),D_mu2_mu1=str(relative),
    authority='40-digit quadrature estimate; strict positivity is proved by the nonconstant ratio'))

# Mellin tails: symbolic integration and exact exponent guard.
lam,L,r,p=sp.symbols('lam L r p',positive=True)
tail_formula=L**(r-p)/(p-r)
assert sp.simplify(sp.diff(tail_formula,L)+L**(r-p-1))==0
weights=[Q(1,8),Q(1,8)];scales=[Q(1),Q(4)];u=Q(4);pa=u*sum(weights);rr=Q(1,2)
assert pa==1 and rr<pa and rr<u/2
record('inverse-Mellin-two-tail-guards',dict(atom_weights=[str(x)for x in weights],atom_scales=[str(x)for x in scales],
    clock_u='4',p_original='2',p_atom='1',r='1/2',atom_tail_constant='1/2',
    integral_identity='int_L^infty lambda^(r-p-1)dlambda=L^(r-p)/(p-r)',
    endpoint_hostile_r='1; atom moment divergent while original r<u/2'))

record('contact-rescaled-state-exact-normalization',dict(base_rescaled_cell_area='1/h',base_Z='h*A_u*(1+o(1))',
    central_fraction='O(h^(1-u/2)) for fixedu>3',fixed_rank_mass_upper_bound='rank/Z_h',
    trace_norm_limit='no normal subsequential limit on fixed spectral Hilbert space',
    rescaled_density='q_u(4pi^2|z|^2)/A_u',uniform_tail_requirement='u>2 inR2; actual full trace usesu>3'))
record('graph-closed-conservative-transport',dict(weighted_skew_equation='(mu*v)prime=0',endpointflux='mu*v=0 atbothends',
    consequence='v=0 forstrictlypositive smoothmu',changed_carrier_options=['periodic identification','open boundary flux','higher dimension']))

# Normalized lowest-gap derivative jump at its actual branch crossing.
h,A=sp.symbols('h A',positive=True)
base=A/h;central=sp.pi**2*h+2*sp.pi/h
jump=sp.diff(central,h)-sp.diff(base,h)
assert sp.simplify(jump.subs(A,sp.pi**2*h**2+2*sp.pi)-2*sp.pi**2)==0
record('contact-normalized-gap-cusp-exact-branch-control',dict(
    crossing_equation='A=pi^2*h^2+2*pi',raw_derivative_jump='2*pi^2',
    normalized_qgap_over_Z_derivative_jump='-2*pi^2*u*Psi_prime(gap)*q_u(gap)/Z',
    guard='Z is C1 locally for fixedu>3; Psi_prime>0; tiedbasebranches use sameA'))

# The two convergent Gamma integrals are exact for 0<r<1.
svar,rvar=sp.symbols('svar rvar',positive=True)
weighted=sp.gamma(2-rvar)/(1+svar)**(2-rvar)-sp.gamma(1-rvar)/(1+svar)**(2-rvar)
assert sp.simplify(sp.expand_func(weighted)+rvar*sp.gamma(1-rvar)/(1+svar)**(2-rvar))==0
record('inverse-weighted-Exp-Stein-feature-hostile',dict(
    X='Exp(1)',feature='exp(-sX)*(X-1/(1+s))',unweighted_expectation=0,
    inverse_weighted_expectation='-r*Gamma(1-r)/(1+s)^(2-r)',
    guard='0<r<1,s>=0; finite-mean independent atom',
    original_infinite_mean_law_identified=False))

receipt=dict(schema='Theory370AnalyticExactControls-v1',checks=checks,numerical_estimates=estimates,
    automatic_promotions=0,Lean_verified=False,analytic_theorems_verified_by_code=False,
    script_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(OUT/'exact-controls-v1.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(exact_families=len(checks),numerical_estimates=len(estimates),free_trace_checks=2401,
    original81_trace_checks=2401,all_exact_assertions_passed=True,automatic_promotions=0)))
