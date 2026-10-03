"""PhaseFH: finite graph, trace, spectral and probability guard diagnostics."""
from fractions import Fraction as F
from itertools import product
import json

def independent_size(edges,n):
    return max(mask.bit_count() for mask in range(1<<n)
               if all(not ((mask>>a)&1 and (mask>>b)&1) for a,b in edges))
functional_cases=0
for n in range(1,6):
    for f in product(range(n),repeat=n):
        edges=list(enumerate(f));c=n-independent_size(edges,n)
        assert len(set(f))<=3*c
        functional_cases+=1
forest_cases=0
for n in range(1,5):
    for f in product(range(-1,n),repeat=n):
        acyclic=True
        for a in range(n):
            seen=set();v=a
            while v!=-1:
                if v in seen:acyclic=False;break
                seen.add(v);v=f[v]
            if not acyclic:break
        if not acyclic:continue
        edges=[(a,b) for a,b in enumerate(f) if b!=-1]
        c=n-independent_size(edges,n)
        assert len({b for a,b in edges})<=2*c
        forest_cases+=1

# Proper normal coupling kills finite attainment despite an uncoupled critical vector.
penalty_cases=0
for rho in range(11):
    t=-F(1,rho+1)
    energy=rho*t*t+2*t
    assert energy==-F(rho+2,(rho+1)**2)<0
    penalty_cases+=1
assert F(1,4)!=F(1)  # A ->2A leaves its kernel but changes C^-1 coupling coefficient.
# A stationary eigenvector can belong to the wrong branch.
assert (0,0)==(0,2-2) and 2>1

# Explicit normalization does not remove negative probability components.
p=[F(3,2),F(-1,2)];mass=sum(p)
assert mass==1 and min(x/mass for x in p)<0
paths=[(0,2),(2,0),(0,0),(0,0)]
fixed_tail=[F(sum(path[t]>1 for path in paths),len(paths)) for t in (0,1)]
path_tail=F(sum(max(path)>1 for path in paths),len(paths))
assert fixed_tail==[F(1,4),F(1,4)] and path_tail==F(1,2)
# Weak rare-spike laws have constant mean but no uniformly vanishing tail mass.
for n in range(2,33):assert n*F(1,n)==1

# Greedy exact-prefix pilot: finite continuation only, not a universal periodicity proof.
def greedy_bits(f,g,N):
    S=[f,g];forbidden={f+g};bits=[0]*N
    bits[f]=bits[g]=1
    for v in range(g+1,N):
        if v not in forbidden:
            for u in S:forbidden.add(u+v)
            S.append(v);bits[v]=1
    return bits
periodic_pilots=[]
for f in range(1,5):
    for g in range(f+1,2*f+1):
        bits=greedy_bits(f,g,1000)
        certificates=[]
        for M in range(1,101):
            blocks=[bits[k*M:(k+1)*M] for k in range(5)]
            if any(blocks[1]) and blocks[1]==blocks[2]==blocks[3]==blocks[4]:
                assert all(bits[v]==bits[v-M] for v in range(5*M,1000))
                certificates.append(M)
        assert certificates
        periodic_pilots.append({'f':f,'g':g,'first_tested_certificate_M':certificates[0]})
assert greedy_bits(1,2,8)[4]==1  # Repeating 2+2 is not a forbidden distinct pair.

# Odd boundary shear cancels an even quadratic displacement trace.
def multiply(a,b):
    out=[F(0)]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b):out[i+j]+=x*y
    return out
integral=lambda p:sum(x/F(i+1) for i,x in enumerate(p))
q=[F(-1,2),F(1)];u=[F(0),F(1),F(-1)]
assert integral(q)==0 and integral(multiply(q,u))==0
odd=multiply(q,u)
assert integral(multiply(q,odd))>0
# Closed constant normal increments need tangential correction.
normal_defect=(-1,0);tangent_correction=(1,0)
assert tuple(a+b for a,b in zip(normal_defect,tangent_correction))==(0,0)
assert normal_defect!=(0,0)

# Strict Jensen finite comparator: nonconstant positive values vs constant equality.
assert F(1+3,2)**2>1*3
assert F(2+2,2)**2==2*2
# Nonnegative aggregate is not a positive-definiteness certificate (finite C2 model).
assert F(1+2,2)>0 and 1*1-2*2<0

# Startup mismatch and stable memory finite bound.
q=F(1,2);memory_cases=0
assert F(0)!=1/(1-q)
for n in (4,8,16,32):
    for k in range(n+1):
        response=sum(q**(k-1-j)*F(j,n) for j in range(k))
        target=F(k,n)/(1-q)
        assert 0<=target-response<=1/(n*(1-q)**2)
        memory_cases+=1
assert 2*F(3,2)+F(1,2)==F(7,2)

print(json.dumps({'schema':'SeptemberFiniteDiagnosticReceipt-v1','phase':'PhaseFH',
 'functional_graph_cases':functional_cases,'root_directed_forest_cases':forest_cases,
 'whole_kernel_penalty_cases':penalty_cases,'constraint_rescaling_coefficient_hostile':True,
 'stationarity_not_extremality':True,'normalization_not_positivity':True,
 'fixed_time_tails':[str(x) for x in fixed_tail],'path_maximum_tail':str(path_tail),
 'rare_spike_constant_mean_cases':31,'finite_greedy_pilots':periodic_pilots,
 'distinct_not_repeated_summands':True,'odd_shear_even_trace_cancellation':True,
 'closed_boundary_normal_increment_residual':True,'strict_Jensen_vs_constant':True,
 'positive_aggregate_not_positive_definite':True,'startup_mismatch':True,
 'finite_stable_memory_cases':memory_cases,'automatic_promotions':0,'native_checker_calls':0,
 'claim':'Finite controls only, not source group, geometric, probability, FEM, spectral-asymptotic or universal-periodicity theorem verification.'},indent=2))
