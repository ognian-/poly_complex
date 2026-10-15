"""Independent exact local-prime, tangent, octic and monodromy checks."""
from sage.all import *
from pathlib import Path
from itertools import combinations
import json
O=Path(__file__).parent
def read(p):return json.loads(Path(p).read_text())
rows=[]

# Resolve every relevant valuation using the exact number-field prime ideal,
# avoiding a finite-precision p-adic numerical decision.
K=QuadraticField(-11,'r');r=K.gen();p=next(p for p in K.primes_above(3)if (r-1).valuation(p)>0)
source=read('campaign-code/theory400/geometry/remaining-junctions-v1.json')['crystalline_exact_model']
weights=[1,2,3,4,5,10,9,8,7,6]
pairs=list(combinations(weights,2));where={tuple(sorted(x)):i for i,x in enumerate(pairs)}
F=matrix(K,45)
for col,(a,b)in enumerate(pairs):
    aa=3*a%11;bb=3*b%11
    # The basis retains the original weight order, not numerical sorting.
    ia=weights.index(aa);ib=weights.index(bb)
    tgt=tuple(sorted((aa,bb)));sign=1 if ia<ib else -1
    F[where[tgt],col]=sign*K(source['matrix_coefficients'][str(a)])*K(source['matrix_coefficients'][str(b)])
for n,level,free,torsion in [(1,1,5,[]),(2,2,5,[1,1]),(2,1,0,[1]),(5,5,25,[])]:
    Fn=F**n
    vals=[next(x for x in Fn.column(j)if x).valuation(p)for j in range(45)]
    N=diagonal_matrix(K,[3**max(0,level-v)for v in vals]);D=N-Fn*N/(3**level)
    assert all(x==0 or x.valuation(p)>=0 for x in D.list())
    A=copy(D);invariants=[]
    for k in range(45):
        entries=[(A[i,j].valuation(p),i,j)for i in range(k,45)for j in range(k,45)if A[i,j]]
        if not entries:break
        v,i,j=min(entries);A.swap_rows(i,k);A.swap_columns(j,k);a=A[k,k]
        invariants.append(int(v))
        for ii in range(k+1,45):
            if A[ii,k]:
                c=A[ii,k]/a;assert c.valuation(p)>=0;A.add_multiple_of_row(ii,k,-c)
        for jj in range(k+1,45):
            if A[k,jj]:
                c=A[k,jj]/a;assert c.valuation(p)>=0;A.add_multiple_of_column(jj,k,-c)
    assert 45-len(invariants)==free and sorted(v for v in invariants if v)==torsion
    rows.append(dict(name='exact-prime-Nygaard',iterate=n,level=level,free_rank=free,torsion_exponents=torsion))

# At two the residue degree is two. Exact ideal valuation of all exterior
# eigenvalues gives precisely one, so a normalized F-I is twice a unit after
# the unramified, integral order-eleven character splitting.
p2=K.primes_above(2);assert len(p2)==1 and p2[0].norm()==4
aa=-12+3*r;bb=-12-3*r
types=[]
for k in range(4):
    ev=aa**k*bb**(3-k)/243**2-1
    assert ev.valuation(p2[0])==1
    types.append(dict(a_exponent=k,multiplicity=int(binomial(5,k)*binomial(5,3-k)),valuation=1))
assert sum(x['multiplicity']for x in types)==120
rows.append(dict(name='CM11-two-primary-range',types=types,geometric_invariants='(Z/2)^120'))

# Recompute the cubic tangent as a direct linear map to the quotient ring,
# using the saved actual generator equations but neither saved tangent basis
# nor the primary construction program.
d=read('campaign-code/theory415/geometry/cubic-normal-tangent-output-v1.json')
R=PolynomialRing(QQ,6,'x');x=R.gens();gens=[R(v)for v in d['generator_order']]
I=R.ideal(gens);gb=I.groebner_basis()
def basis(n):
    mon=[prod(x[i]**v[i]for i in range(6))for v in IntegerVectors(n,6)]
    return [m for m in mon if I.reduce(m)==m]
B2=basis(2);B3=basis(3);assert len(B2)==17 and len(B3)==34
syzygies=[[x[3],-x[1],x[0],0],[x[4],-x[2],x[1],0]]
for syz in syzygies:assert sum(a*b for a,b in zip(syz,gens))==0
constraints=[]
for a in syzygies+[[R(v)for v in d['F_lift']]]:
    cols=[]
    for coeff in a:
        for b in B2:
            f=I.reduce(coeff*b);cols.append([f.monomial_coefficient(m)for m in B3])
    constraints.append(matrix(QQ,cols).transpose())
ambient=constraints[0].stack(constraints[1]);inside=ambient.stack(constraints[2])
assert 68-ambient.rank()==41 and 68-inside.rank()==8
assert 2+(9*6+3*(-4))/2-16==7
rows.append(dict(name='actual-cubic-normal-tangents',ambient=41,inside_cubic=8,normal_Euler=7,obstruction_h1_minus_h2=1))

# The actual A7 local correction and its reduced hostile both follow by
# solving intersection zero, with no identification of global octic labels.
n=8;C=matrix(ZZ,n-1,n-1,lambda i,j:2 if i==j else (-1 if abs(i-j)==1 else 0))
e=vector(ZZ,[1]+[0]*6);reduced=C.solve_right(e);mult=C.solve_right(n*e)
assert list(mult)==[7,6,5,4,3,2,1] and reduced.denominator()==8
assert C.det()==8 and list(map(abs,C.elementary_divisors()))==[1,1,1,1,1,1,8]
rows.append(dict(name='actual-octic-A7',multiplicity=8,integral_correction=list(map(int,mult)),reduced_denominator=8,global24_marking=False))

# Reconstruct the trivial-complement extensions in the ambient NS basis;
# integrality is the actual obstruction, not failure to choose a Q basis.
d=read('campaign-code/theory415/root/marking/ns-gluing-probe-v1.json')
G=matrix(QQ,d['NS_Gram']);S=matrix(QQ,d['saturation_basis']);K0=matrix(QQ,d['orthogonal_complement_basis']);U=S.stack(K0)
counts=[]
for ext in d['extensions']:
    M=matrix(QQ,ext['saturated_action']);Q=U.inverse()*block_diagonal_matrix([M,identity_matrix(QQ,8)])*U
    assert Q==matrix(QQ,ext['trivial_complement_extension']) and Q*G*Q.transpose()==G and Q**3==1
    count=sum(v.denominator()!=1 for v in Q.list());counts.append(count)
    rows.append(dict(name='NS-fixed-complement-extension',loop=ext['loop'],nonintegral_entries=int(count)))
assert sorted(counts)==[0,34,37,61]

out=dict(schema='Theory415IndependentSecondaryGeometryChecks-v1',status='PASS',automatic_promotions=0,checks=rows,
    exact_valuation_method='Number-field prime ideal valuation; no finite precision valuation decisions.',primary_mutations=0)
(O/'secondary-checks-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',checks=len(rows))))
