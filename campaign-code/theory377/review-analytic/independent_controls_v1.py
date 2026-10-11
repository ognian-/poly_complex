"""Targeted controls for new Theory377 derivations; no replay of author checks."""
from pathlib import Path
from fractions import Fraction as F
import hashlib, json, math

def zero(n,m): return [[0 for _ in range(m)] for _ in range(n)]
def transpose(A): return list(map(list,zip(*A)))
def mul(A,B): return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def graph_metric(n): return [[1+int(i==j) for j in range(n)] for i in range(n)]

P = Path(__file__).resolve().parent
out = []

# Full-coordinate reference coarsening, not only a Jacobian determinant.
for n, k in [(0, 1), (2, 2), (3, 4)]:
    C = zero(n + 1, n + k + 1)
    C[0][0] = 1
    for j in range(k): C[0][n + 1 + j] = 1
    for j in range(n): C[1+j][1+j] = 1
    Gold = graph_metric(n+1)
    Gnew = graph_metric(n+k+1)
    for j in range(k):
        v = zero(n+k+1, 1); v[0][0] = -1; v[n+1+j][0] = 1
        Cv=mul(C,v)
        assert Cv == zero(n+1, 1)
        assert mul(mul(transpose(Cv),Gold),Cv)[0][0] == 0
        assert mul(mul(transpose(v),Gnew),v)[0][0] == 2
    out.append(dict(name="reference-coarsening-full-metric-kernel", n=n,
                    extra_count=k, derivative_rank=n+1,
                    kernel_dimension=k,
                    refined_kernel_vector_energy=2,
                    pulled_old_kernel_vector_energy=0, authority="exact-rational"))

# Countable-output obstruction is a proof, not a statistical check. Check its
# honest rounded categorical replacement on perturbed exact CDF boundaries.
cases = 0
for m in [1, 2, 3, 7]:
    truth = [F(j, m+1) for j in range(1,m+1)]
    for bits in [1, 2, 5]:
        eta = F(1, 17)
        for phase in range(7):
            noisy = [max(F(0),min(F(1),x+eta*F(((j+phase)%3)-1)))
                     for j,x in enumerate(truth)]
            mono = []; current = F(0)
            for x in noisy:
                current=max(current,x); mono.append(current)
            assert all(abs(x-y)<=eta for x,y in zip(truth,mono))
            dyadic = [F((x*(2**bits)).numerator//(x*(2**bits)).denominator, 2**bits)
                      for x in mono]
            a=[F(0)]+truth+[F(1)]; b=[F(0)]+dyadic+[F(1)]
            tv=sum(abs((a[i+1]-a[i])-(b[i+1]-b[i])) for i in range(m+1))/2
            assert tv<=m*(eta+F(1,2**bits))
            cases+=1
out.append(dict(name="rounded-cdf-monotonization-and-dyadic-mass", cases=cases,
                result="all exact TV bounds hold", authority="exact-rational-control"))

# The scalar rank1 reference map is not an operator product map.
A=[[0,1],[0,0]]; B=transpose(A)
D=lambda X:[[X[i][j] if i==j else 0 for j in range(len(X))] for i in range(len(X))]
assert D(mul(A,B))!=mul(D(A),D(B))
out.append(dict(name="diagonal-state-comparison-does-not-preserve-products",
                D_AB=D(mul(A,B)), D_A_D_B=mul(D(A),D(B)), authority="exact-matrix"))

# Relative entropy to the wrong fixed reference gives a concrete hostile:
# reset sends rho to E rho, while fixing all ancillary labels.
out.append(dict(name="same-ancillary-reference", proof="Id_N tensor E fixes every a tensor 1; a fixed ancillary state different from rho_N is not the reset image", authority="written-algebraic"))

# The selected generator is a genuinely different spectral multiplier.
for lam in [F(1,3),F(2),F(7,5)]:
    for c in [F(1,7),F(3)]:
        t=F(2,5)
        assert 1/(t+lam)-1/(t+c+lam)==c/((t+lam)*(t+c+lam))>0
out.append(dict(name="selected-generator-strict-difference",
                derivative="c/((t+lambda)*(t+c+lambda))>0",
                value_at_lambda_zero=0, authority="exact-rational-control-of-written-identity"))

# Actual ordering hostile for the Heisenberg recorder.
H=lambda a,b,d:[[1,a,d],[0,1,b],[0,0,1]]
v=H(1,0,0); w=H(0,1,0)
assert mul(v,w) != mul(w,v)
out.append(dict(name="ordered-positive-marks-retain-recorder-history",
                forward=mul(v,w),reverse=mul(w,v),
                common_scalar_sum=2,authority="exact-integer"))

(P/'independent-controls-v1.json').write_text(json.dumps(out,indent=2))
print(json.dumps(dict(controls=len(out),all_passed=True)))
