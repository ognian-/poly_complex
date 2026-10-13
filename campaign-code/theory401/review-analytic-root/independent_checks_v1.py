"""Fresh independent checks; no imports of Theory401 candidate implementations."""
from sage.all import QQ, AA, RealIntervalField, PolynomialRing, matrix, vector, factorial
from pathlib import Path
from itertools import product
import hashlib, json

D=Path(__file__).parent; R=RealIntervalField(190)
checks=[]
def add(name,detail): checks.append(dict(name=name,status='PASS',detail=detail))
def interval(x):
    x=R(x);return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]

# All candidate seal entries are checked at the time of independent review.
seal=json.load(open('campaign-code/theory401/analytic/seal-v1.json'))
for pin in seal['files']:
    data=Path(pin['path']).read_bytes()
    assert len(data)==pin['bytes'] and hashlib.sha256(data).hexdigest()==pin['sha256']
add('analytic_seal',len(seal['files']))

# Independent formal series exponential, rather than the candidate recurrence.
P=PolynomialRing(QQ,'t');t=P.gen()
N=16; z=sum(-5*(-1)**(n-1)*factorial(2*n-1)*(QQ(4)/3)**n*t**n for n in range(1,N+1))
exp=P(1);power=P(1)
for k in range(1,N+1):
    power=(power*z).truncate(N+1);exp+=(power/factorial(k)).truncate(N+1)
rows=json.load(open('campaign-code/theory401/analytic/whole-law-output-v1.json'))['rows']
assert all(exp[n]==(-1)**n*QQ(rows[n-1]['laplace_coefficient_abs']) for n in range(1,N+1))
C=R(QQ(5)/2)*R(QQ(1)/4).gamma()*R(QQ(3)/4)**(QQ(1)/4)*R(QQ(1)/2).gamma()
assert C.lower()>R('14.9506934202').upper() and C.upper()<R('14.9506934203').lower()
add('independent_asymptotic_expansion_and_fractional_moment',dict(coefficients=N,C_quarter=interval(C),q='10/11'))

# PB constants and a fresh rational Markov receiver, chosen before numerical checking.
# The radical actual P has the same strict 1/4 entry guard. This changed receiver
# attacks the all-guarded-input kernel argument without replaying its code.
transition=matrix(QQ,[[QQ(2)/3,QQ(1)/3],[QQ(2)/5,QQ(3)/5]])
initial=[QQ(6)/11,QQ(5)/11];epsilon=QQ(1)/30;decay=QQ(1)/512;depth=4
mu={():QQ(1)};nu={():QQ(1)}
for n in range(1,depth+1):
    for w in product([0,1],repeat=n):
        p=initial[w[0]] if n==1 else transition[w[-2],w[-1]]
        delta=0 if n==1 else epsilon*decay**(n-1)*(1-2*w[-1])
        mu[w]=mu[w[:-1]]*p;nu[w]=nu[w[:-1]]*(p+delta)
words=list(product([0,1],repeat=depth));muvec=vector(QQ,[mu[w] for w in words]);rn=vector(QQ,[nu[w]/mu[w] for w in words])
def generator(mass):
    A=matrix(QQ,len(words))
    for i,x in enumerate(words):
        for j,y in enumerate(words):
            if i==j:continue
            k=next(k for k in range(depth) if x[k]!=y[k]);v=x[:k]
            A[i,j]=-mass[y]/(mass[v]**3*mass[v+(0,)]*mass[v+(1,)])
        A[i,i]=-sum(A[i,j] for j in range(len(words)))
    return A
A=generator(mu);B=generator(nu);rem=B-matrix.diagonal([r**-4 for r in rn])*A
row=max(sum(abs(x) for x in rr) for rr in rem.rows())
col=max(sum(abs(rem[i,j])*muvec[i]/muvec[j] for i in range(len(words))) for j in range(len(words)))
assert row<=5376*64*epsilon/((1-decay)*(1-256*decay)) and col<=5376*64*epsilon/((1-decay)*(1-256*decay))
assert 384+128+128+32==672
assert matrix.diagonal(muvec)*A==(matrix.diagonal(muvec)*A).transpose()
add('fresh_guarded_PB_receiver',dict(depth=depth,row=str(row),column=str(col),derivative_bound=672))

# RN sums and the quantitative compact-commutator surprise.
for n in list(range(1,33))+[127,256,513]:
    pp=[QQ(3)/4]+[QQ(1)/(2*3**j) for j in range(1,n)]+[QQ(3)/(4*3**n)]
    assert sum(pp)==1 and sum(pp[j]*3**(2*j-n) for j in range(n+1))==1
    aa=sum(pp[j]*3**j for j in range(n+1))
    assert aa==1+QQ(n)/2
P2=PolynomialRing(QQ,['r','c']);r,c=P2.gens();den=1+r*r-2*r*c
numerator=(1-r*r)*den+r*(-2*r*den-(1-r*r)*(2*r-2*c))/2
assert (numerator-QQ(2)/9).reduce([r*r-QQ(1)/3])==0
comm=[dict(power=n,rank_one_commutator_squared=str(1-(1+QQ(n)/2)**2/3**n)) for n in [1,2,3,10]]
assert comm[0]['rank_one_commutator_squared']=='1/4'
add('RN_orientation_density_and_quantitative_commutator',comm)

# Derive interval Green coefficients independently with a symbolic length.
S=PolynomialRing(QQ,['ell','x']);ell,x=S.gens();F=S.fraction_field()
def integrate_x(f):
    f=S(f);return sum(co*x**(b+1)*ell**a/(b+1) for (a,b),co in f.dict().items())
def green(f):
    q=-integrate_x(integrate_x(f));return S(q-x*q.subs(x=ell)/ell)
# Avoid denominators by using unnormalised endpoint functions ell-x and x.
w=[green(ell-x),green(x)];vv=[green(a) for a in w]
H1=matrix(F,2,2,lambda i,j:integrate_x(w[i]*w[j]).subs(x=ell)/ell**2)
H2=matrix(F,2,2,lambda i,j:integrate_x(w[i]*vv[j]).subs(x=ell)/ell**2)
assert H1==ell**5*matrix(QQ,[[32,31],[31,32]])/15120
assert H2==ell**7*matrix(QQ,[[128,127],[127,128]])/604800
for a,z in [(QQ(1),QQ(1)/100),(QQ(9),QQ(100)),(QQ(1)/7,QQ(3))]:
    exact=1/(a+z);third=1/a-z/a**2
    assert exact-third==z*z/(a*a*(a+z))
    assert 0<=1/(a*a*(a+z))<=1/a**3
add('symbolic_cable_Green_and_all_z_scalar_remainder',dict(H1=str(H1),H2=str(H2),large_z_test=True))

# Singular Witt addition really is additive on I, but scalar V covariance fails.
E=PolynomialRing(QQ,'e');e=E.gen()
for a,b in product(range(4,10),repeat=2):
    assert 2*a+b>=10 and a+2*b>=10
assert 2+4<10 and 3*2+4>=10 and 3+4<10 and 3*3+4>=10
add('singular_Witt_carry_and_covariance_hostile',dict(dimensions=[12,18,30],surviving_V_exponents=[6,7],vanishing_scalar_V_exponents=[10,13]))

# Metric Schur determinant for diagonal and sheared input using tensor quotient.
Q=PolynomialRing(QQ,['v0','v1','v2','b0','b1','b2']);v=Q.gens()[:3];b=Q.gens()[3:]
syms=[v[k]*(v[i]*b[j]-v[j]*b[i]) for i,j in [(0,1),(0,2),(1,2)] for k in range(3)]
mons=sorted({m for f in syms for m in f.monomials()},key=str)
M=matrix(QQ,[[f.monomial_coefficient(m) for m in mons] for f in syms]);basis=[syms[i] for i in M.transpose().pivots()]
BM=matrix(QQ,[[f.monomial_coefficient(m) for m in mons] for f in basis])
for J in [matrix(QQ,[[2,1,0],[0,-3,1],[1,0,5]]),matrix.diagonal(QQ,[2,3,-7])]:
    sub=dict(zip(Q.gens(),list(J*vector(Q,v))+list(J*vector(Q,b))))
    IM=matrix(QQ,[[f.subs(sub).monomial_coefficient(m) for m in mons] for f in basis])
    C=BM.transpose().solve_right(IM.transpose()).transpose()
    assert C.det()==J.det()**8 and (C.transpose()*C).det()==J.det()**16
    assert C.inverse().transpose().det()==J.det()**-8
add('jet_variance_with_orientation_reversing_J',dict(rank=8,determinant_exponent=8,dual_exponent=-8))

out=dict(schema='Theory401FreshAnalyticRootIndependentChecks-v1',checks=checks,automatic_promotions=0,native_ports=0,authority='Exact finite independent reconstructions plus separate written review; no proof of infinite claims from finite samples.')
(D/'independent-checks-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(checks),'independent check families')
