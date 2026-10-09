"""Exact polynomial/unit and tame-boundary controls on the supplied family.
No general Milnor K equality solver and no geometry promotion.
"""
from pathlib import Path
from itertools import combinations,permutations
from hashlib import sha256
import json
from sage.all import GF,PolynomialRing
ROOT=Path(__file__).resolve().parents[4];OWN=Path(__file__).resolve().parent
receipt=json.loads((ROOT/'campaign-code/theory367/orthogonal/native-Milnor-marked-flags-receipt-v1.json').read_text())
A=PolynomialRing(GF(2),name='t');t=A.gen()
def polynomial(bits):return A.sum(t**i for i in range(bits.bit_length()) if bits>>i&1)
entries=receipt['marked_extra_cohomology_generators'];bits=[e['polynomial_bits'] for e in entries]
labels=[e['cohomology_label'][1] for e in entries]
assert labels==[v for v in range(81) if v!=79]
# Sage's independent irreducibility engine, rather than the author's divisions.
ps=[polynomial(b) for b in bits]
assert len(set(ps))==80 and all(p.is_irreducible() and p.degree()>=2 and p[0]==1 for p in ps)
enumerated=[]
for d in range(2,10):
    for b in range((1<<d)+1,1<<(d+1),2):
        if polynomial(b).is_irreducible():enumerated.append(b)
assert enumerated[:80]==bits
for i,p in enumerate(ps):
    k=GF(2**int(p.degree()),name='a',modulus=p);a=k.gen()
    assert a!=0 and a!=1
    for j,q in enumerate(ps):assert bool(q(a)==0)==(i==j)
    assert p[0]==1

# Literal factors are coordinate variables, irreducible polynomials, or
# nonzero residual constants. A flag step is evaluated by its actual
# uniformizer valuation and unit residue. This supplied family has at most
# one uniformizer factor at every step, so no generic relation solver is used.
def coord(i):return ('t',i)
def prime(b):return ('p',b)
def val(f,flag):
    if f[0]=='c':return 0
    if flag[0]=='t':
        if f[0]=='t':return int(f[1]==flag[1])
        if flag[1]==0:
            p=polynomial(f[1]);return int(min(p.exponents()))
        return 0
    p=polynomial(flag[1])
    if f[0]=='t':return int(f[1]==0 and polynomial(2)%p==0)
    q=polynomial(f[1]);n=0
    while q%p==0:q//=p;n+=1
    return n
def unit_residue(f,flag):
    assert val(f,flag)==0
    if f[0]=='c':return f
    if flag[0]=='t':
        if flag[1]==0 and f[0]=='p':return ('c',int(polynomial(f[1])[0]))
        return f
    p=polynomial(flag[1]);k=GF(2**int(p.degree()),name='a',modulus=p);a=k.gen()
    if f[0]=='p':x=polynomial(f[1])(a)
    elif f==coord(0):x=a
    else:return f
    assert x!=0
    # Only equality with1 matters for subsequent coordinate boundaries.
    return ('c',1 if x==1 else 2)
def one_boundary(coefficient,factors,flag):
    if any(f==('c',1) for f in factors):return []
    vs=[val(f,flag) for f in factors]
    assert sum(bool(x) for x in vs)<=1,'outside supplied one-uniformizer family'
    if not any(vs):return []
    i=next(i for i,x in enumerate(vs) if x)
    remaining=tuple(unit_residue(f,flag) for j,f in enumerate(factors) if j!=i)
    if any(f==('c',1) for f in remaining):return []
    return [(coefficient*(-1)**i*vs[i],remaining)]
def flag_value(factors,flag):
    terms=[(1,tuple(factors))]
    for step in flag:
        terms=[out for c,f in terms for out in one_boundary(c,f,step)]
    assert all(not f for _,f in terms)
    return sum(c for c,_ in terms)
coordinates=[I for I in combinations(range(4),3)]
symbols=[tuple(coord(i) for i in I) for I in coordinates]+[(prime(b),coord(1),coord(2)) for b in bits]
flags=[tuple(coord(i) for i in I) for I in coordinates]+[(prime(b),coord(1),coord(2)) for b in bits]
matrix=[[flag_value(symbol,flag) for symbol in symbols] for flag in flags]
assert matrix==[[int(i==j) for j in range(84)] for i in range(84)]
lower=0
for d in range(3):
    Is=list(combinations(range(4),d))
    for i,I in enumerate(Is):
        for j,J in enumerate(Is):assert flag_value([coord(x) for x in J],[coord(x) for x in I])==int(i==j);lower+=1
def parity(seq):return (-1)**sum(seq[i]>seq[j] for i in range(len(seq)) for j in range(i+1,len(seq)))
for I in coordinates:
    for perm in permutations(I):
        assert flag_value([coord(x) for x in I],[coord(x) for x in perm])==parity(perm)
for b in bits:
    assert flag_value([prime(b),coord(1),coord(2)],[coord(2),coord(1),prime(b)])==-1
# Untruncated source-zero product goes to a genuinely nonzero KM4 symbol.
for perm in permutations(range(4)):
    assert flag_value([coord(i) for i in range(4)],[coord(i) for i in perm])==parity(perm)

out=dict(schema='Theory367IndependentMilnorAdapterReviewControls-v2',status='PASS',automatic_promotions=0,authority='Independent actual polynomial/unit tests and tame-boundary calculations for the supplied family; mathematical Milnor relations and source-ring antecedents reviewed in prose',source_root=79,all80polynomials_independently_irreducible=True,author_enumeration_order_matches=True,all6400finite_extension_prime_unit_tests=True,computed_full_degree3_flag_entries=7056,lower_degree_identity_entries=lower,reverse_flag_orientation_tests=104,all24untruncated_degree4_flags_nonzero=True,source_C4_added=0,target_truncation_guard_required=True,actual_torus_doubling_naturality_claimed=False,Chow_rank80_claimed=False,source_total_integral_rank=95,full_degree3_computed_matrix=matrix,polynomial_degrees=[int(p.degree()) for p in ps])
(OWN/'Milnor-independent-receipt-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS80Sageirreducibles6400actualresidualunits7056computedtameflagentries; full95integraladapterguarded')
