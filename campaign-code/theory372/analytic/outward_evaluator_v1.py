"""MPFI outward clock, rational Gamma, and physical inverse-Mellin evaluator.

Run with the installed Sage Python through glibc-local-run. No Gamma oracle,
special-function clock oracle, enormous node word, or native atlas port is used.
"""
import hashlib,json,math,time
from fractions import Fraction
from pathlib import Path
from sage.all import RealIntervalField,QQ
O=Path(__file__).resolve().parent;FIELD=RealIntervalField(160)
def R(*values):
 return FIELD(*(QQ(v.numerator)/v.denominator if isinstance(v,Fraction) else v for v in values))
R.pi=FIELD.pi
counts=dict(simpson_panels=0,integrand_values=0,clock_calls=0,clock_cache_hits=0,atom_log_values=0,gamma_calls=0)
def enc(x):
 if not isinstance(x,str) and hasattr(x,'lower') and hasattr(x,'upper'):
  lo=x.lower().exact_rational();hi=x.upper().exact_rational()
  return dict(lower=str(lo),upper=str(hi),decimal_display=str(x),rigorous_endpoints='exact binary rational MPFI bounds')
 if isinstance(x,dict):return {k:enc(v) for k,v in x.items()}
 if isinstance(x,(list,tuple)):return [enc(v) for v in x]
 if isinstance(x,Fraction):return str(x)
 return x
def widen(v,e):return v+R(-e.upper(),e.upper())
def integrate(f,deriv4,T,tol):
 total=R(0);error=R(0);stack=[(Fraction(0),Fraction(T))];panels=0
 while stack:
  a,b=stack.pop();h=R(b-a);m=(a+b)/2;M=deriv4(R(a),R(b));err=h**5*M/2880
  # Proportional local budgets sum to at most the declared tolerance.
  if err.upper()> (R(tol)*h/R(T)).lower():
   stack.append((m,b));stack.append((a,m));continue
  val=h*(f(R(a))+4*f(R(m))+f(R(b)))/6
  counts['integrand_values']+=3;counts['simpson_panels']+=1;panels+=1;total+=val;error+=err
 assert error.upper()<=R(tol).upper()
 return widen(total,error),dict(panels=panels,certified_total_Simpson_error=error)
def gamma_rational(r,tol=Fraction(1,10**8)):
 r=Fraction(r);assert r>0;counts['gamma_calls']+=1;p,q=r.numerator,r.denominator
 # t=y^q removes the rational-power endpoint singularity.
 P={p-1:1}
 for _ in range(4):
  Q={}
  for d,c in P.items():
   if d:Q[d-1]=Q.get(d-1,0)+d*c
   Q[d+q-1]=Q.get(d+q-1,0)-q*c
  P={d:c for d,c in Q.items() if c}
 T=1
 while True:
  beta=R(q)*R(T)**(q-1)-R(p-1)/T
  if beta.lower()>0:
   tail=R(q)*R(T)**(p-1)*(-R(T)**q).exp()/beta
   if tail.upper()<=R(tol/2).lower():break
  T+=1
 f=lambda y:R(q)*y**(p-1)*(-y**q).exp()
 bound=lambda a,b:R(q)*(-a**q).exp()*sum(R(abs(c))*b**d for d,c in P.items())
 value,receipt=integrate(f,bound,T,tol/2);value+=R(0,tail.upper())
 assert value.lower()>0
 return value,dict(input_r=str(r),substitution='t=y^q',T=T,tail_bound=tail,receipt=receipt,Gamma_oracle_calls=0)
N=2048;H=sum((R(1)/k for k in range(1,N+1)),R(0))
euler=H-R(N).log()-R(1)/(2*N)+R(0,R(1)/(8*N*N))
clock_cache={};clock_receipts=[]
def clock(lam,tol=Fraction(1,10**6)):
 lam=R(lam);key=(lam.lower().exact_rational(),lam.upper().exact_rational())
 if key in clock_cache:counts['clock_cache_hits']+=1;return clock_cache[key]
 counts['clock_calls']+=1
 if lam.upper()==0:clock_cache[key]=R(0);return R(0)
 assert lam.lower()>0;a=3*lam/4;T=16
 while ((-R(T)).exp()/T).upper()>R(tol/4).lower():T+=1
 tail=(-R(T)).exp()/T
 f=lambda t:(-t).exp()*t/(t*t+a)
 def bound(l,h):
  k=(a+l*l).sqrt()
  return (-l).exp()*sum(R(math.comb(4,j)*math.factorial(j))/k**(j+1) for j in range(5))
 J,receipt=integrate(f,bound,T,tol/2)
 value=euler+a.log()/2+J+R(0,tail.upper());assert value.lower()>0
 clock_cache[key]=value
 clock_receipts.append(dict(lambda_input=lam,clock_interval=value,T=T,tail_bound=tail,receipt=receipt))
 return value
def psi_derivative(lam,k,tol=Fraction(1,10**7)):
 assert k in (1,2);lam=R(lam);assert lam.lower()>0;a=3*lam/4;T=16
 coeff=R(3)/8 if k==1 else R(9)/32
 tail=coeff*(-R(T)).exp()/(a+T*T)**k
 while tail.upper()>R(tol/4).lower():
  T+=1;tail=coeff*(-R(T)).exp()/(a+T*T)**k
 f=lambda t:coeff*(-t).exp()/(t*t+a)**k
 def bound(l,h):
  root=(a+l*l).sqrt();num=R(0)
  for j in range(5):
   mult=(j+1) if k==1 else math.comb(j+3,3)
   num+=R(math.comb(4,j)*math.factorial(j)*mult)/root**(j+2*k)
  return coeff*(-l).exp()*num
 val,receipt=integrate(f,bound,T,tol/2);val+=R(0,tail.upper())
 return (val if k==1 else -val),dict(lambda_input=lam,k=k,T=T,tail_bound=tail,receipt=receipt)
def physical_half_original(u,X=8,h=Fraction(1,64)):
 assert u>1;start=time.perf_counter();n=int(Fraction(X)/h);assert n*h==X
 values=[(-R(u)*clock(R(j*h)**2)).exp() for j in range(n+1)]
 trapezoid=R(h)*(values[0]/2+sum(values[1:-1],R(0))+values[-1]/2)
 derivative_ceiling=R(u)*R(3).sqrt()*R.pi()/4
 quadrature_error=R(h)**2*derivative_ceiling/8
 # Actual independent tail, using Psi(x^2)>=gamma+log(sqrt3*x/2).
 C=(-R(u)*euler).exp()*(2/R(3).sqrt())**u
 tail=C*R(X)**(1-u)/(u-1)
 integral=R(trapezoid.lower()-quadrature_error.upper(),trapezoid.upper()+tail.upper())
 gamma_half=R.pi().sqrt();moment=2*integral/gamma_half
 return moment,dict(u=u,r='1/2',X=X,h=str(h),actual_outer_nodes=n+1,trapezoid=trapezoid,convex_complete_monotone_in_sqrt_lambda=True,trapezoid_error=quadrature_error,actual_tail=tail,Gamma_half=gamma_half,physical_moment=moment,wall_seconds=time.perf_counter()-start,original_clock=True)
eps=R(1)/16;Tatom=R(4);natom=64;hatom=(Tatom-eps)/natom
atoms=[]
for j in range(natom):
 t=eps+j*hatom;atoms.append((hatom*(-t).exp()/2,3/(4*t*t)))
W=sum((w for w,c in atoms),R(0));mu4=4*sum((w*c for w,c in atoms),R(0))
assert (4*W).lower()>(R(7)/4).upper()
def atom_clock(lam):
 counts['atom_log_values']+=natom
 return sum((w*(1+c*lam).log() for w,c in atoms),R(0))
def physical_half_atoms(u=4,X=16,h=Fraction(1,128)):
 start=time.perf_counter();shape=R(u)*W;assert shape.lower()>(R(1)/2).upper()
 n=int(Fraction(X)/h);values=[(-R(u)*atom_clock(R(j*h)**2)).exp() for j in range(n+1)]
 trapezoid=R(h)*(values[0]/2+sum(values[1:-1],R(0))+values[-1]/2)
 # The finite sum law has finite first moment. Gaussian Tonelli bounds
 # integral |f''| by 2*sqrt(pi)*sqrt(E X), without false sqrt-convexity.
 first=R(u)*sum((w*c for w,c in atoms),R(0))
 error=R(h)**2*2*R.pi().sqrt()*first.sqrt()/8
 C=(-R(u)*sum((w*c.log() for w,c in atoms),R(0))).exp()
 tail=C*R(X)**(1-2*shape)/(2*shape-1)
 integral=R(trapezoid.lower()-error.upper(),trapezoid.upper()+tail.upper())
 moment=2*integral/R.pi().sqrt()
 return moment,dict(u=u,r='1/2',atoms=natom,X=X,h=str(h),outer_nodes=n+1,shape=shape,first_moment=first,atomic_tail_constant=C,atomic_tail=tail,trapezoid_error=error,physical_moment=moment,wall_seconds=time.perf_counter()-start,whole_observer_not_just_compact_transform=True)
start=time.perf_counter();normalizers=[]
for r in (Fraction(1,2),Fraction(1,4),Fraction(3,2)):
 v,receipt=gamma_rational(r);normalizers.append(dict(value=v,**receipt))
 if r==Fraction(1,2):assert v.overlaps(R.pi().sqrt())
 if r==Fraction(3,2):assert v.overlaps(R.pi().sqrt()/2)
original,orec=physical_half_original(4);atomic,arec=physical_half_atoms()
actual_q=[R(1)]+[(-4*clock(4*R.pi()**2*d*d)).exp() for d in range(1,7)]
p4=2*sum(actual_q[1:4],R(0));assert p4.upper()<1
actual_c=[R(1)]+[v/p4 for v in actual_q[1:]]
M=[[actual_c[abs(i-j)] for j in range(6)]+[actual_c[6-i]] for i in range(6)]
for i in range(6):
 pivot=M[i][i];assert pivot.lower()>0
 M[i]=[z/pivot for z in M[i]]
 for j in range(6):
  if j!=i:
   factor=M[j][i];M[j]=[z-factor*w for z,w in zip(M[j],M[i])]
actual_a=[row[-1] for row in M]
actual_h=R(1)-sum((actual_a[i]*actual_c[6-i] for i in range(6)),R(0));assert actual_h.lower()>0
actual_kappa=sum((actual_a[i]*actual_c[i+1] for i in range(6)),R(0))
stein_nodes=[R(1),R(2),R(4)];derivatives={};derivative_receipts=[]
for s in sorted({str(x) for x in stein_nodes}|{str(x+y) for x in stein_nodes for y in stein_nodes}):
 x=R(s);v,a=psi_derivative(x,1);w,b=psi_derivative(x,2);derivatives[s]=(v,w);derivative_receipts.extend([a,b])
gram=[]
for b in stein_nodes:
 row=[]
 for c in stein_nodes:
  s=b+c;z=derivatives[str(s)];L=(-4*clock(s)).exp()
  row.append(L*(16*(z[0]-derivatives[str(b)][0])*(z[0]-derivatives[str(c)][0])-4*z[1]))
 gram.append(row)
det3=gram[0][0]*(gram[1][1]*gram[2][2]-gram[1][2]*gram[2][1])-gram[0][1]*(gram[1][0]*gram[2][2]-gram[1][2]*gram[2][0])+gram[0][2]*(gram[1][0]*gram[2][1]-gram[1][1]*gram[2][0])
assert all(gram[i][i].lower()>0 for i in range(3));assert det3.lower()>0
obj=dict(schema='Theory372AnalyticOutwardEvaluator-v1',status='PASS',precision_bits=160,backend='Sage10.9 RealIntervalField / MPFI; local installed environment',normalizers=normalizers,euler_constant=dict(N=N,interval=euler,proof='composite trapezoid positive error sum bounded by 1/(8N^2)'),actual_original_inverse_moment=orec,actual64atom_inverse_moment=arec,actual64atom_minus_original=atomic-original,actual_clock_p4=p4,actual_q1_through_q6=actual_q[1:],actual_strict_reset_choices=dict(u=4,p=p4,c_moments_0_through_6=actual_c,projection_coefficients=actual_a,residual_norm_squared=actual_h,seventh_moment_plus=actual_kappa+actual_h,seventh_moment_minus=actual_kappa-actual_h,seventh_moment_difference=2*actual_h,exact_constructor='Uplus/minus vi=vi+1 (i<6), Uplus/minus rminus=plus/minus rplus; literal actual integral-clock moments',rational_control_substitution=False),ordinary_Stein_Gram=dict(u=4,b_nodes=stein_nodes,matrix=gram,determinant=det3,analytic_PSD_proof='actual bounded feature Gram; interval determinant strict at these 3 nodes',finite_nodes_not_characteristic=True),derivative_receipts=derivative_receipts,clock_receipts=clock_receipts,counts=counts,wall_seconds=time.perf_counter()-start,Gamma_oracle_calls=0,automatic_promotions=0,native_ports=0,formal_proof=False,positive_atom_sum_not_product=True,limits='Practical measured whole physical r=1/2 u=4 computation; rational Gamma routine generic but runtime only measured on 3 stated inputs. No arbitrary-budget complexity, original density/TV, native state/interface or exact finite Gamma generation claim.')
raw=(json.dumps(enc(obj),indent=2,sort_keys=True)+'\n').encode();(O/'outward-evaluator-v1.json').write_bytes(raw)
print(json.dumps(dict(status='PASS',moment=str(original),atomic_moment=str(atomic),actual_p4=str(p4),counts=counts,wall_seconds=obj['wall_seconds'],sha256=hashlib.sha256(raw).hexdigest())))
