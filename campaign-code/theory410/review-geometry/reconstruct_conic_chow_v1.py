"""Fresh reviewer: reconstruct final equations and catalog kernel, never mutate producers."""
from sage.all import *
from pathlib import Path
import json, hashlib, time
D=Path(__file__).parent
ROOT=Path.cwd()
def read(p): return json.loads(Path(p).read_text())
def pin(p):
    b=Path(p).read_bytes(); return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
start=time.time()
old=Path('campaign-code/theory409/root/marking'); cur=Path('campaign-code/theory410/root/marking')
base=read(old/'second-field-output-v1.json'); previous=read(old/'second-conic-inverse-output-v6.json')
Q=PolynomialRing(QQ,'x'); Kb=NumberField(Q(base['Kpoly']),'k'); k=Kb.gen()
S=PolynomialRing(Kb,'a'); K=S.quotient(S.gen()**3-3,'r'); r=K.gen()
R=PolynomialRing(K,names=('t','u','z','y'),order='degrevlex'); t,u,z,y=R.gens()
env=dict(t=t,u=u,z=z,y=y,k=K(k),r=r)
def divrem(f,h):
    quotient=R.zero(); remainder=R.zero()
    e0=tuple(h.exponents()[0]); c0=h.coefficients()[0]
    while f:
        e=tuple(f.exponents()[0]); c=f.coefficients()[0]
        mon=R.monomial(*e)
        if all(a>=b for a,b in zip(e,e0)):
            step=(c/c0)*R.monomial(*[a-b for a,b in zip(e,e0)])
            quotient+=step; f-=step*h
        else:
            remainder+=c*mon; f-=c*mon
    return quotient,remainder
P=t*z*(t*t-z*z)*(t*t-4*z*z); F=y**6+u**6-P
def period(q,B):
    h,rem=divrem(u**6-P+B**2,q); assert rem==0
    return -6*matrix(R,[[p.derivative(a) for a in (t,u,z)] for p in (q,h,B)]).det()
# Independent four-variable Jacobian normal form retains the omitted y² factor.
T=PolynomialRing(QQ,names=('T','U','Z','Y')); tt,uu,zz,yy=T.gens()
ff=yy**6+uu**6-tt*zz*(tt*tt-zz*zz)*(tt*tt-4*zz*zz)
J=T.ideal([ff.derivative(v) for v in T.gens()]); gb=J.groebner_basis()
socle=matrix(T,[[ff.derivative(a,b) for b in T.gens()] for a in T.gens()]).det().reduce(gb)
se=tuple(socle.exponents()[0]); sc=socle.monomial_coefficient(T.monomial(*se))
weights={}
def residue(f):
    ans=K.zero()
    for e,c in f.dict().items():
        # P_D has removed y²; test monomial likewise has y². Restore y^4.
        ee=(e[0],e[1],e[2],e[3]+4)
        if ee not in weights:
            weights[ee]=T.monomial(*ee).reduce(gb).monomial_coefficient(T.monomial(*se))/sc
        ans+=c*weights[ee]
    return ans
def mons(d): return [t**i*u**j*z**(d-i-j) for i in range(d+1) for j in range(d+1-i)]
six=mons(6)
pair=matrix(QQ,[[QQ(str(residue(a*b))) for a in six] for b in six]); assert pair.rank()==19
catalog=read(old/'integral-cycle-catalog-v1.json'); gs=catalog['generators']; byid={g['id']:g for g in gs}
anti=read('campaign-code/theory406/root/marking/original-anti8-conic-catalog-v1.json')['curves']
common=read(cur/'common-conic-embedding-output-v1.json')
ga=K(sage_eval(next(a['exact'] for a in common['linear_roots'] if a['root_index']==2),locals={'k':k}))
ca=-sage_eval(anti[24]['field']['c_equation'],locals={'g':ga,'c':K.zero()})
gbb=sage_eval(previous['g_in_absolute'],locals=env); cb=sage_eval(previous['c_in_absolute'],locals=env)
z12=sage_eval(previous['base_generator_in_absolute'],locals=env)
cache={}; target_rows=[]
for n in (0,1):
    inp=read(cur/f'retained-target-{n}-actual-output-v1.json')
    inverse=read(cur/f'retained-target-{n}-inverse-output-v2.json')
    quad=sage_eval(inp['quad'],locals=env); B=sage_eval(inp['sheet_polynomial'],locals=env)
    assert divrem(P-u**6-B**2,quad)[1]==0
    assert matrix(K,[[quad.derivative(a,b)/2 for b in (t,u,z)] for a in (t,u,z)]).det()!=0
    desired=R.zero(); ns=zero_vector(QQ,18); marked=zero_vector(QQ,22)
    for item in inp['source_class']:
        gen=byid[item['id']]; idx=gs.index(gen); coefficient=QQ(item['coefficient'])
        ns+=coefficient*vector(QQ,gen['NS_coordinates'])
        if idx not in cache:
            ce=dict(t=t,u=u,z=z,V=y**3,ii=z12**3,zz3=z12**4,rt2=z12+1/z12,i=z12**3,zeta3=z12**4,cube_root_3=r)
            ce.update(g=ga if idx<36 else gbb,c=ca if idx<36 else cb)
            q=sage_eval(gen['ideal_generators'][0],locals=ce); b=y**3-sage_eval(gen['ideal_generators'][1],locals=ce)
            cache[idx]=period(q,b)
        desired+=coefficient*cache[idx]
    assert list(ns)==list(map(QQ,inverse['NS_coordinates']))
    actual=period(quad,B)
    assert all(residue((actual-desired)*a)==0 for a in six)
    quadratic_pair=matrix(K,[[residue(desired*a*b) for a in mons(2)] for b in mons(4)])
    cubic_pair=matrix(K,[[residue(desired*a*b) for a in mons(3)] for b in mons(3)])
    assert quadratic_pair.rank()==5 and cubic_pair.rank()==6
    # Opposite sheet reverses nonzero primitive residue and is rejected.
    assert any(residue((period(quad,-B)-desired)*a)!=0 for a in six)
    target_rows.append(dict(target=n,containment=True,smooth=True,quadratic_kernel=1,cubic_kernel=4,degree6_tests=len(six),restricted_pairing_rank=19,all_residues_equal=True,opposite_sheet_rejected=True,source_recipe_NS_exact=True,input=pin(cur/f'retained-target-{n}-actual-output-v1.json')))
    print('independent target',n,'PASS',time.time()-start,flush=True)
# Exact shared complex place via original relative tower; isolate all conjugates.
K0=CyclotomicField(12,'z12'); Z=PolynomialRing(K0,'G'); G=Z.gen()
L=K0.extension(sage_eval(base['g_factor'],locals={'G':G,'z12':K0.gen()}),'G')
Ka=L.absolute_field('k'); toL,_=Ka.structure(); assert list(Ka.polynomial())==list(Kb.polynomial())
gplace=QQbar.polynomial_root(Q(anti[48]['field']['g_polynomial'].replace('w','x')),CIF(RIF('-2.236','-2.235'),RIF('-0.170','-0.169')))
zplace=QQbar.zeta(12)
# Exact polynomial membership plus certified disjoint enclosures at the fixed place.
# Direct QQbar compositum normalization was stopped as an unnecessary expensive route.
C=ComplexBallField(1024)
def emb0(a): return sum(C(q)*C(zplace)**i for i,q in enumerate(a.list()))
kplace=sum(emb0(a)*C(gplace)**i for i,a in enumerate(toL(Ka.gen()).list()))
roots=Q(anti[0]['field']['g_polynomial'].replace('w','x')).roots(QQbar,multiplicities=False)
roots.sort(key=lambda a:(a.real(),a.imag()))
place_rows=[]
for row in common['linear_roots']:
    a=sage_eval(row['exact'],locals={'k':Kb.gen()})
    value=sum(C(q)*kplace**i for i,q in enumerate(a.list()))
    assert Q(anti[0]['field']['g_polynomial'].replace('w','x'))(a)==0
    overlaps=[j for j,root in enumerate(roots) if (value-C(root)).contains_zero()]
    assert overlaps==[row['root_index']]
    place_rows.append(dict(index=row['root_index'],exact_polynomial_identity=True,unique_certified_complex_ball_match=True,precision_bits=1024))
print('exact shared place PASS',time.time()-start,flush=True)
# Independent lattice kernel and saturation, with no appeal to stored relation rank.
data=read(cur/'catalog-Chow-data-v2.json'); A=matrix(ZZ,[g['NS_coordinates'] for g in gs]); right=matrix(ZZ,catalog['basis_to_actual_generators'])
assert right*A==identity_matrix(ZZ,18)
CG=matrix(ZZ,data['generator_Hodge40']); H=matrix(QQ,data['Hodge40_basis_integral134'])
assert CG.rank()==40 and H.rank()==40
kernel=CG.left_kernel(); assert kernel.rank()==312
stored=matrix(ZZ,data['divisor_relations']); assert stored.row_module()==A.left_kernel()
rels=[]
for v in stored:
    for j in (0,1):
        row=zero_vector(ZZ,352)
        for i in range(174): row[2*i+j]=v[i]
        rels.append(row)
assert matrix(ZZ,rels).row_module()==kernel
assert CG.matrix_from_rows_and_columns([350,351],[38,39]).det()==1
relation=zero_vector(ZZ,174)
for i,c in [(0,1),(6,1),(1,-1),(7,-1)]:relation[i]=c
assert relation*A==0
out=dict(schema='Theory410IndependentConicChowReview-v1',status='PASS',automatic_promotions=0,targets=target_rows,complex_places=place_rows,full_four_variable_socle_normalization=True,Chow=dict(catalog_generators=352,class_rank=40,relation_rank=312,kernel_equals_two_divisor_relation_copies=True,saturation='Kernel of map of free integer groups; equality reconstructed exactly',transverse_determinant=1,principal_four_conic_NS_relation=True),elapsed_seconds=time.time()-start)
(D/'conic-chow-independent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS conic and Chow independent review',flush=True)
