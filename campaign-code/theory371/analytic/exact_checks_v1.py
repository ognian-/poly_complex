"""Small exact new controls; rational schedules are certified, not materialized."""
from fractions import Fraction as F
from math import ceil, lcm
from pathlib import Path
import hashlib,json

O=Path('campaign-code/theory371/analytic')
def enc(x):
    if isinstance(x,F): return {'numerator':x.numerator,'denominator':x.denominator}
    if isinstance(x,dict):return {k:enc(v) for k,v in x.items()}
    if isinstance(x,list):return [enc(v) for v in x]
    return x
def rational_power_of_two(exponent):
    assert exponent.denominator==1
    n=exponent.numerator
    return F(2**n) if n>=0 else F(1,2**(-n))
def det(a):
    a=[list(row) for row in a];n=len(a);out=F(1)
    for i in range(n):
        k=next((k for k in range(i,n) if a[k][i]),None)
        if k is None:return F(0)
        if k!=i:a[i],a[k]=a[k],a[i];out=-out
        d=a[i][i];out*=d
        for k in range(i+1,n):
            v=a[k][i]/d
            for j in range(i+1,n):a[k][j]-=v*a[i][j]
    return out

# A changed rational monotone correlation family, not a substitute for Ψ.
qs=[F(1)]+[F(1,8*d*d) for d in range(1,7)]
rows=[sum(qs[abs(i-j)] for j in range(7) if j!=i) for i in range(7)]
p=max(rows);assert p==2*sum(qs[1:4])==F(49,144)<1
C=[[F(1) if i==j else qs[abs(i-j)]/p for j in range(7)] for i in range(7)]
principal=[]
for mask in range(1,128):
    ids=[i for i in range(7) if mask>>i&1]
    value=det([[C[i][j] for j in ids] for i in ids]);assert value>=0
    principal.append({'mask':mask,'determinant':value})
assert all(sum(abs(C[i][j]) for j in range(7) if j!=i)<=1 for i in range(7))
assert all(C[i][j]==C[i+1][j+1] for i in range(6) for j in range(6))
assert all((1-p)*(i==j)+p*C[i][j]==qs[abs(i-j)] for i in range(7) for j in range(7))

# Positive entries do not suffice. The early-time residual obtained by an
# arbitrarily smaller p has a negative two-by-two principal minor.
badp=qs[1]/2;bad_minor=F(1)-(qs[1]/badp)**2;assert bad_minor==-3

def schedule(u0,U,r,delta):
    assert 0<r<u0/2 and 0<u0<=U and delta>0
    p0=(r+u0/2)/2;D=lcm(r.denominator,(u0/2).denominator,p0.denominator)
    Ca=6**ceil(U);Cs=3**ceil(7*U)
    k=0
    while True:
        L=2**(D*k)
        ar=F(Ca)*rational_power_of_two(F(D*k)*(r-u0/2))/(u0/2-r)
        sr=F(Cs)*rational_power_of_two(F(D*k)*(r-p0))/(p0-r)
        if ar<=delta/54 and sr<=delta/54:break
        k+=1
    Lr=rational_power_of_two(F(D*k)*r)
    eta=delta*r/(54*U*Lr)
    m=1
    while True:
        eps=F(1,2**m);low=eps/2*(1+F(3*L,4)+2*m+2)
        if low<=eta/3 and u0/2*(1-eps)>p0:break
        m+=1
    T=1
    while True:
        up=F(3*L,8*T*T*2**T);floor=u0/2*(1-eps-F(1,2**T))
        if up<=eta/3 and floor>=p0:break
        T+=1
    B=F(3*L,8)/eps**2+1/eps
    n=max(1,ceil(T-eps),ceil(3*B*(T-eps)**2/(2*eta)))
    h=(T-eps)/n;rectangle=B*(T-eps)**2/(2*n)
    exponent_bound=low+up+rectangle
    compact=U*eta*Lr/r
    whole=18*(compact+ar+sr)
    assert h<=1 and floor>=p0>r
    assert low<=eta/3 and up<=eta/3 and rectangle<=eta/3
    assert exponent_bound<=eta and whole<=delta
    return dict(input=dict(u0=u0,U=U,r=r,error=delta),p0=p0,spectral_cutoff=L,
                eps=eps,T=T,n=n,h=h,exponent_tolerance=eta,
                certified_exponent_bound=exponent_bound,atomic_shape_floor=floor,
                actual_tail_bound=ar,atomic_tail_bound=sr,compact_Mellin_bound=compact,
                whole_inverse_moment_error_bound=whole,
                actual_tail_constant_upper=Ca,atomic_tail_constant_upper=Cs,
                materialized_atoms=0,word_size_lower_bound=n,
                efficient_implementation_claim=False)
schedules=[schedule(F(2),F(3),F(1,4),F(1,10)),
           schedule(F(4),F(8),F(1,2),F(1,100)),
           schedule(F(3),F(5),F(1),F(1,5))]

# The 64 actual atom parameters are finite rational time/scale nodes. Weights
# are exact positive exp expressions, not rounded floating masses.
eps=F(1,16);T=F(4);n=64;h=(T-eps)/n
atoms=[dict(t=eps+j*h,weight_expression=f'({h.numerator}/{h.denominator})*exp(-({(eps+j*h).numerator}/{(eps+j*h).denominator}))/2',
            c=F(3,4)/(eps+j*h)**2) for j in range(n)]
assert all(a['t']>0 and a['c']>0 for a in atoms)
shape_floor=F(4,2)*(1-eps-F(1,2**4));assert shape_floor==F(7,4)>1>F(1,2)

# Exact finite-band extension hostile, via the cyclotomic relation
# 1+ζ7+…+ζ7^6=0. Values below are proven moment statements, not a Γ law.
actual_clock_p4=F(2,9)*(1+F(1,16)+F(1,81));assert actual_clock_p4==F(1393,5832)<1
moment_hostile=dict(Haar_moments_1_through_6=[0]*6,
                    uniform_seventh_roots_moments_1_through_6=[0]*6,
                    Haar_moment_7=0,uniform_seventh_roots_moment_7=1,
                    consequence='same Ediag on signedM7 S-range, different degree7 actual central action')
def reduce_word(word):
    out=[]
    for c in word:
        if out and out[-1]==-c:out.pop()
        else:out.append(c)
    return tuple(out)
def step_vector(v,N=None):
    out={}
    for w,mass in v.items():
        for c in (1,-1,2,-2):
            z=reduce_word((c,)+w)
            if N is not None and len(z)>N:continue
            out[z]=out.get(z,F(0))+mass/4
    return out
path_checks=[];return_checks=[];trace_controls=[]
for N,expected_size in [(1,5),(2,17),(3,53)]:
    ball={()};front={()}
    for j in range(N):
        front={reduce_word((c,)+w) for w in front for c in (1,-1,2,-2)};ball|=front
    assert len(ball)==expected_size
    intersection=sum(reduce_word((1,)+w) in ball for w in ball);assert intersection==3**N-1
    roundtrip=F(intersection,len(ball));assert roundtrip< F(1,2) and 1-roundtrip>F(1,2)
    d=len(ball);uniform=F(d-1,8*d);defect=F(1,4)-uniform;assert defect==F(d+1,8*d)>F(1,8)
    trace_controls.append(dict(N=N,dimension=d,first_generator_intersection=intersection,normal_CP_roundtrip_first_generator_factor=roundtrip,operator_norm_recovery_error=1-roundtrip,normalized_uniform_matrix_second_moment=uniform,full_trace_second_moment=F(1,4),trace_multiplicativity_defect=defect,cyclic_vector_state_equals_uniform_trace_on_all_matrices=False))
    full={():F(1)};compressed={():F(1)}
    for k in range(1,N+1):
        full=step_vector(full);compressed=step_vector(compressed,N);assert full==compressed
        path_checks.append(dict(N=N,k=k,ball_size=expected_size,vector_terms=len(full),return_mass=full.get((),F(0)),exact_equal=True))
    full=step_vector(full);compressed=step_vector(compressed,N);lost=(1,)*(N+1)
    assert full[lost]==F(1,4**(N+1)) and lost not in compressed
    path_checks.append(dict(N=N,k=N+1,exact_equal=False,lost_word=list(lost),lost_mass=full[lost],bound_exceeded=True))
    full={():F(1)};compressed={():F(1)}
    for k in range(1,2*N+3):
        full=step_vector(full);compressed=step_vector(compressed,N)
        a=full.get((),F(0));b=compressed.get((),F(0))
        if k<=2*N+1:assert a==b
        else:assert a-b>=F(1,4**(2*N+2))>0
        return_checks.append(dict(N=N,k=k,full_return=a,compressed_return=b,equal=(a==b),loss=a-b))
obj=dict(schema='Theory371AnalyticExactNewControls-v1',status='PASS',
         free_fibre_polynomial_path_controls=path_checks,free_fibre_return_moment_controls=return_checks,free_fibre_uniform_trace_controls=trace_controls,
         actual_clock_checkpoint=dict(u=4,p_upper=actual_clock_p4,derivation='Psi(4*pi^2*d^2)>=log(sqrt(3)*pi*d)-1; e<3, pi>3',Gamma_oracle=False),
         rational_schur=dict(qs=qs,row_sums=rows,p=p,all127_principal_minors=principal,
             shifted_Gram_identity_checks=36,reset_entry_checks=49,
             arbitrary_underreset_negative_minor=bad_minor,
             original_clock_substitution=False),
         rational_inverse_Mellin_schedules=schedules,
         instantiated64atom_parameters=dict(atoms=atoms,eps=eps,T=T,n=n,h=h,
             u0=4,r=F(1,2),p0=1,shape_floor=shape_floor,
             positive_weights='exact exp expressions; no rounded probabilities',
             whole_small_error_claim=False),
         retained_moment_extension_hostile=moment_hostile,
         Gamma_oracle_calls=0,native_ports=0,automatic_promotions=0,
         authority='exact rational control and written proof; not a formal analytic proof')
b=(json.dumps(enc(obj),indent=2,sort_keys=True)+'\n').encode();(O/'exact-checks-v1.json').write_bytes(b)
print(json.dumps({'status':'PASS','p':str(p),'schedules':len(schedules),
                  'schedule_n_decimal_digits':[len(str(s['n'])) for s in schedules],
                  'actual_atoms':64,'sha256':hashlib.sha256(b).hexdigest()}))
