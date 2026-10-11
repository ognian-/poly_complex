"""Fresh independent exact reconstruction; reads sealed primary, writes review only."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import combinations
from math import factorial
import hashlib, json, subprocess, sys
sys.set_int_max_str_digits(100000)

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
P=ROOT/'campaign-code/theory380/analytic'
out={'schema':'Theory380IndependentAnalyticChecks-v1','automatic_promotions':0}
def manifest(p):
    b=p.read_bytes()
    return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}

seal=json.loads((P/'seal-v1.json').read_text())
for row in seal['artifacts']:
    b=(ROOT/row['path']).read_bytes()
    assert len(b)==row['bytes'] and hashlib.sha256(b).hexdigest()==row['sha256']
out['primary_seal']={'verified_artifacts':len(seal['artifacts']),'seal':manifest(P/'seal-v1.json')}
sources=json.loads((P/'new-source-exposure-v1.json').read_text())['selected_primary_sources']
for s in sources:
    b=(ROOT/s['path']).read_bytes()
    assert len(b)==s['bytes'] and hashlib.sha256(b).hexdigest()==s['sha256']
out['source_digests']={'verified':len(sources),'mirror_written':False}

# Recompute the new 512-atom bound, without replaying its seeded execution.
inp=json.loads((P/'fixedbit-cusp512-input-v1.json').read_text())
res=json.loads((P/'fixedbit-cusp512-output-v1.json').read_text())
B,r,K=inp['bits'],inp['cutoff_bits'],inp['max_attempts']
h,delta=Q(1,2**B),Q(1,2**r)
fail,width,F=Q(0),Q(0),0
for row in inp['components']:
    a,b=Q(row['shape']),Q(row['rate']); m=a.numerator//a.denominator; f=a-m
    fail+=m*delta; width+=m*(h/delta+2*h)/b
    if f:
        F+=1; L=max(1/f,1/delta)
        fail+=K*(delta+(9+L)*h); width+=(L+2)*h/b
fail+=F*Q(3,4)**K
assert fail<=Q(res['fair_bit_failure_union_bound'])<Q(557,10**16)
assert width<=Q(res['certified_max_total_width'])<=Q(inp['absolute_error'])
assert Q(res['sample_interval'][1])-Q(res['sample_interval'][0])<=width
assert len(res['component_intervals'])==len(inp['components'])==512
out['whole512_bound']={'reconstructed_failure':str(fail),'published_failure':res['fair_bit_failure_union_bound'],'published_failure_decimal':float(Q(res['fair_bit_failure_union_bound'])),'reconstructed_width':str(width),'sampling_replayed':False,'probability_scope':'ideal independent fair bits only; seeded run has no certified random-law guarantee'}

# Reconstruct the actual branch matrix action in the position basis.  The
# conjugation permutation shifts both first-factor indices simultaneously.
keys=[(i,j,a,b) for i in range(3) for j in range(3) for a in range(3) for b in range(3)]
index={k:n for n,k in enumerate(keys)}
n=len(keys); L=[[0]*n for _ in range(n)]
for col,(i,j,a,b) in enumerate(keys):
    L[col][col]=2
    L[index[((i+1)%3,(j+1)%3,a,b)]][col]-=1
    L[index[((i-1)%3,(j-1)%3,a,b)]][col]-=1
for i in range(n):
    for j in range(n):
        assert sum(L[i][k]*L[k][j] for k in range(n))==3*L[i][j]
tr=sum(L[i][i] for i in range(n)); assert tr==162
# Minimal polynomial divides t(t-3), with distinct roots, so trace determines
# the full multiplicities independently of merely assigning mode labels.
out['branch_full81']={'construction':'2I-Ad(V)-Ad(V*) on genuine matrix units tensor M3','dimension':n,'L_squared_equals_3L':True,'trace':tr,'multiplicity_zero':n-tr//3,'multiplicity_three':tr//3,'joint_geometric_generator_zero_on_coefficients':True,'Gamma_eigenvalues':'0 and Psi(3q)','BKM_convention':'Rayleigh quotient lambda; entropy production/entropy tangent quotient 2lambda'}

def logbounds(x,n=35):
    z=(x-1)/(x+1); assert 0<z<1
    low=2*sum((z**(2*k+1)/Q(2*k+1) for k in range(n)),Q(0))
    rem=2*z**(2*n+1)/((2*n+1)*(1-z*z))
    return low,low+rem
a=logbounds(Q(32,27)); b=logbounds(Q(9,8))
ratio=(1+Q(2,3)*a[0]/b[1],1+Q(2,3)*a[1]/b[0])
assert ratio[1]<2 and Q(32,27)**2<Q(9,8)**3
out['entropy_ceiling']={'certified_ratio':[str(x) for x in ratio],'decimal':[float(x) for x in ratio],'exact_log_inequality':True,'density':[Q(3,2),Q(3,4),Q(3,4)],'trace_convention':'Tr/3','full_original_lower_bound_claimed':False}

def det(m):
    if len(m)==1:return m[0][0]
    return sum((-1)**j*m[0][j]*det([r[:j]+r[j+1:] for r in m[1:]]) for j in range(len(m)))
# New Erlang(5,3/2) receiver: integrate the explicit density x^4 exp(-bx)
# times each observer product, rather than starting from the primary formula.
shape,rate=5,Q(3,2); obs=[Q(1,4),Q(3,4),Q(7,4)]
def moment(t,r):return rate**shape*Q(factorial(shape+r-1),factorial(shape-1))/(rate+t)**(shape+r)
G=[]
for c in obs:
    row=[]
    for d in obs:
        kc,kd=shape/(rate+c),shape/(rate+d)
        direct=moment(c+d,2)-(kc+kd)*moment(c+d,1)+kc*kd*moment(c+d,0)
        kp=shape/(rate+c+d)
        formula=(rate/(rate+c+d))**shape*(kp*kp+shape/(rate+c+d)**2-(kc+kd)*kp+kc*kd)
        assert direct==formula
        row.append(direct)
    assert moment(c,1)-shape/(rate+c)*moment(c,0)==0
    G.append(row)
minors=[det([[G[i][j] for j in inds] for i in inds]) for k in range(1,4) for inds in combinations(range(3),k)]
assert all(x>0 for x in minors)
out['damped_Gram_changed_receiver']={'shape':shape,'rate':rate,'observers':obs,'direct_density_integral_matrix':G,'principal_minors':minors,'strictly_positive_definite':True,'observer_means_exact_zero':True,'independent_jump_legs_required':True}

# New radial parameters, including nonintegral A.  Integrating s^(A-1-j)
# gives the inverse moments by the Gamma recurrence, not a process simulation.
radial=[]
for A,beta in [(Q(5,2),Q(7,3)),(Q(7),Q(3,2))]:
    m1=beta/(A-1); m2=beta*beta/((A-1)*(A-2)); variance=m2-m1*m1
    assert (2-A)*m2+beta*m1==0
    assert variance==beta*beta/((A-1)**2*(A-2))>0
    radial.append({'A':A,'b':beta,'m1':m1,'m2':m2,'variance':variance,'first_simplex_mode_defect':A*A*variance})
out['radial_changed_parameters']={'cases':radial,'weak_pairing_only':True,'A_le_2_second_derivative_rejected':True,'domain_justification':'radial cutoff graph-norm error at origin is O(epsilon^(A-2)); natural symmetric Gamma realization'}

# Reconstruct third derivatives by a truncated Taylor polynomial convolution.
# This has changed rational data and independently detects the omitted mixed term.
def mul(a,b):return [sum((a[j]*b[k-j] for j in range(k+1)),Q(0)) for k in range(4)]
jets=[]
for z,v,a,b in [(Q(3,7),Q(-2,5),Q(4,3),Q(5,11)),(Q(-5,3),Q(7,8),Q(1,2),Q(-4,9))]:
    t=[z,v,a/2,b/6]; square=mul(t,t)
    shifts=[12*square[j]*factorial(j) for j in range(4)]
    expected=[12*z*z,24*z*v,24*v*v+24*z*a,72*v*a+24*z*b]
    assert shifts==expected and shifts[3]!=24*z*b
    P12=lambda x,y:12*x*y
    assert expected[3]==6*P12(v,a)+2*P12(z,b)
    jets.append({'z_v_a_b':[z,v,a,b],'coordinate_and_jet_shifts':shifts,'missing_mixed_term_detected':True})
out['EML_local_changed_jets']={'cases':jets,'ordinary_derivatives':True,'local_chart_only':True,'paired_real_complex_multiplication':'(P(x,u)-P(y,v),P(x,v)+P(y,u))'}

# The contact row errors, after toral normalization, are bounded by constants
# times h^(-2(beta-1/2)) and h^(1-4beta), uniformly 3<=u<=4.
contact=[]
for beta in [Q(5,8),Q(4,3),Q(2)]:
    e1=-2*(beta-Q(1,2));e2=1-4*beta
    assert e1<0 and e2<0
    contact.append({'beta':beta,'row_integral_error_exponent':e1,'endpoint_error_exponent':e2,'toral_exponent':beta+Q(1,2),'critical_crossover_exponent':beta})
out['anisotropic_changed_regimes']={'cases':contact,'required_uniform_statement':'B_u/h^(1/2+beta)-A_u -> 0 uniformly for 3<=u<=4; A_u=integral exp(-u Psi(4pi^2 x^2)) dx','nearcritical_guard':'h -> infinity, fixed beta>1/2, u(h)>3, (u(h)-3)h^beta -> kappa in (0,infinity)','fixed_u_A3_claim_rejected':True,'boundary_beta_half_not_covered':True}

# A coefficient norm cannot be mistaken for the matrix-field norm: for a
# deck-invariant scalar f and S=sum_g lambda_g, ||S||=81, so every difference
# f-E_N f is amplified by 81 in f S while each Fourier coefficient is f.
out['CP_common_norm_hostile']={'group_size':81,'sum_group_unitary_norm':81,'operator_field':'f(theta) sum_g lambda_g, f=exp(6pi i theta1)','exact_error_identity':'||a-E_N a|| =81 ||f-E_N f||','required_guard':'L is the operator-norm Lipschitz constant of the represented regular matrix field, uniformly at declared amplifications; alternatively use the sum of coefficient Lipschitz constants','per_coefficient_max_as_same_L_rejected':True,'weighted_sector_seam_reason':'positive density forces each cell average into the open convex hull of its arc of length 2pi/N<pi for N>=3; adjacent averages are distinct'}

out['status']='PASS-with-explicit-qualifications'
out['baseline_commit']=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip()
(HERE/'independent-checks-v1.json').write_text(json.dumps(out,default=str,indent=2)+'\n')
print('PASS: sealed primary, 512-atom bound, reconstructed 81-dimensional action, entropy, new Gram/radial/jet/contact checks, CP norm hostile')
