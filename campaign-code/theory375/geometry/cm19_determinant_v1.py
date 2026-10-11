"""New determinant/Tate/elliptic reduction, exact ordered exterior guards."""
from sage.all import *
import itertools,json,hashlib,pathlib,datetime
P=pathlib.Path(__file__).resolve().parent
def canon(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(n,x):p=P/n;assert not p.exists(),p;p.write_bytes(canon(x)+b'\n')
assert (P/'before-constructor-seal-v1.json').is_file()
E=CyclotomicField(19);z=E.gen();labels=[int(pow(2,i,19))for i in range(18)];phi={1,2,4,5,7,8,9,13,16};sigma=E.hom([z**2],E)
eta=z+z**7+z**11;mp=eta.minpoly();K=NumberField(mp,'eta');ke=K.hom([eta],E)
cosets=[tuple((j+6*k)%18 for k in range(3))for j in range(6)]
types=[(sum(labels[i]in phi for i in s),sum(labels[i]not in phi for i in s))for s in cosets]
assert types==[(2,1),(1,2)]*3
twisted=[(a-1,b-1)for a,b in types];assert twisted==[(1,0),(0,1)]*3
type_stabilizers=[s for s in range(6)if all(twisted[(j+s)%6]==twisted[j]for j in range(6))];assert type_stabilizers==[0,2,4]
# Classical quadratic Gauss sum is reconstructed in the actual cyclotomic field.
leg=lambda a:int(kronecker(a,19));g=sum(leg(a)*z**a for a in range(1,19));assert g*g==-19;assert sigma(g)==-g
assert E.hom([z**pow(2,2,19)],E)(g)==g
# The fixed quadratic field is concrete, not inferred solely from a group.
kg=ke.preimage(g);assert kg*kg==-19
tau=(1+kg)/2;assert tau*tau-tau+5==0
# K as quadratic-field vector space has explicit basis 1,eta,eta^2.
base=[K(1),K.gen(),K.gen()**2]
Qmap=matrix(QQ,6,6,lambda r,c:(base[c//2]*(K(1)if c%2==0 else kg)).list()[r]);assert Qmap.det()!=0
def wedge_sign(seq):return (-1)**sum(seq[i]>seq[j]for i in range(len(seq))for j in range(i+1,len(seq)))
def shifted(seq,k):
 a=[(i+k)%18 for i in seq];return tuple(sorted(a)),int(wedge_sign(a))
ordered=[]
for j,s in enumerate(cosets):
 for k in range(18):
  ss,sg=shifted(s,k);assert ss==cosets[(j+k)%6];assert sg==1
for i,j in itertools.combinations(range(6),2):
 seq=cosets[i]+cosets[j];support=tuple(sorted(seq));sign=int(wedge_sign(seq));a,b=types[i];c,d=types[j]
 ordinary=set((x+9)%18 for x in support)==set(support)
 row=dict(norm_pair=[i,j],Hodge_type=[a+c,b+d],support_indices=list(support),support_residues=[labels[x]for x in support],ordered_map_sign=sign,opposite_pair_ordinary=ordinary)
 ordered.append(row)
balanced=[r for r in ordered if r['Hodge_type']==[3,3]];exceptional=[r for r in balanced if not r['opposite_pair_ordinary']];ordinary=[r for r in balanced if r['opposite_pair_ordinary']]
assert len(balanced)==9 and len(exceptional)==6 and len(ordinary)==3
# Full scalar-conjugate balance, stronger than one complex Hodge type.
for r in balanced:
 s=r['support_indices']
 for k in range(18):assert sum(labels[(i+k)%18]in phi for i in s)==3
old=json.loads(pathlib.Path('campaign-code/theory374/geometry/primitive-CM19-polarization-Hodge-supports-v1.json').read_bytes())
oldexceptional={frozenset(s)for s in old['H4_H6_supports']['6']['exceptional_supports']}
assert {frozenset(r['support_residues'])for r in exceptional}==oldexceptional
# Rational descent and every exterior-map equivariance sign.
embedding=matrix(E,6,6,lambda j,l:sigma**j(eta)**l) if False else matrix(E,6,6,lambda j,l:E.hom([z**pow(2,j,19)],E)(eta)**l)
assert embedding.det()!=0
equiv=[]
for r in ordered:
 i,j=r['norm_pair'];ii,jj=(i+1)%6,(j+1)%6;pairsg=1 if ii<jj else -1;target=next(q for q in ordered if q['norm_pair']==sorted([ii,jj]));s,sg=shifted(r['support_indices'],1)
 assert list(s)==target['support_indices'];assert r['ordered_map_sign']*sg==pairsg*target['ordered_map_sign'];equiv.append(dict(pair=[i,j],shifted_pair=sorted([ii,jj]),norm_exterior_sign=pairsg,ambient_shift_sign=sg,checked=True))
# Six explicit descended determinant vectors in the physical power basis of E.
def eigenvector(a):
 # 1/19 sum_{r=0}^{18} scalar z^{-ar} tensor polynomial z^r.
 return vector(E,[sum((z**((-a*r)%19))*E(1 if r==i else -1 if r==18 else 0)for r in range(19))/19 for i in range(18)])
ev=[eigenvector(a)for a in labels]
mult=matrix(QQ,18,18,lambda i,j:(z**(j+1)).list()[i])
for a,v in zip(labels,ev):assert mult.change_ring(E)*v==z**a*v
triples=list(itertools.combinations(range(18),3));detvec=[]
for c in cosets:detvec.append(vector(E,[matrix(E,[[ev[j][i]for j in c]for i in tr]).det()for tr in triples]))
desc=[]
for l in range(6):
 v=sum((embedding[j,l]*detvec[j]for j in range(6)),vector(E,[0]*len(triples)));assert all(x in QQ for x in v);desc.append(vector(QQ,v))
R=matrix(QQ,desc);assert R.rank()==6
# Elliptic algebraic model and singular-modulus check, not a B-correspondence.
C=EllipticCurve(QQ,[0,0,0,-152,722]);h=hilbert_class_polynomial(-19);assert h(C.j_invariant())==0;assert C.j_invariant()==-884736;assert C.discriminant()==-2**6*19**3
# Nine concrete graph/coordinate divisor classes on C^3 under product polarization.
L=QuadraticField(-19,'s');s=L.gen();tt=(1+s)/2;herm=[];names=[]
for i in range(3):
 H=matrix(L,3);H[i,i]=1;herm.append(H);names.append(f'coordinate-point-{i}')
for i,j in itertools.combinations(range(3),2):
 for a,n in [(L(1),'identity'),(tt,'tau')]:
  v=vector(L,3);v[i]=1;v[j]=-a;H=matrix(L,3,3,lambda r,c:v[r].conjugate()*v[c]);herm.append(H);names.append(f'kernel-pr{i}-a-pr{j}-{n}')
def hcoords(H):
 return [QQ(H[i,i])for i in range(3)]+sum(([QQ(H[i,j][0]),QQ(H[i,j][1])]for i,j in itertools.combinations(range(3),2)),[])
HM=matrix(QQ,[hcoords(H)for H in herm]);assert HM.rank()==9
write('CM19-determinant-elliptic-reduction-v1.json',dict(schema='Theory375CM19DeterminantEllipticReduction-v1',source_freeze=pin(P/'before-constructor-seal-v1.json'),baseline_input=pin('campaign-code/theory374/geometry/primitive-CM19-polarization-Hodge-supports-v1.json'),utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),E_degree=18,K_degree=6,determinant_K_rank=1,determinant_Q_rank=6,determinant_H3_embedding_rank=6,types=types,Tate1_types=twisted,original_B_type_stabilizer=old['translation_stabilizer'],Tate1_type_stabilizer=type_stabilizers,quadratic_Gauss_sum=str(g),quadratic_K_coordinates=str(kg),quadratic_relation='s^2=-19',quadratic_basis_map=[[str(x)for x in r]for r in Qmap.rows()],quadratic_basis_determinant=str(Qmap.det()),rational_Hodge_isomorphism='D(1) = H^1(C,Q) tensor_Q Q^3, via K as Q(sqrt(-19))-vector space; A=C^3 up to isogeny',ordered_pairs=ordered,balanced_dimension=9,ordinary_dimension=3,exceptional_dimension=6,all18_conjugate_balances=True,full15_exterior_equivariance_checks=equiv,rational_determinant_descent=dict(formula='w_l=sum_j sigma^j(eta)^l d_j; d_j=e_j wedge e_(j+6) wedge e_(j+12)',power_basis='1,z,...,z^17; all816 ordered triples',triples=[list(t)for t in triples],matrix=[[str(x)for x in r]for r in R.rows()],rank=6,physical_Betti_integer_marking=False),polarization=dict(source_B='Existing actual polarized primitive CM dimension9 B remains operative.',D='D is a rational Hodge substructure of H3(B); polarizable by the H3 polarization, and D(1) by Tate-twisted polarization. Abstract weight1 Riemann realization is allowed; matching a prescribed integral principal polarization is not inferred.',C='C=C/(Z+Z tau), tau=(1+sqrt(-19))/2; standard principal alternating lattice form; algebraic j-model checked via Hilbert class polynomial.',K_action='K embeds Mat3(Q(sqrt(-19))) through multiplication in basis1,eta,eta^2; product principal Rosati need not agree with inherited determinant polarization.'),elliptic_model=dict(equation='y^2=x^3-152x+722',j=str(C.j_invariant()),discriminant=str(C.discriminant()),Hilbert_class_polynomial=str(h),CM_import='Classical complex multiplication and analytic/algebraic equivalence; no explicit tau rational formula on this Weierstrass model supplied.'),C3_divisors=dict(names=names,Hermitian_matrices=[[[str(x)for x in r]for r in H.rows()]for H in herm],rational_coordinate_matrix=[[str(x)for x in r]for r in HM.rows()],rank=9,algebraic_import='Coordinate-point divisors and kernels of actual analytic CM elliptic homomorphisms, algebraic by proper abelian-morphism theorem; no transfer to B inferred.'),missing_proper_producer=dict(source='Three marked copies of C',target='Actual polarized primitive dimension9 B',cycle_degree='Gamma_r in CH^2(C x B)_Q, r=0,1,2',required_map='Gamma_r*: H1(C,Q)(-1) -> H3(B,Q), together giving precisely D with actual ordered marking and K-action.',needed_checks=['Proper cycle equation/support and rational descent/field of definition','Full K-equivariant Betti matrix in declared D basis','Compatibility with ordered exterior embedding and Tate/polarization conventions','Three images independent; finite denominator/integral marking kept separate'],conditional_CH3_formula='For a rational divisor alpha on C_r x C_s, Z_rs=pr_B* (pr_CrCs*alpha . pr_CrB*Gamma_r . pr_CsB*Gamma_s) in CH3(B)_Q; codimension1+2+2-2=3; use the H1 tensor component and ordered signs.'),CH3_B_cycle_produced=False,proper_transfer_produced=False,physical_Betti_marking=False,old_CM15_cubic329_KS_producers_unchanged=True,automatic_promotions=0,nativeports=0,full_parent_closed=False))
print(json.dumps(dict(status='PASS',D_rank=6,D_types=types,Tate1_induced_from='Q(sqrt(-19))',balanced=9,exceptional=6,ordinary=3,rational_H3_embedding_rank=6,C3_NS_divisor_rank=9,CH3_B=False)))
