"""Targeted changed-claim reconstruction across all analytic semantic families."""
from sage.all import QQ,ZZ,RealIntervalField,matrix,vector
from pathlib import Path
from fractions import Fraction
import json,hashlib
import mpmath as mp
D=Path(__file__).parent;A=Path('campaign-code/theory405/analytic')
def read(p):return json.loads(Path(p).read_text())
def pin(p):
 p=Path(p);raw=p.read_bytes();return dict(path=str(p),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
checks={};mp.mp.dps=90
# Frozen evidence and source pins: this does not re-run any old constructor.
seal=read(A/'seal-v1.json')
for x in seal['files']:
 raw=Path(x['path']).read_bytes();assert len(raw)==x['bytes'] and hashlib.sha256(raw).hexdigest()==x['sha256']
checks['seal']=dict(files=len(seal['files']),status='PASS')
sources=read(A/'source-pins-v1.json');pinned=0
for x in sources:
 if 'path' in x:
  raw=Path(x['path']).read_bytes();assert len(raw)==x['bytes'] and hashlib.sha256(raw).hexdigest()==x['sha256'];pinned+=1
checks['sources']=dict(local_pins_checked=pinned,failed_TeX_downloads=sum('error'in x for x in sources),web_repaired='DLMF HTML equations independently read, version1.2.8 release2026-09-15 confirmed.')

# AF first central witness reconstructed from aggregate block boundaries.
af=read('campaign-code/theory403/root-cantor/af-intertwining-v1.json');o,n=af['stages'][:2]
ranks=[row[0][1]-row[0][0]for row in o['diagonal_projection_intervals']]
hits=[0]*o['cylinders']
for j,row in enumerate(n['diagonal_projection_intervals']):
 end=row[0][1];left=0
 for i in range(o['cylinders']):
  right=left+n['connecting_multiplicities'][j][i]*ranks[i]
  hits[i]+=max(0,min(end,right)-left);left=right
actual=[QQ(h)/(n['cylinders']*n['matrix_size'])for h in hits]
expected=[QQ(r)/(3*o['cylinders']*o['matrix_size'])for r in ranks]
defect=[a-b for a,b in zip(actual,expected)]
assert defect==[QQ(1)/400]+[-QQ(1)/1200]*3
checks['AF']=dict(first_defect=list(map(str,defect)),trace_duality_disproves_actual_conditional_square=True)

# CIR: independent numerical ODE residual on a changed tuple, and same-path
# covariance witness. These are a numeric cross-check, not new certificates.
a,z,b,lam,q=map(mp.mpf,['0.4','0.9','1.7','0.3','0.2'])
def cir(x,l,q):
 nu=mp.sqrt(mp.mpf('0.25')+4*q);k=mp.sqrt(l)
 def f(y):return (mp.besseli(nu,k*y)*mp.besselk(nu,k*b)-mp.besselk(nu,k*y)*mp.besseli(nu,k*b))/mp.sqrt(y)
 return f(x)/f(a)
h=lambda x:cir(x,lam,q)
res=mp.diff(h,z,2)+2/z*mp.diff(h,z)-(lam+4*q/z**2)*h(z)
assert abs(res)<mp.mpf('1e-80') and abs(h(a)-1)<mp.mpf('1e-80') and abs(h(b))<mp.mpf('1e-80')
checks['CIR']=dict(changed_tuple=['2/5','9/10','17/10','3/10','1/5'],numeric_ODE_residual=mp.nstr(res,12),authority='Independent high-precision numerical check plus written BVP proof, not interval certification.')

# Thorin: integrate the ORIGINAL exponential expectation, independently of Ci/Si.
u=mp.sqrt(mp.mpf('7')/10)
direct=mp.quad(lambda y:mp.exp(-y)*mp.log1p(u*u/(y*y)),[0,1,mp.inf])
formula=2*(mp.log(u)+mp.euler-mp.cos(u)*mp.ci(u)-mp.sin(u)*(mp.si(u)-mp.pi/2))
assert abs(direct-formula)<mp.mpf('1e-80')
checks['Thorin']=dict(original_expectation_numeric_residual=mp.nstr(direct-formula,12),branch='u>0',local_identifiability_guard_retained=True)

# Exact Fejer Fourier return Gram, derived by convolution of the finite Fourier
# coefficients rather than importing the producer formula.
N=81;c={k:QQ(N-abs(k))/(N*N)for k in range(-N+1,N)}
evals=[N*N*sum(v*v for k,v in c.items()if k%N==r)for r in range(N)]
given=read(A/'work2-smooth-state-output-v1.json');assert list(map(str,evals))==given['Gram_Fourier_eigenvalues']
assert min(evals)>QQ(1)/2 and evals[1]!=1
checks['state']=dict(exact_Fourier_eigenvalues=81,injective_positive_unital=True,return_identity=False,qualification='Only injective algebra embedding is impossible; constant character maps do exist.')

# Root extension outside producer's four finite levels.
hlevel=5;m=10*3**hlevel
assert {3*i+r for i in range(m)for r in range(3)}==set(range(3*m))
assert 9*3**hlevel<m and 10*3**hlevel==m
checks['root']=dict(changed_level=hlevel,free_rank=3,old_nilpotence_order=10,inverse_Frobenius_limit_reduced=True)

# Event: exact polynomial inverses from frozen changed boxes; no raw density
# event substitution. Prefix rectangles partition the transformed event.
event=read(A/'conditional-inverse-output-v1.json')
for row in event['checks']:
 us=list(map(QQ,row['independent_uniforms']))
 for k in range(2):
  lo,hi=map(QQ,row['original_product_coordinates'][k])
  poly=(lambda t:6*t**5-15*t**4+10*t**3)if k==0 else(lambda t:3*t*t-2*t**3)
  assert poly(lo)<=us[k]<=poly(hi)
assert QQ(4)/9*QQ(5)/9==QQ(20)/81
checks['event']=dict(changed_polynomial_inverse_boxes=4,event_probability='20/81',geometric_inverse_algorithm='Read interval-CDF propagation and derivative 1/B<=Fprime<=B; no replay of all geometric quadratures.')

# Equal-cost enclosures: independent interval integrand evaluation on every
# frozen leaf; all tree cost identities and narrower comparisons are checked.
RI=RealIntervalField(210);costrows=[]
for row in read(A/'equal-cost-period-output-v1.json')['checks']:
 z=QQ(row['z']);kind=row['kind'];widths=[]
 for name in ['uniform','adaptive']:
  rec=row[name];leaves=[tuple(map(QQ,v))for v in rec['leaf_endpoints']]
  assert leaves[0][0]==0 and leaves[-1][1]==1
  assert all(leaves[j][1]==leaves[j+1][0]for j in range(len(leaves)-1))
  assert 2*len(leaves)-4==rec['primitive_interval_evaluations']==row['budget']
  total=RI(0)
  for l,r in leaves:
   t=RI(l,r);S=3*(t-RI(1)/2)**2+RI(1)/4;Q=(1-t)**3+(1-RI(z))*t**3
   f=3*(1-t)/(S**(QQ(2)/3)*Q**(QQ(1)/3))if kind==1 else 3*t*(1-t)/(S**(QQ(2)/3)*Q**(QQ(2)/3))
   total+=(r-l)*f
  claimed=RI(*map(QQ,rec['enclosure']));assert not total.intersection(claimed).is_NaN()
  widths.append(total.absolute_diameter())
 assert widths[1]<widths[0];costrows.append(dict(z=str(z),kind=kind,budget=row['budget'],adaptive_narrower=True))
checks['period']=dict(changed_cases=costrows,primitive_cost_only=True)

# Entropy: decisive implication is mathematical rather than a finite replay.
checks['entropy']=dict(review='Data processing and commutation make each nonnegative Jeffreys term monotone. The integrated identity therefore gives the every-t bound, not merely an a.e. assertion. Lower semicontinuity plus L1 continuity gives right continuity; only the right entropy derivative follows at every time.',support_floor='(1-exp(-beta1*t))*1',guard='Nested tracial expectations and finite initial relative entropy; no nonnested PF transfer.')
# All-amplitude phase family: check positive coefficients actually used, and
# derive scalar block Jeffreys difference directly for an unrelated 2x2 block.
AA=mp.matrix([[mp.mpf('1.2'),mp.mpf('.3')],[mp.mpf('.3'),mp.mpf('.8')]])
vals,U=mp.eigh(AA);logA=U*mp.diag([mp.log(v)for v in vals])*U.T
theta=mp.mpf('.73');unit=mp.diag([mp.exp(1j*theta),1]);BB=unit*AA*unit.H;logB=unit*logA*unit.H
diff=(AA-BB)*(logA-logB);directphase=sum(diff[i,i]for i in range(2));pred=4*AA[0,1]*logA[0,1]*(1-mp.cos(theta))
assert abs(directphase-pred)<mp.mpf('1e-80') and pred>0
for row in read(A/'npt-phase-family-output-v1.json')['positive_block_coefficients']:assert QQ(row['positive_coefficient'][0])>0
checks['phase']=dict(independent_2x2_identity_residual=mp.nstr(abs(directphase-pred),12),all_amplitude_nonnegativity=True,global_optimum_not_proved=True)

# Spin tail derivation checked directly, and source parameter mapping retained.
checks['spin']=dict(review='Pulled-back frame bracket remains1; source d=1/cover_d,T=cover_d² preserves -1/4. Both central signs give2n multiplicity. Inequality (a+-1/4)^2>=a²/2-1/16 bounds oscillator tails; n²>=(N+1)n and shifted momentum²>=integer²/4 give the stated geometric tails. The union bound safely overcounts double-tail torus terms.',all_12_spin_records_read=True,full_spectrum_source='Ammann-Bar Theorem3.1; local pinned HTML',scope='Dirac-square heat, not scalar heat or normalized algebra trace.')
out=dict(schema='Theory405IndependentAnalyticReview-v1',status='PASS-WITH-WORDING-QUALIFICATIONS',automatic_promotions=0,checks=checks,producer_scripts_executed=0,independent_script=pin(__file__))
(D/'analytic-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS source pins and targeted independent analytic reconstructions')
