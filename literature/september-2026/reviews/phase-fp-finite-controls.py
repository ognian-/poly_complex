"""Finite algebra/guard diagnostics for two source mechanisms; no theorem proof."""
from fractions import Fraction as Q
from itertools import product
import json

def mm(A,B):return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return [list(col) for col in zip(*A)]
def mv(A,x):return [sum(a*b for a,b in zip(row,x)) for row in A]
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def det(A):return A[0][0]*A[1][1]-A[0][1]*A[1][0]
def T(a):return [[Q(1),Q(a)],[Q(0),Q(1)]]
def L(a):return tr(T(a))
shear_cases=0
for a,b in product(range(-4,5),repeat=2):
    assert mm(T(a),T(b))==T(a+b)
    assert det(T(a))*det(T(b))==det(T(a+b))==1
    shear_cases+=1
swap=mm(mm(mm(T(1),L(-1)),T(1)),[[-1,0],[0,1]])
assert swap==[[0,1],[1,0]] and det(swap)==-1
for t in range(2,8):
    D=[[Q(t),Q(0)],[Q(0),Q(1)]]
    Di=[[Q(1,t),Q(0)],[Q(0),Q(1)]]
    for a in range(-3,4):assert mm(mm(D,T(a)),Di)==T(t*a)
assert det([[2,0],[0,1]])==2
assert det([[2,0],[0,1]])**2!=2  # normalization hostile
# 2 is nonzero but not a unit of Z; singular/noninvertible cannot be merged.
assert 2 not in (-1,1) and 2!=0

# The unnormalized rotation identity equals the normalized identity after
# its two sqrt(2) denominators cancel against the cross-term factor two.
rotation_cases=0
for a in product((-1,0,1),repeat=4):
    A=[list(a[:2]),list(a[2:])];C=mm(A,tr(A))
    for g,h in product(list(product((-1,0,1),repeat=2)),repeat=2):
        difference=dot(g,mv(C,g))-dot(h,mv(C,h))
        u=[g[i]+h[i] for i in range(2)]
        v=[g[i]-h[i] for i in range(2)]
        assert difference==dot(u,mv(C,v))
        rotation_cases+=1
# Common versus independent noise for duplicate points: bounded toy only,
# not a Gaussian integration or concentration theorem.
noise=[Q(-2),Q(-1),Q(1),Q(2)]
common=sum(abs(z) for z in noise)/len(noise)
independent=sum(max(abs(z),abs(w)) for z,w in product(noise,repeat=2))/16
assert common==Q(3,2) and independent==Q(7,4) and common!=independent
# Non-symmetric coefficient rotation cannot be inserted into the Banach proof.
g=[1,0];h=[0,1];anti=[[0,1],[-1,0]]
assert dot(g,mv(anti,g))==dot(h,mv(anti,h))==0
assert dot(g,mv(anti,h))==1
# Off-diagonal-only B0 can vanish while the centered diagonal form does not.
assert 0*0-1==-1

# Nonmonotone raw errors: preserve first-half selection and exact termination.
path_cases=0
for mids in product([Q(0),Q(1,8),Q(1,4),Q(1,2),Q(3,4)],repeat=4):
    errors=[Q(1),*mids,Q(0)];kept=[0]
    while errors[kept[-1]]!=0:
        previous=kept[-1]
        nxt=next(k for k in range(previous+1,len(errors)) if errors[k]<=errors[previous]/2)
        kept.append(nxt)
    lengths=[]
    for j,k in zip(kept,kept[1:]):
        # Points pi_k=1-error_k lie on the one-dimensional t=1 path.
        edge=abs(errors[j]-errors[k]);lengths.append(edge)
        assert edge<=errors[j]+errors[k]
        assert edge<=3*errors[k-1]
    assert sum(lengths)<=3 and errors[kept[-1]]==0
    path_cases+=1
print(json.dumps({'status':'PASS','shear_word_cases':shear_cases,
 'exact_rotation_cases':rotation_cases,'half_error_paths':path_cases,
 'common_noise_toy_mean':str(common),'independent_noise_toy_mean':str(independent),
 'automatic_promotions':0,'native_checker_calls':0,
 'claim':'Finite rational identities/guards only. No Gaussian theorem, determinant characterization or stochastic search guarantee certified.'}))
