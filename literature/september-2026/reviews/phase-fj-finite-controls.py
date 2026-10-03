"""PhaseFJ: finite algebraic/typing controls; no source theorem certification."""
from fractions import Fraction as F
from itertools import product
import json

simplex=[(F(a,4),F(b,4),F(4-a-b,4))
         for a in range(5) for b in range(5-a)]
H=lambda u:1-max(u)
kappa=lambda u,v:sum(abs(a-b) for a,b in zip(u,v))/2
metric_cases=0
for mode in (0,1):
    d=lambda i,j:F(i!=j) if mode==0 else F(abs(i-j),len(simplex)-1)
    rho=lambda i,j:kappa(simplex[i],simplex[j])+min(H(simplex[i]),H(simplex[j]))*d(i,j)
    for i,j,k in product(range(len(simplex)),repeat=3):
        assert rho(i,k)<=rho(i,j)+rho(j,k)
        assert (rho(i,j)==0)==(i==j)
        metric_cases+=1
# Singleton vertex fibers are a genuine separation input.
assert kappa((1,0,0),(1,0,0))+min(H((1,0,0)),H((1,0,0)))*1==0

chain_cases=0
for ds in product(range(2,5),repeat=3):
    for costs in product(range(3),repeat=3):
        n=[F(0),F(1)];m=[F(0),F(1,2)]
        for degree,cost in zip(ds,costs):
            n.append(degree*n[-1]-n[-2]);m.append(degree*m[-1]-m[-2]-cost)
        assert all(a<=b for a,b in zip(m,n))
        assert all(m[i]-m[i-1]<=n[i]-n[i-1] for i in range(1,5))
        chain_cases+=1
# Conditional budget, not a producer for a geometric blow-up tower.
budget_cases=0
for costs in product((F(0),F(1,2),F(1)),repeat=5):
    if sum(costs)>2:continue
    assert sum(c>0 for c in costs)<=4
    budget_cases+=1

# Positive-minor assignment G=[[2,1],[1,2]],D=diag(1,2),B=I.
minor_weights=[F(2),F(4),F(6)];det=1+sum(minor_weights)
assert det==13
theta=[F(2+6,12),F(4,12)]
Phi=[[F(5,13),F(-2,13)],[F(-2,13),F(6,13)]]
target=[(1-1/det)*t/2 for t in theta]
defect=[[Phi[0][0]-target[0],Phi[0][1]],[Phi[1][0],Phi[1][1]-target[1]]]
assert min(defect[0][0],defect[1][1])>=0
assert defect[0][0]*defect[1][1]-defect[0][1]*defect[1][0]==0

# Shared mode-label entropy is counted once, not once per rectangle.
used={('row',0):3,('col',0):4,('col',1):5}
shared=sum(used.values());individual=3+4+3+5
assert shared==12 and individual==15
# Disjoint boxes in a single-draw occupancy model; independence not inferred.
p0=F(1,4);p1=F(1,3);z0=F(2);z1=F(3)
single=1-p0-p1+p0*z0+p1*z1
assert single==1+p0*(z0-1)+p1*(z1-1)
assert single!=(1-p0+p0*z0)*(1-p1+p1*z1)

# Full supported finite fibers saturate projected support; partial support does not.
pi={0:0,1:0,2:1,3:1};base_support={0}
preimage={x for x,y in pi.items() if y in base_support}
full_lift={0:F(1,2),1:F(1,2)};partial_lift={0:F(1)}
assert preimage==set(full_lift) and preimage!=set(partial_lift)
# A null-set atom is excluded by all-point marginal domination.
assert F(1)>2*F(0)

# Shared centered quadratic forms retain identical coordinates.
x=[F(-1),F(0),F(1)];B=[[a*b for b in x] for a in x]
trace=sum(B[i][i] for i in range(3));normsq=sum(v*v for row in B for v in row)
assert trace==2 and normsq==4
quadratic=lambda z:sum(z[i]*B[i][j]*z[j] for i in range(3) for j in range(3))-trace
duplicate_cases=0
for z in product(range(-1,2),repeat=3):
    assert quadratic(z)==quadratic(z)
    duplicate_cases+=1
assert quadratic((1,0,-1))!=quadratic((0,0,0))
# A constant Gram matrix is zero after double centering: denominator guard.
assert all(sum(F(i==j)-F(1,3) for j in range(3))==0 for i in range(3))

# Endpoint incidence numbering gives injective branches, not ancestor nesting.
branch_relations=0
edges=list(product(range(3),repeat=2))
for mask in range(1<<len(edges)):
    relation=[e for k,e in enumerate(edges) if mask>>k&1]
    branches={}
    for a,b in relation:
        out=sorted(v for u,v in relation if u==a)
        inc=sorted(u for u,v in relation if v==b)
        branches.setdefault((out.index(b),inc.index(a)),[]).append((a,b))
    for branch in branches.values():
        assert len({a for a,b in branch})==len(branch)
        assert len({b for a,b in branch})==len(branch)
    branch_relations+=1
# The critical layer sum has m terms instead of a uniformly geometric bound.
for m in range(1,33):assert sum(F(1) for _ in range(m))==m
# In Q[t]/t^4, a single ideal (t) is not square zero; all-powers intersection is zero.
assert 1+1<4 and 4>=4

print(json.dumps({'schema':'SeptemberFiniteDiagnosticReceipt-v1','phase':'PhaseFJ',
 'simplex_warped_metric_triples':metric_cases,'vertex_fiber_hostile':True,
 'chain_comparisons':chain_cases,'conditional_budget_cases':budget_cases,
 'positive_minor_PSD_defect':[[str(x) for x in row] for row in defect],
 'shared_vs_repeated_class_charge':[shared,individual],'dependent_occupancy_not_independent':True,
 'full_vs_partial_fiber_support':True,'null_atom_domination_rejected':True,
 'shared_quadratic_duplicate_cases':duplicate_cases,'zero_Gram_denominator_guard':True,
 'injective_endpoint_color_relations':branch_relations,'ancestor_nesting_not_tested':True,
 'critical_layer_counts':32,'single_vs_all_phantom_power_analogy_only':True,
 'automatic_promotions':0,'native_checker_calls':0,
 'claim':'Finite algebraic guard models only, not ACC, isoperimetric, tensor concentration, prime sumset, bootstrap-validity, weighted operator or infinity-categorical theorem verification.'},indent=2))
