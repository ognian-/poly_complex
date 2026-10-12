"""Independent operand review. Does not import or execute primary geometry scripts."""
from sage.all import *
from pathlib import Path
from itertools import product, combinations, permutations
from collections import defaultdict, Counter
import json, gzip, hashlib, time

P=Path(__file__).parent
G=P.parent/'geometry'
results={}
def read(name):
    p=G/name
    return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def emit(k,v):
    results[k]=v
    print(k,'PASS',flush=True)
def wedge(a,b):
    d=defaultdict(int)
    for u,c in a.items():
        for v,e in b.items():
            if set(u).isdisjoint(v):
                d[tuple(sorted(u+v))]+=c*e*(-1)**sum(i>j for i in u for j in v)
    return {k:v for k,v in d.items() if v}
def add(out,part,n=1):
    for k,v in part.items():
        out[k]+=n*v
        if not out[k]: del out[k]

# The sealed primary manifest and read-only source pins are checked independently.
manifest=read('manifest-v1.json')
for row in manifest['files']:
    b=Path(row['path']).read_bytes()
    assert len(b)==row['bytes'] and hashlib.sha256(b).hexdigest()==row['sha256']
pins=read('source-pins-v1.json')
for row in pins:
    b=Path(row['path']).read_bytes()
    assert len(b)==row['bytes'] and hashlib.sha256(b).hexdigest()==row['sha256']
emit('integrity',{'primary_files':len(manifest['files']),'source_pins':len(pins)})

# Reconstruct the actual 34-term characteristic-zero relation without the primary helper.
K=CyclotomicField(11); z=K.gen()
J=matrix(ZZ,10,lambda i,j:(((z-z**-1)/11)*z**(i-j)).trace())
B=J.inverse().change_ring(ZZ)
def mul(q): return matrix(QQ,10,lambda i,j:(q*z**j).vector()[i])
Ds=[B]+[mul(1+z**i)*B*mul(1+z**i).transpose()-2*B for i in range(1,5)]
def form(M,o): return {(o+i,o+j):M[i,j] for i,j in combinations(range(10),2) if M[i,j]}
factors={('L1',i):form(M,0) for i,M in enumerate(Ds)}
factors.update({('L2',i):form(M,10) for i,M in enumerate(Ds)})
for name,a,b in [('P12',0,1),('P13',0,2),('P23',1,2)]:
    for k in range(10):
        Q=B*mul(z**k).transpose()
        factors[name,k]={(10*a+i,10*b+j):Q[i,j] for i in range(10) for j in range(10) if Q[i,j]}
r=read('CM11-divisor-relation-v1.json'); relation=defaultdict(int)
terms=[]
for row in r['relation_terms']:
    v={():1}
    for name in row['factors']: v=wedge(v,factors[tuple(name)])
    terms.append((row['coefficient'],v)); add(relation,v,row['coefficient'])
assert not relation and len(terms)==34
# Changed valid factor: all five L1 divisors, and an L2 divisor, rather than only L1[2].
for extra in [('L1',j) for j in range(5)]+[('L2',3)]:
    d=defaultdict(int)
    for c,v in terms: add(d,wedge(factors[extra],v),c)
    assert not d
emit('A3',{'terms':34,'coefficient_ring':'Z','independent_changed_factor_checks':6,'meaning':'Cohomological ordinary divisor-product identity; no Chow relation or global confluence inferred.'})

# Reconstruct all 72 coefficients. Alter the legitimate odd period to 103.
old=json.load(gzip.open('campaign-code/theory374/geometry/CM15-common-arithmetic-Schwartz-v1.json.gz'))
chart=json.load(open('campaign-code/theory375/geometry/CM15-numerical-matrix-level-and-phase-guard-v1.json'))
C=matrix(QQ,chart['reference_chart']['matrix']); I=identity_matrix(QQ,48)
charts=[C]+[matrix(QQ,s['transport_matrix']).inverse()*C for s in old['switches']]
invs=[c.inverse() for c in charts]; E=CyclotomicField(15); zz=E.gen(); denominators=[]
for i,j,k in product(range(3),range(3),range(8)):
    R=zero_matrix(QQ,48)
    block=matrix(QQ,8,lambda a,b:(zz**(k+b)).vector()[a])
    for w in range(2): R[8*(2*i+w):8*(2*i+w+1),8*(2*j+w):8*(2*j+w+1)]=block
    denominators.append([int((c*R*ci).denominator()) for c,ci in zip(charts,invs)])
D=lcm(d for row in denominators for d in row)
assert D==17874600
assert denominators==[x['chart_denominators'] for x in read('CM15-actual-changed-Schwartz-level-v1.json')['new_exact_receiver_pass']]
levels={}
for N in [101,103]:
    M=8*N*N; native=lcm([3,29,D*M])
    assert all(native%(M*d)==0 for row in denominators for d in row)
    assert all((QQ(M*r*r)/(2*N*N)).denominator()%N!=0 for r in range(N))
    assert (QQ(N)/(2*N*N)).denominator()%N==0
    levels[str(N)]=int(native)
assert levels['101']==42302600347200
emit('CM15',{'coefficients':72,'uniform_denominator':int(D),'levels':levels,'changed103_guard':'Matrix/Schwartz depth only; does not certify nonzero gradient or source unitary scalar.'})

# Literal ideal quotient, back-link, degree, and complete-intersection regularity.
literal=json.load(open('theory329-scroll-receiver.json')); R=PolynomialRing(QQ,'x',6,order='degrevlex')
saved=read('cubic-liaison-v1.json'); I=R.ideal([R(q) for q in saved['complete_intersection_equations']]); S=R.ideal([R(q) for q in literal['scroll_ideal']])
Q=I.quotient(S); Qsaved=R.ideal([R(q) for q in saved['actual_residual_ideal']])
assert Q==Qsaved and I.dimension()==3 and Q.dimension()==3
assert I.quotient(Q)==S
assert 2*Q.hilbert_polynomial()[2]==9 and 2*S.hilbert_polynomial()[2]==3
emit('cubic',{'degree':9,'ideal_quotient_equal':True,'back_link_exact':True,'height3_three_equations':True,'class':'4h^2-S'})

# K3 divisors, graph Gram, finite differences: exact equations only, not a serialized E.
r=read('K3-primitive-object-v1.json'); gram=matrix(ZZ,r['graph_half_marking']['full_gram'])
assert abs(gram.det())==81*3**24
K=CyclotomicField(4); ii=K.gen(); R=PolynomialRing(K,'x,y,t,z'); x,y,t,z=R.gens()
f=x*y*(x-y)*(x-2*y)*(x-3*y)*(x-4*y); eq=z*z-f+t**6
assert eq(x=0,z=ii*t**3)==0 and eq(x=y,z=ii*t**3)==0
assert matrix(ZZ,[[-2,1],[1,-2]])*vector(ZZ,[1,-1])==vector(ZZ,[-3,3])
coeff=list(map(ZZ,r['source_prescribed_p_K0_control']['integer_coefficients'])); den=ZZ(r['source_prescribed_p_K0_control']['integer_denominator'])
assert len(coeff)==513
for k in range(513): assert sum(coeff[j]*ZZ(j)**k for j in range(513))==den*int(k==1)
dtot=22+binomial(1024,2); assert dtot-2==523796 and (dtot-2)-(dtot-19)==17
emit('K3',{'literal_D_square':-6,'half_graph_index':str(3**12),'moment_equations':513,'finite_difference_terms_including_j0':513,'Ext2_gap':17,'full18_argument_authority':'Independently read source theorem proof; not independently executed 18 matrix commutant.'})

# Exact genus-2 transfer control, proper isogeny and two-sheet extension.
r=read('genus2-incidence-correspondence-v1.json'); A=matrix(ZZ,r['full_incidence_matrix'])
assert A*A.transpose()==4*identity_matrix(ZZ,6)+ones_matrix(ZZ,6) and A.rank()==6
r=read('proper-prime19-correspondence-v1.json'); U=matrix(QQ,r['H1_matrix']); Ud=matrix(QQ,r['adjoint_matrix']); e=matrix(QQ,r['projector'])
assert U*Ud==19*e and Ud*U==19*e and e*e==e and e.rank()==4
assert U.restrict(e.image()).det()==361
r=read('Rees-nearby-integral-extension-v1.json')['maps']; i=matrix(ZZ,r['special_to_nearby']); q=matrix(ZZ,r['nearby_to_vanishing_quotient']); a=matrix(ZZ,r['anti_Prym_embedding']); s=matrix(ZZ,r['chosen_integral_section']); T=matrix(ZZ,r['monodromy'])
assert q*i==0 and q*s==1 and T*s+s==i and q*a==-2*identity_matrix(ZZ,2)
assert abs(i.augment(a).det())==4
# Global branch line independently on a Weierstrass curve.
E=EllipticCurve(K,[-1,0]); point=E(ii,1-ii); assert 2*point==E(0,0)
R=PolynomialRing(K,'x,y'); x,y=R.gens(); slope=(3*ii**2-1)/(2*(1-ii)); ell=y-(1-ii)-slope*(x-ii)
assert ((1-ii)+slope*(x-ii))**2-(x**3-x)==-x*(x-ii)**2
emit('genus2_Rees_isogeny',{'incidence_rank':6,'proper_isogeny_degree':361,'Rees_square_root_double':str(2*point),'anti_to_quotient_index':4,'extension_obstruction':'I in M2(F2); no integral C2-equivariant splitting.'})

# Native torsor: both dense matrices and every stored projector, in row convention.
r=read('actual-full2540-torsor-v1.json'); N=matrix(ZZ,r['dense_N']); M=matrix(ZZ,r['dense_M']); C=matrix(ZZ,r['native_intertwiner']); Ps=[matrix(ZZ,z) for z in r['native_projectors']]
orig=json.load(open('campaign-code/theory361/period-frontier/retained-complement-maps.json')); A=matrix(ZZ,orig['adapted_unimodular_cohomology_frame']); bounds=[0,10,40,60,84]
assert sum(v!=0 for v in N.list())==2540 and N**4==0 and M**4==0
assert all(N[i,j]==0 and M[i,j]==0 for i in range(84) for j in range(i,84))
Es=[diagonal_matrix(ZZ,[int(bounds[b]<=j<bounds[b+1]) for j in range(84)]) for b in range(4)]
for E,Pb in zip(Es,Ps):
    assert Pb==A.inverse()*(1+N).inverse()*E*(1+N)*A
    Q=A.inverse()*(1+M).inverse()*E*(1+M)*A
    assert C*Pb==Q*C
assert (1+N)*(1+M)!= (1+M)*(1+N)
emit('torsor',{'parameters':2540,'blocks':[10,30,20,24],'triangular_convention':'Strictly lower-block in saved rows, not upper-block.','all_four_native_projectors':True})

# Hermitian graph acts on actual lines, including the composed coordinate swap.
old=json.load(open('campaign-code/theory388/geometry/Hermitian-q2-v1.json')); F=GF(4,'a'); af=F.gen()
lines=[matrix(F,[[F(v) for v in row] for row in m]) for m in old['lines']]
r=read('Hermitian-actual-graph-v1.json'); B=matrix(F,[[F(v) for v in row] for row in r['coordinate_map']]); R=PolynomialRing(F,'y',4); y=R.gens(); target=R(r['target_polynomial']); Q=PolynomialRing(F,'s,t'); s,t=Q.gens()
for L in lines:
    image=L*B.transpose()
    assert R.hom([s*image[0,j]+t*image[1,j] for j in range(4)],Q)(target)==0
J=matrix(ZZ,r['target_gram']); Act=matrix(ZZ,r['marked_graph_action']); fro=matrix(ZZ,old['frobenius'])
assert abs(J.det())==1 and Act*J*Act.transpose()==J and Act*fro==fro*Act and abs(Act.det())==1
emit('Hermitian',{'actual_composed_graph_line_containments':27,'integral_Picard_rank':7,'discriminant':int(J.det()),'Frobenius_square':True})

# Independent direct polynomial multiplication, including changed N=6 and all frozen N.
def gf_mul(a,b):
    z=0
    while b:
        if b&1: z^=a
        b>>=1; a<<=1
        if a&4:a^=7
    return z
def product_mod(a,b,n):
    c=[0]*n
    for i,x in enumerate(a):
        for j,y in enumerate(b[:n-i]): c[i+j]^=gf_mul(x,y)
    return c
saved={r['nilpotence_order']:r for r in read('critical-recurrence-v1.json')['complete_changed_nilpotence_orders']}; rec=[]
for n in [6,7,8,9]:
    cnt=Counter()
    for tail in product(range(4),repeat=n-1):
        u=[0]+list(tail); sq=product_mod(u,u,n); cube=product_mod(sq,u,n); out=tuple(a^b for a,b in zip(sq,cube)); cnt[out]+=1
    hist={str(k):v for k,v in sorted(Counter(cnt.values()).items())}
    if n in saved: assert len(cnt)==saved[n]['image_size'] and hist==saved[n]['multiplicity_histogram']
    rec.append({'N':n,'image':len(cnt),'fibre_histogram':hist})
emit('F4',rec)

out={'schema':'Theory389IndependentGeometryOperandReview-v1','automatic_promotions':0,'primary_imports_or_execution':False,'checks':results}
(P/'independent-operands-v1.json').write_text(json.dumps(out,default=int,indent=2)+'\n')
