"""Independent exterior evaluation on quotient lattice bases; Sage exact arithmetic."""
from sage.all import ZZ, QQ, matrix, vector
from itertools import product, combinations
from pathlib import Path
from math import gcd
from random import Random
import json, hashlib

OUT=Path(__file__).resolve().parent
rng=Random(376891)

def subgroup(n,gens):
    H={(0,0,0,0)}
    for g in gens:
        H={tuple((x[i]+a*g[i])%n for i in range(4)) for x in H for a in range(n)}
    return H

def basis(n,gens):
    b=matrix(ZZ,[[n*int(i==j) for j in range(4)] for i in range(4)]+list(map(list,gens))).row_module().basis_matrix()
    return b, matrix(QQ,b)/n

rows=[];checked=0
for n in [1,2,3,4,6,8,9]:
    generator_sets=[[],[(1,1,0,0)],[(1,0,0,0),(0,1,0,0)],
                    [tuple(int(i==j) for i in range(4)) for j in range(4)]]
    generator_sets += [[tuple(rng.randrange(n) for _ in range(4)) for _ in range(d)] for d in [1,2,3,4]]
    for gens in generator_sets:
        H=subgroup(n,gens);B,L=basis(n,gens);m=len(H)
        assert abs(B.det())*m==n**4
        # All values of i_k Omega on triples of a full lattice basis.
        minors=matrix(QQ,[[(-1)**i*L.matrix_from_rows_and_columns(J,[j for j in range(4) if j!=i]).det()
                         for i in range(4)] for J in combinations(range(4),3)])
        profiles=[(0,0,0,0),(1,1,0,0),(n,2*n,-n,0),(n**3,0,0,0)]
        profiles += [tuple(rng.randint(-3*n,3*n) for _ in range(4)) for _ in range(20)]
        profiles += [tuple(int(m*x/n) for x in g) for g in gens if all((m*x)%n==0 for x in g)]
        feasible=0
        for k in profiles:
            evaluations=minors*vector(QQ,k)
            via_exterior=all(x.denominator()==1 for x in evaluations)
            via_claim=all((n*x)%m==0 for x in k) and tuple((n*x//m)%n for x in k) in H
            assert via_exterior==via_claim
            feasible+=int(via_exterior);checked+=1
        rows.append(dict(N=n,generators=gens,order=m,integer_scaled_lattice_basis=[list(map(int,r)) for r in B.rows()],
                         profiles_checked=len(profiles),feasible=feasible))

sharp=[]
for n,k,gens in [(4,(2,2,0,0),[(1,1,0,0),(0,0,2,0)]),
                 (6,(4,2,0,0),[(2,1,0,0),(0,0,3,0)]),
                 (8,(4,4,0,0),[(1,1,0,0),(0,0,2,0)]),
                 (9,(3,3,0,0),[(1,1,0,0),(0,0,3,0)])]:
    H=subgroup(n,gens);m=n*gcd(n**3,gcd(*k));assert len(H)==m
    assert tuple((n*x//m)%n for x in k) in H
    sharp.append(dict(N=n,k=k,order=m,orbit=n**4//m,generators=gens))

# Radical-zero necessity is strong; the radical test alone is not sufficient.
# 3 e12 is zero modulo3, yet its value on e1/3,e2/3 is1/3.
B,L=basis(3,[(1,0,0,0),(0,1,0,0)])
a=matrix(QQ,4);a[0,1]=3;a[1,0]=-3
evaluation=L*a*L.transpose()
assert any(x.denominator()!=1 for x in evaluation.list())
hostile=dict(profile=[3,0,0,0,0,0],subgroup_generators=[[1,0,0,0],[0,1,0,0]],
             mod3_radical_is_all=True,integral_descent=False,
             lattice_pairing_matrix=[[str(x) for x in r] for r in evaluation.rows()],
             conclusion='Radical containment remains NECESSARY ONLY for arbitrary integral profiles.')

p=dict(schema='Theory376IndependentQuotientLatticeReview-v1',status='PASS',
       lattice_families=rows,exact_profile_tests=checked,sharp_composite_examples=sharp,
       degree_two_insufficiency_hostile=hostile,bounded_composite_tests_not_general_proof=True,
       automatic_promotions=0,formal_proof_claimed=False,
       code_sha256=hashlib.sha256(Path(__file__).read_bytes()).hexdigest())
(OUT/'lattice-checks-v1.json').write_text(json.dumps(p,indent=2)+'\n')
print(json.dumps(dict(status='PASS',lattice_families=len(rows),profile_tests=checked,
                     composite_sharp_examples=len(sharp),degree_two_mod3_sufficiency_rejected=True)))
