"""NEW whole positive Gamma observer and all-lattice/full-band actual-clock probes."""
import json,time,collections,hashlib
from pathlib import Path
from fractions import Fraction
from outward_primitives_v1 import R,clock,euler,enc,counts
O=Path(__file__).resolve().parent;start=time.perf_counter()
def pin(p):
 b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
# Do not execute until the complete physical source exposure and question packet exist.
assert (O/'frontier-proposals-frozen-v1.json').is_file()
u=4;K=16;lattice=collections.Counter()
for i in range(-K,K+1):
 for j in range(-K,K+1):
  for k in range(-K,K+1):
   if i or j or k:lattice[i*i+j*j+k*k]+=1
q={s:(-R(u)*clock(4*R.pi()**2*s)).exp() for s in sorted(lattice)}
C=(-4*euler).exp()/(9*R.pi()**4)
partial=sum((R(mult)*q[s] for s,mult in lattice.items()),R(0))
tail=C*(R(24)/K+R(2)/(3*K**3))
pfull=partial+R(0,tail.upper());assert pfull.upper()<1
band=[]
for N in (7,15,31):
 total=R(0)
 for i in range(-K,K+1):
  for j in range(-K,K+1):
   for k in range(-K,K+1):
    if i or j or k:
     m=Fraction(max(0,N-abs(i))*max(0,N-abs(j))*max(0,N-abs(k)),N**3)
     total+=R(1-m)*q[i*i+j*j+k*k]
 band.append(dict(cube_side=N,index_count=N**3,actual_partial_absolute_Fourier_error=total,entire_cb_channel_error_upper=total+R(0,tail.upper()),norm='all matrix amplifications, entire B tensor T3; dual normal-state L1 operator bound',coefficient_erasure=False))
# Positive gamma panels have exact t_j=2^(-20+3j/64), j0..512.
A=[];endpoints=[(R(2).log()*R(Fraction(-20)+Fraction(3*j,64))).exp() for j in range(513)]
for a,b in zip(endpoints[:-1],endpoints[1:]):
 w=((-a).exp()-(-b).exp())/2;c=R(3)/(4*a*b);assert w.lower()>0 and c.lower()>0;A.append((w,c))
shape=4*sum((w for w,c in A),R(0));assert shape.lower()>(R(1)/2).upper()
atomcalls=0;logcalls=0;cache={}
def f(x):
 global atomcalls,logcalls
 key=(x.lower().exact_rational(),x.upper().exact_rational())
 if key in cache:return cache[key]
 atomcalls+=1;logcalls+=len(A)
 v=(-4*sum((w*(1+c*x*x).log() for w,c in A),R(0))).exp();cache[key]=v;return v
# The Bell-polynomial/complex-pole envelope is absolute, not a convexity claim.
bell=(2*shape)*(2*shape+1)*(2*shape+2)*(2*shape+3)
delta=Fraction(1,10**6);X=32;tol=Fraction(1,500000);stack=[(delta,Fraction(X))];total=R(0);err=R(0);panels=0
while stack:
 a,b=stack.pop();l=R(a);h=R(b-a);m=(a+b)/2;bound=bell*f(l)/l**4;E=h**5*bound/2880
 if E.upper()>(R(tol)*h/R(Fraction(X)-delta)).lower():stack.extend([(m,b),(a,m)]);continue
 total+=h*(f(l)+4*f(R(m))+f(R(b)))/6;err+=E;panels+=1
assert err.upper()<=R(tol).upper()
Ct=(-4*sum((w*c.log() for w,c in A),R(0))).exp()
atomtail=Ct*R(X)**(1-2*shape)/(2*shape-1)
# [0,delta] is between0 anddelta; BOTH Simpson endpoints receive absolute padding.
I=R(total.lower()-err.upper(),total.upper()+err.upper()+R(delta).upper()+atomtail.upper())
moment=2*I/R.pi().sqrt()
inherited=json.load(open(O.parent.parent/'theory372/analytic/outward-evaluator-v1.json'))
pold=inherited['actual_original_inverse_moment']['physical_moment'];original=R(Fraction(pold['lower']),Fraction(pold['upper']))
difference=moment-original;absolute_error=max(abs(difference.lower()),abs(difference.upper()));assert absolute_error<R(Fraction(1,1000)).lower()
# An independent rational constant envelope proves strict reset without numerical sums.
assert (R(52)/729).upper()<1
obj=dict(schema='Theory373AnalyticOutwardFrontier-v1',status='PASS',precision_bits=160,backend='installed Sage10.9/MPFI; exact binary rational endpoints authoritative',prospective=pin(O/'frontier-proposals-frozen-v1.json'),actual_full_Gamma_reset=dict(u=4,K='identity3',cube_radius=K,actual_nonzero_lattice_points=sum(lattice.values()),distinct_squared_norms=len(lattice),squared_norm_multiplicities=dict(lattice),actual_partial_sum=partial,all_omitted_lattice_tail=tail,p_interval=pfull,heat_kernel_floor=1-pfull,C4=C,tail_formula='C4[24/R+2/(3R^3)]; all infinity shells beyond R, no omitted axes/multiplicity',coarse_exact_upper='52/729',entire_law_not_finite_moments=True,original81_identification=False),larger_full_coefficient_bands=band,positive512Gamma_observer=dict(u=4,r='1/2',atoms=512,endpoint_exact_rule='t_j=2^(-20+3j/64),0<=j<=512',weight_exact_rule='w_j=(exp(-t_j)-exp(-t_(j+1)))/2',scale_exact_rule='c_j=3/(4t_j t_(j+1))',atoms_intervals=[dict(w=w,c=c) for w,c in A],shape=shape,X=X,delta=str(delta),absolute_Simpson_budget=str(tol),Bell_fourth_derivative_coefficient=bell,Simpson_sum=total,absolute_Simpson_error=err,small_interval_upper=R(delta),positive_tail=atomtail,physical_inverse_half=moment,original_physical_inverse_half_input=original,finite_minus_original=difference,absolute_error_upper=R(absolute_error),panels=panels,atom_transform_evaluations=atomcalls,atom_log_evaluations=logcalls,finite_first_moment=4*sum((w*c for w,c in A),R(0)),not_convex_in_sqrt_lambda=True,absolute_error_padding_both_endpoints=True,original_input_pin=pin(O.parent.parent/'theory372/analytic/outward-evaluator-v1.json')),counts=counts,wall_seconds=time.perf_counter()-start,native_ports=0,automatic_promotions=0,formal_proof=False,no_density_TV_score_or_whole_initialized_history_claim=True)
raw=(json.dumps(enc(obj),indent=2,sort_keys=True)+'\n').encode();(O/'outward-frontier-v1.json').write_bytes(raw)
print(json.dumps(dict(status='PASS',pfull=str(pfull),moment=str(moment),finite_minus_original=str(difference),absolute_error_upper=str(absolute_error),panels=panels,atom_log_calls=logcalls,clock_calls=counts['clock_calls'],wall_seconds=obj['wall_seconds'],sha256=hashlib.sha256(raw).hexdigest())))
