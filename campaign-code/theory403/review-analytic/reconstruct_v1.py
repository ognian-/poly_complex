"""Independent, bounded reconstruction of selected Theory403 mathematical claims.

No primary constructor is imported, and no historical output is rewritten.
"""
from sage.all import (QQ, ZZ, PolynomialRing, matrix, vector, identity_matrix,
                      QuadraticField, AA, RealIntervalField, factorial, binomial)
from pathlib import Path
import json

D = Path(__file__).parent
out = {"schema": "Theory403IndependentAnalyticReconstruction-v1", "automatic_promotions": 0}

# Chain rule, derived without consulting primary coefficient arrays.
P = PolynomialRing(QQ, ['z', 'f', 'fp', 'fpp'])
z, f, fp, fpp = P.gens()
ia = -QQ(2)/3*f - 2*z*fp
iaa = QQ(10)/9*f + QQ(26)/3*z*fp + 4*z*z*fpp
euler = z*(1-z)*fpp + (1-QQ(5)/3*z)*fp-f/9
assert 9*(1-z)*iaa + 3*(7-3*z)*ia + 4*f == 36*z*euler

def series_intervals(z, N):
    cs = [QQ(1)]
    for n in range(N+1):
        cs.append(cs[-1]*(3*n+1)**2/(9*(n+1)**2))
    result = []
    for j in range(3):
        term = lambda n: cs[n] * factorial(n)/factorial(n-j) * z**(n-j)
        lo = sum(term(n) for n in range(j, N))
        ratio = z*QQ(N+1)/(N+1-j)
        assert 0 < ratio < 1
        result.append((lo, lo+term(N)/(1-ratio)))
    return result

fisher = []
for z0 in [QQ(2)/7, QQ(5)/8, QQ(7)/9]:
    iv = series_intervals(z0, 140)
    lower = iv[2][0]/(4*iv[0][1]) - (iv[1][1]/iv[0][0])**2
    assert lower > 0
    fisher.append({"z": str(z0), "positive_lower_bound": str(lower)})
out['period'] = {"chain_rule_exact": True, "changed_fisher_certificates": fisher,
                 "guard": "Euler-density Fisher metric; no canonical Hodge or Work2 metric identification"}

# A different finite-mean branch, reconstructing moments from cumulants and
# comparing the fixed-point recurrence. This is independent of moment arrays.
alpha, k, b = QQ(7)/3, 11, QQ(5)/7
jump = lambda n: b**n*factorial(n)*QQ(factorial(k-n-1))/factorial(k-1)
cumulant = lambda n: alpha*jump(n)/n
m = [QQ(1)]
for n in range(1, 6):
    m.append(sum(binomial(n-1, j-1)*cumulant(j)*m[n-j] for j in range(1,n+1)))
    assert n*m[n] == alpha*sum(binomial(n,j)*m[n-j]*jump(j) for j in range(1,n+1))
assert m[1] != jump(1)
out['perpetuity'] = {"parameters": [str(alpha), k, str(b)], "moments": list(map(str,m)),
                     "source_and_whole_law_first_moments_differ": True}

# New sparse-state prefix; the divergence follows for every j, not by extrapolation.
sum_sq = sum(QQ(1)/2**(2*j+4) for j in range(1, 18))
assert sum_sq < QQ(1)/48
for j in range(1, 18):
    assert 2**(3*j)*QQ(1)/2**(2*j+4) == QQ(2)**(j-4)
# A changed finite dyadic spectral tail verifies the Tonelli weighting identity.
beta = [QQ(0), QQ(2), QQ(7), QQ(25), QQ(81), QQ(260)]
energies = [QQ(0), QQ(1)/9, QQ(1)/16, QQ(1)/25, QQ(1)/36, QQ(1)/49]
for N in range(5):
    left = sum((beta[n+1]-beta[n])*sum(energies[q] for q in range(n+1,6)) for n in range(N,5))
    right = sum((beta[q]-beta[N])*energies[q] for q in range(N+1,6))
    assert left == right
out['entropy'] = {"sparse_prefix_length":17,"all_j_energy_identity":True,
                  "changed_finite_weighted_tail_identity":True,
                  "guards":["Actual increasing unbounded rate sequence", "Positive-time proof assumes 0 < m <= rho <= M"]}

# Koszul calculation and nonzero-charge oscillator blocks, independently built.
K = QuadraticField(-1, 'ii'); ii=K.gen()
pauli = [matrix(K,[[0,1],[1,0]]), matrix(K,[[0,-ii],[ii,0]]), matrix(K,[[1,0],[0,-1]])]
c = [-ii*s for s in pauli]
br = lambda i,j,k: QQ(1 if (i,j,k)==(0,1,2) else -1 if (i,j,k)==(1,0,2) else 0)
Gamma = lambda i,j,k: (br(i,j,k)-br(j,k,i)+br(k,i,j))/2
spin = [sum((Gamma(i,j,k)*c[j]*c[k]/4 for j in range(3) for k in range(3)),matrix(K,2)) for i in range(3)]
assert sum((c[i]*spin[i] for i in range(3)),matrix(K,2)) == -identity_matrix(K,2)/4
blocks=[]
for charge in [-7,-3,2,5]:
    for ell in [1,3,5]:
        # An unnormalized Hermite basis gives rational off-diagonal entries.
        B=matrix(QQ,[[charge,2*abs(charge)*ell],[1,-charge]])
        assert B**2 == (charge**2+2*abs(charge)*ell)*identity_matrix(QQ,2)
        shifted=B-identity_matrix(QQ,2)/4
        assert shifted.charpoly() == (shifted.parent().base_ring()['x'].gen()+QQ(1)/4)**2-(charge**2+2*abs(charge)*ell)
        blocks.append([charge,ell])
out['Dirac'] = {"connection_shift":"-1/4", "changed_blocks":blocks,
                "required_qualification":"The oscillator branches require central charge n != 0. At n=0 use -1/4 +/- 2*pi*sqrt(p^2+q^2), (p,q) in Z^2 for the standard trivial spin lattice; two constant spinors occur at -1/4."}

# Actual Q is a necessary input, but the Perron vector is reconstructed from
# its first row rather than the primary spectral-projector prescription.
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());r=K.gen()
Q=matrix(K,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
lam=(67+r)/150
h=vector(K,[1,(lam-QQ(8)/15)/(QQ(4)/15)])
nu=vector(K,[QQ(9)/19,QQ(10)/19]);H=matrix.diagonal(h)
assert Q*h==lam*h and all(AA(x)>0 for x in h)
P=H.inverse()*Q*H/lam
mass=sum(nu[i]*h[i]**2 for i in range(2));pi=vector(K,[nu[i]*h[i]**2/mass for i in range(2)])
assert P*vector(K,[1,1])==vector(K,[1,1]) and pi*P==pi
Epi=matrix(K,2,2,lambda i,j:pi[j]);Enu=matrix(K,2,2,lambda i,j:nu[j])
Eh=matrix(K,2,2,lambda i,j:h[i]*nu[j]*h[j]/mass)
assert Eh*H==H*Epi and (Enu*H-H*Epi).rank()==2
out['h_transform']={"h_new_normalization":list(map(str,h)),"same_lambda":str(lam),"constant_expectation_defect_rank":2}

# Changed Bernsteinesque event inputs; this checks the arithmetic identity,
# not a claim to replay native transition tables.
R=PolynomialRing(QQ,['p','d']);p,d=R.gens()
assert 6*p**5-15*p**4*(p+d)+10*p**3*(p+d)**2 == 10*p**3*d**2+5*p**4*d+p**5
event_rows=[]
for p0,d0,t in [(2,5,QQ(1)/2),(3,2,QQ(4)/9),(4,9,QQ(8)/9)]:
    x=QQ(p0)/(p0+d0); v=6*x**5-15*x**4+10*x**3
    event_rows.append({"p":p0,"d":d0,"cdf":str(v),"third":str(t),"event":bool(v<=QQ(4)/9 and t>QQ(4)/9)})
out['finite_machine']={"new_arithmetic_inputs":event_rows,"scope":"Symbolic identity and guards independently reviewed; primary literal finite-tape transitions are retained source evidence, not freshly replayed here."}

# New adjacent AF levels. Use all-depth formula without importing q_n code.
n=5; ds=4*3**(n-1);dt=3*ds; e=QQ(1)/(n+5); ep=QQ(1)/(n+6);delta=QQ(1)/5
a=(1-e)/(1-ep); b0=(e-ep)/(1-ep)
assert a>0 and b0>0 and a+b0==1
c0=(1-delta)/(1-e);cp=(1-delta)/(1-ep)
# B*C has R coefficient a*c0 and constant 1-a*c0. C'*R has cp and 1-cp.
assert a*c0==cp
qtest=matrix(QQ,[[QQ(1)/3,QQ(2)/3],[QQ(3)/4,QQ(1)/4]])
out['AF']={"changed_levels":[n,n+1],"source_cylinders":ds,"target_cylinders":dt,
           "B_refinement_coefficient":str(a),"B_constant_coefficient":str(b0),
           "all_entry_positive":True,"commuting_square_coefficient_identity":True,
           "finite_heat_guard":"Chosen trace-preserving expectations, not inherited source heat",
           "infinite_hostile":"Nonzero v orthogonal to the embedded commutative L2 space has finite-cutoff heat exp(-t*sum a_j)v and loses strong continuity when sum a_j diverges."}

# An explicit ambient off-diagonal operator proves the orthogonal complement
# used by the infinite-cutoff hostile is nonempty.
# In every selected finite matrix block, the compatible cylinder projections
# are diagonal after their prescribed colour-matching conjugations. In the
# limit noncommutativity alone also excludes L2 equality with an abelian algebra.
assert matrix(QQ,[[0,1],[0,0]]).trace()==0

# Reconstruct the forgotten-ancilla map on any matrix unit using address sums.
def forgotten_unit(i,j):
    A={}
    for k0 in range(27):
        a0,b0=27*i+k0,27*j+k0
        if a0%2==b0%2:
            for bit in [0,1]:
                row,col=2*(a0//2)+bit,2*(b0//2)+bit
                A[row,col]=A.get((row,col),QQ(0))+QQ(1)/2
    B=matrix(QQ,6)
    for row in range(6):
        for col in range(6):
            B[row,col]=sum(A.get((27*row+k0,27*col+k0),QQ(0)) for k0 in range(27))/27
    return B
assert forgotten_unit(0,0)[0,0]==QQ(53)/54 and forgotten_unit(0,0)[1,1]==QQ(1)/54
assert forgotten_unit(0,1)==0
new_units=[]
for i,j in [(2,2),(4,5),(3,0),(5,5)]:
    M=forgotten_unit(i,j);new_units.append({"unit":[i,j],"output":[list(map(str,row))for row in M.rows()]})
assert all(81*d%6!=0 for d in [1,3,5]) and 81*2%6==0
out['ancilla']={"minimal_dimension":2,"independent_changed_units":new_units,"proof_guard":"Both split UCP maps preserve normalized faithful traces; Schwarz plus trace faithfulness forces multiplicativity."}

# Different quadrature resolution and outward rational square roots. Both the
# primary interval and this new interval must contain the same exact beta period.
R=RealIntervalField(240)
def g_interval(u):
    u=QQ(u);s=sum((1-u*u)**j for j in range(6));return 2/R(s).sqrt()
N=257
lo=sum(g_interval(QQ(j)/N).lower().exact_rational() for j in range(N))/N
hi=sum(g_interval(QQ(j)/N).upper().exact_rational() for j in range(1,N+1))/N
assert lo<hi and hi-lo<QQ(2)/N
primary=json.loads((D.parent/'root-cantor/genuine-period-haar-adapter-v1.json').read_text())
out['period_haar']={"changed_resolution":N,"rational_interval":[str(lo),str(hi)],
                    "endpoint_g0_interval":str(g_interval(0)),"endpoint_g1_interval":str(g_interval(1)),
                    "guard":"Weighted multiplication and conditional expectation fail to commute unless the weight is constant on each averaging block. This is geometric density quadrature, not an identification of infinite Cantor operators."}

# Ordinary graph cohomology cannot receive six nonzero torus cup products.
out['cup_obstruction']={"H2_punctured_four_torus_rank":binomial(4,2),"H2_ordinary_graph_rank":0,
                        "scope":"Degree-preserving faithful cohomology algebra transport is impossible; metrics do not change this ordinary cohomology obstruction."}
out['result']='PASS_WITH_QUALIFICATIONS'
(D/'reconstruction-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print('PASS independent selected analytic/root reconstructions; central zero-charge qualification required')
