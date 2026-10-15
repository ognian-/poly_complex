"""Independent correspondence evaluation; own Cantor composition, no producer import."""
from sage.all import *
from pathlib import Path
import json, hashlib, time

OUT = Path(__file__).parent
t0 = time.time()
K = GF(3**6, 'a'); g = K.multiplicative_generator()
L = GF(3**42, 'b')
emb = K.hom([K.modulus().change_ring(L).roots()[0][0]], L)
R = PolynomialRing(L, 's'); s = R.gen(); f = s**7-1
O = (R(1), R(0))

def reduced(u, v):
    u = u.monic(); v %= u
    assert (f-v*v) % u == 0
    while u.degree() > 3:
        u = ((f-v*v)//u).monic()
        v = (-v) % u
    assert (f-v*v) % u == 0
    return (u, v)

def add(A, B):
    u1,v1=A; u2,v2=B
    d1,e1,e2=u1.xgcd(u2)
    d,c1,c2=d1.xgcd(v1+v2)
    u=(u1*u2)//(d*d)
    v=(c1*e1*u1*v2+c1*e2*u2*v1+c2*(v1*v2+f))//d
    return reduced(u,v)

def mul(n,A):
    if n<0:return mul(-n,(A[0],-A[1]))
    B=O
    while n:
        if n%2:B=add(B,A)
        A=add(A,A);n//=2
    return B

def isum(items):
    items=list(items)
    # Balanced summation differs from the producer's sequential additions.
    while len(items)>1:
        items=[add(items[i],items[i+1]) if i+1<len(items) else items[i] for i in range(0,len(items),2)]
    return items[0] if items else O

ii=emb(g**182); cc=emb(g**13); alpha=emb(g**91)
assert ii**2 == -1 and alpha**4 == -1
A12=matrix(L,[[cc,cc,0],[-cc**27,cc**27,0],[0,0,1]])
A23=matrix(L,[[1,0,0],[0,cc,cc],[0,-cc**27,cc**27]])
M=A12*A23; diag=diagonal_matrix(L,[1,emb(g**26),1])
matpairs=[(M,diag*M.apply_map(lambda x:x**27)),
          (diag*M.apply_map(lambda x:x**3),M.apply_map(lambda x:x**81)),
          (M.apply_map(lambda x:x**9),diag*M.apply_map(lambda x:x**243))]
for pair in matpairs:
    for A in pair:
        assert A.apply_map(lambda x:x**27).transpose()*A == identity_matrix(L,3)

Eprime=EllipticCurve(K,[1,0]); oldpath=Path('campaign-code/theory415/geometry/CM11-named-seven-output-v1.json')
old=json.loads(oldpath.read_text())
P=Eprime([K(x) for x in old['P_plus']]); Q=Eprime([K(x) for x in old['P_minus']])
assert 7*P==Eprime(0) and 7*Q==Eprime(0)
assert Eprime(P[0]**3,P[1]**3)==2*P and Eprime(Q[0]**3,Q[1]**3)==5*Q
assert P.weil_pairing(Q,7)==g**104

def point_div(Ainv, xyz):
    a,b,c=Ainv*vector(L,xyz)
    if not c:return O
    x=-(a/c)**4; y=(b/c)**14
    assert y*y==x**7-1
    return (s-x,R(y))

origin_roots=(s**14-ii).roots(multiplicities=False)
assert len(origin_roots)==14
baselines={}
for n,pair in enumerate(matpairs):
    for k,A in enumerate(pair):
        baselines[n,k]=mul(7,isum(point_div(A.inverse(),[r,0,1]) for r in origin_roots))

def eval_at(P,n,k,wrong_j=False):
    a,b=emb(P[0]),emb(P[1])
    if wrong_j: a,b=a*alpha**2,b*alpha**3
    else:a,b=a/alpha**2,b/alpha**3
    assert b*b==a*a*a-a
    v=2*a/b;w=a*v*v/2-1
    xr=(s**14-ii*w).roots(multiplicities=False)
    yr=(s**7-v).roots(multiplicities=False)
    assert len(xr)==14 and len(yr)==7
    assert all(r**28+t**28+1==0 for r in xr for t in yr)
    # The inverse map is tested pointwise in addition to the curve equation.
    assert 2*(w+1)/v**2==a and 4*(w+1)/v**3==b
    Ainv=matpairs[n][k].inverse()
    D=isum(point_div(Ainv,[r,t,1]) for t in reversed(yr) for r in reversed(xr))
    D=add(D,mul(-1,baselines[n,k]))
    assert mul(7,D)==O
    return D

cols=[]
for n in range(3):
    for pt in (P,Q):cols.append(mul(4,add(eval_at(pt,n,0),eval_at(pt,n,1))))
    print('direct component',n,'seconds',time.time()-t0,flush=True)

def frob(A,n):return tuple(R([c**(3**n) for c in p]) for p in A)
assert all(frob(A,6)==A for A in cols)
direct_controls=[]
for n in (1,2):
    for j,eig in enumerate((2,5)):
        expected=mul(int(GF(7)(eig)**(-n)),frob(cols[j],n))
        assert cols[2*n+j]==expected
        direct_controls.append({'component':n,'target':['plus','minus'][j],'agrees':True})

checks=[]
for cand in old['all_four_candidates']:
    vals=[isum(mul(int(c),D) for c,D in zip(vec,cols)) for vec in cand['coordinate_generators']]
    checks.append({'eigenvalues':cand['Frobenius_eigenvalues'],'zero_images':[v==O for v in vals]})
assert [r['eigenvalues'] for r in checks if all(r['zero_images'])]==[[1,4]]
# Genuine changed input: rebuild 98-point fibers of 3P and 3Q, not linearity
# internal to a precomputed column table.
for j,pt in enumerate((P,Q)):
    changed=mul(4,add(eval_at(3*pt,0,0),eval_at(3*pt,0,1)))
    assert changed==mul(3,cols[j])
# Reversing the target isomorphism is not interchangeable with j^{-1}.
wrong=mul(4,add(eval_at(P,0,0,True),eval_at(P,0,1,True)))
assert wrong!=cols[0]
producer=json.loads(Path('campaign-code/theory416/geometry/CM11-seven-evaluation-output-v1.json').read_text())
assert [[str(u),str(v)] for u,v in cols]==producer['component_images_Mumford']
result={'schema':'Theory416IndependentCM11Review-v1','status':'PASS','automatic_promotions':0,
 'method':'Independent xgcd Cantor implementation and balanced divisor summation; six columns evaluated directly through all six original Hermitian matrices; producer code not imported.',
 'field':{'modulus':str(L.modulus()),'F729_embedding':str(emb(K.gen()))},
 'direct_component_controls':direct_controls,'all_four_candidates':checks,
 'selected_eigenvalues':[1,4],'degree_of_each_nonzero_q_fiber':98,'origin_fiber_degree':98,
 'actual_3P_and_3Q_fibers_match_triple':True,'reversed_j_orientation_changes_image':True,
 'all_six_Mumford_columns_match_producer':True,'all_images_F729_fixed':True,
 'remaining':'Equality with full order49 seven-primary kernel uses retained degree/isotropy theorem. No three-primary, integral marking or physical map established.',
 'seconds':time.time()-t0}
(OUT/'CM11-independent-output-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print('PASS independent CM11',time.time()-t0,flush=True)
