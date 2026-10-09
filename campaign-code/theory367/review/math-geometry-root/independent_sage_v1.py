"""Actual input certificates and integral Smith reconstruction; advisory only."""
from pathlib import Path
from itertools import product, combinations
from hashlib import sha256
import json
from sage.all import ZZ, QQ, GF, PolynomialRing, matrix, vector

ROOT=Path(__file__).resolve().parents[4];OWN=Path(__file__).resolve().parent
def read(p):return json.loads((ROOT/p).read_text())

# Reconstruct the literal restriction before consuming the unit multipliers.
src=read('theory329-scroll-receiver.json')
old=read('campaign-code/theory367/geometry/triangular329-receipt-v1.json')
cert=read('campaign-code/theory367/geometry/triangular329-unit-certificate-v2.json')
A=PolynomialRing(QQ,names=('a','b','c','d','e','f'))
a,b,c,d,e,f=A.gens();B=PolynomialRing(A,names=('u','v','w'));u,v,w=B.gens()
X=PolynomialRing(QQ,names=tuple('x'+str(i) for i in range(6)))
F=X(src['integral_cubic'])
res=X.hom([u,v,w,a*u+b*v+c*w,d*v+e*w,f*w],B)(F)
polys=[]
for row in old['coefficients']:
    i,j,k=row['monomial'];q=res.monomial_coefficient(u**i*v**j*w**k)
    assert q==A(row['coefficient']);polys.append(q)
assert len(polys)==10
qs=[A(q) for q in cert['rational_multipliers']]
assert sum((q*g for q,g in zip(qs,polys)),A.zero())==1
den=ZZ(cert['integer_denominator']);iqs=[A(q) for q in cert['integer_multipliers']]
assert all(q*den==iq for q,iq in zip(qs,iqs))
assert sum((q*g for q,g in zip(iqs,polys)),A.zero())==den
incidence=dict(actual_literal_coefficients=10,rational_unit_sum=True,integer_denominator=int(den),all_characteristic_zero_extension_points_rejected=True,full9parameter_nonclaim=True)

# Actual marked Hermitian Gram and every order-two discriminant coset.
oldH=read('campaign-code/theory359/corpus/hermitian-fourfold.json')
frob=read('campaign-code/theory366/geometry/hermitian-frobenius-receipt-v1.json')
G=matrix(ZZ,oldH['integral_intersection_gram']);assert G.det()==4
smith=G.smith_form(transformation=False);ds=[int(smith[i,i]) for i in range(23)]
assert ds==[1]*21+[2]*2
ones=vector(QQ,[1]*23);h2=G.change_ring(QQ).solve_right(ones)
assert all(x in ZZ for x in h2) and h2*G*h2==3
cosets=[]
for row in frob['discriminant_half_classes']:
    z=vector(QQ,row)/2;assert all(x in ZZ for x in G*z)
    sq=z*G*z;deg=z*ones;assert sq in ZZ and deg in ZZ
    assert ZZ(sq-deg)%2==1
    cosets.append([int(sq),int(deg)])
assert sorted(cosets)==sorted([[22,7],[12,5],[14,5]])
hermitian=dict(rank=23,determinant=4,Smith=ds,coset_square_degree_pairs=cosets,source_rational_span_required=True,numerical_only=True)

# Independently form the actual sign incidence from end/start face operations.
verts=list(product(range(3),repeat=4));axis={q:list(combinations(range(4),q)) for q in range(5)}
cells={q:[(v,I) for v in verts for I in axis[q]] for q in range(5)}
ix={q:{c:a for a,c in enumerate(cells[q])} for q in range(5)}
Ds=[]
for q in range(4):
    entries={}
    for row,(v,J) in enumerate(cells[q+1]):
        for t,j in enumerate(J):
            I=J[:t]+J[t+1:];z=list(v);z[j]=(z[j]+1)%3
            entries[row,ix[q][v,I]]=entries.get((row,ix[q][v,I]),0)-(-1)**t
            transport=-1 if j==0 and v[0]==2 else 1
            key=(row,ix[q][tuple(z),I]);entries[key]=entries.get(key,0)+(-1)**t*transport
    Ds.append(matrix(ZZ,len(cells[q+1]),len(cells[q]),entries,sparse=True))
for q in range(3):assert Ds[q+1]*Ds[q]==0
smithrows=[]
for q,D in enumerate(Ds):
    T=D.dense_matrix().smith_form(transformation=False)
    diag=[abs(int(T[j,j])) for j in range(min(T.dimensions())) if T[j,j]]
    unit,twos=((80,1),(240,3),(240,3),(80,1))[q]
    assert diag==[1]*unit+[2]*twos
    smithrows.append(dict(degree=q,ones=unit,twos=twos))
fields=[]
for p in (2,3,5,7):
    ranks=[D.change_ring(GF(p)).rank() for D in Ds]
    full=[len(cells[q])-(ranks[q-1] if q else 0)-(ranks[q] if q<4 else 0) for q in range(5)]
    trunc=full[:3]+[len(cells[3])-ranks[2]]
    assert full==([1,4,6,4,1] if p==2 else [0,0,0,0,0])
    assert trunc==([1,4,6,84] if p==2 else [0,0,0,81])
    fields.append(dict(p=p,full=full,truncated=trunc))
sign=dict(actual_square_zero=True,actual_Smith=smithrows,changed_prime_controls=fields,integral_truncated_free_rank=81,integral_truncated_top_two_torsion_rank=3,noncanonical_split=True,unit_sign_is_distinct_from_integral_wrap2=True)

# Nontrivial Frobenius coefficients demonstrate why twists cannot be dropped.
k=GF(8,name='z');z=k.gen()
def sig(x,n):return x**(2**(n%3))
twistchecks=0
for s in range(1,9):
    for alpha in k:
        for x in k:
            assert sig(sig(alpha,s)*x,-s)==alpha*sig(x,-s);twistchecks+=1
assert sig(z,-1)!=z
# source sigma_*^s' -> sigma_*^s requires sigma^(s-s') on coefficients.
for s in range(1,6):
    for sp in range(s,8):
        for alpha in k:
            for x in k:
                assert sig(sig(alpha,sp)*x,s-sp)==sig(alpha,s)*sig(x,s-sp)
                assert sig(sig(x,s-sp),-s)==sig(x,-sp);twistchecks+=2
semilinear=dict(nontrivial_residue_model='F8 for automorphism checks only, not source actual residue',checks=twistchecks,raw_twist_map='sigma^(s-s_prime)',identified_map='identity on coefficient before p^(a_prime-a)',untwisted_raw_formula_fails=True)

receipt=dict(schema='Theory367IndependentGeometryRootSageControls-v1',status='PASS',automatic_promotions=0,incidence=incidence,Hermitian=hermitian,sign=sign,semilinear=semilinear,authority='Advisory independent exact local reconstruction; written geometric antecedents remain separate')
(OWN/'independent-Sage-receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print('PASS actual329multipliedunit, all3Hermitiancosets, actualintegralSmith, changedprime5/7, and nontrivialFrobeniustwists')
