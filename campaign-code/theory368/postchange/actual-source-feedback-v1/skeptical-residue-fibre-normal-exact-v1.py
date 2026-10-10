"""Pure rational hostile checks; no source/index/backend or prior-file writes."""
from fractions import Fraction
from math import isqrt
from hashlib import sha256
from pathlib import Path
import json

OUT=Path(__file__).resolve().parent


def floor(x): return x.numerator//x.denominator
def sectors(L, even=False):
    M=isqrt(floor(L)); result=0
    for n in range(1,M+1):
        if even and n%2: continue
        A=L/n-n
        result+=2*n*floor(A+Fraction(1,2))
    return result


def explicit(L, even=False):
    result=0
    for n in range(1,isqrt(floor(L))+1):
        if even and n%2: continue
        j=0
        while Fraction(n*n)+n*j+Fraction(n,2)<=L:
            result+=2*n
            j+=1
    return result


def main():
    # pi*h^2=4; dividing the actual eigenvalue by pi^2*h gives
    # n^2+n*j+n/2. All cutoff and multiplicity checks are exact rationals.
    cutoffs={Fraction(i,4) for i in range(1025)}
    for n in range(1,13):
        for j in range(13):
            ground=Fraction(n*n+n*j)+Fraction(n,2)
            cutoffs.update([ground-Fraction(1,8),ground,ground+Fraction(1,8)])
    for L in sorted(cutoffs):
        assert sectors(L)==explicit(L)
        assert sectors(L,True)==explicit(L,True)
    first=Fraction(3,2)
    assert sectors(first)==2  # Both signs, each multiplicity one.
    assert 2*floor(first-1)==0  # Dropping +1/2 misses the ground state.
    large=[]
    for R in [10,20,100,1000]:
        L=Fraction(R*R)
        central=sectors(L)
        main=2*L*R-2*Fraction(R*(R+1)*(2*R+1),6)
        error=central-main
        assert abs(error)<=Fraction(R*(R+1),2)
        large.append(dict(R=R,central_count=central,even_central_count=sectors(L,True),
                          leading_full=str(Fraction(4,3)*R**3),leading_even=str(Fraction(2,3)*R**3),
                          exact_floor_error=str(error),floor_error_bound=str(Fraction(R*(R+1),2))))
    def mul(a,b,e):return (a[0]+b[0],a[1]+b[1],a[2]+b[2]+e*a[0]*b[1])
    def cover(a):return (a[0],a[1],2*a[2])
    lattice=[(a,b,c) for a in [-1,0,1] for b in [-1,0,1] for c in [-1,0,1]]
    for a in lattice:
        for b in lattice:assert cover(mul(a,b,1))==mul(cover(a),cover(b),2)
    c=Fraction(1,4)
    scalar_minorization_eigenvalues=[2-c,-c]
    assert scalar_minorization_eigenvalues[1]<0
    conditional_minorization_eigenvalues=[2*(1-c),0]
    assert all(x>=0 for x in conditional_minorization_eigenvalues)
    result=dict(schema='Theory368SkepticalResidueFibreNormalExactChecks-v1',status='PASS-exact-rational-controls',
        cutoff_tests=len(cutoffs),full_and_even_counts_each_tested=True,first_ground_state_count=2,
        dropped_half_floor_hostile_rejected=True,large_cutoff_checks=large,lattice_product_checks=len(lattice)**2,
        target_central_image='even integers; quotient index2, not primitive central isomorphism',
        constant_matrix_density=[2,0],scalar_minorization_eigenvalues=[str(x) for x in scalar_minorization_eigenvalues],
        conditional_minorization_eigenvalues=[str(x) for x in conditional_minorization_eigenvalues],
        scalar_full_matrix_minorization_hostile_rejected=True,automatic_promotions=0,
        Source_instances=0,index_instances=0,metadata_queries=0,global_writes=0,
        limit='Arithmetic checks do not prove the analytic residue, heat kernel premise, compact Kähler construction or entropy extension; written reconstruction remains advisory.')
    path=OUT/'skeptical-residue-fibre-normal-exact-receipt-v1.json'
    data=(json.dumps(result,sort_keys=True,indent=2)+'\n').encode()
    with path.open('xb') as stream:stream.write(data)
    print(dict(path=str(path),bytes=len(data),sha256=sha256(data).hexdigest()))


if __name__=='__main__':main()
