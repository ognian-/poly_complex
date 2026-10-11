"""Independent reviewer reconstruction; never execute author writing scripts."""
from sage.all import *
import pathlib, json, hashlib, itertools, datetime

HERE = pathlib.Path(__file__).resolve().parent
ROOT = HERE.parents[2]
AUTHOR = HERE.parent / 'geometry'
def read(path):
    return json.loads(pathlib.Path(path).read_bytes())
def pin(path):
    p = pathlib.Path(path); b = p.read_bytes()
    return dict(path=str(p), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())
def mat(rows): return matrix(ZZ, [[ZZ(x) for x in row] for row in rows])
def serial(M): return [[str(x) for x in row] for row in M.rows()]

seal = read(AUTHOR/'seal-v2.json')
seal_checks = []
for rec in seal['all_files']:
    actual = pin(ROOT/rec['path'])
    assert actual['sha256'] == rec['sha256'] and actual['bytes'] == rec['bytes']
    seal_checks.append(rec['path'])
assert pin(AUTHOR/'advisory-v1.json')['sha256'] == '0cf366856c7d1b86f29aaa1d813d4089aa4fbda0d9a160463fd8a95040d66064'
assert pin(AUTHOR/'seal-v2.json')['sha256'] == 'f9d6eab90422f29ec016b6e256baba9877fabdcd59418d72cf1b40e26752af9f'

# Reconstruct the defining constraints independently of the saved matrix.
r15=read(AUTHOR/'CM15-integral-Lie-bracket-saturation-v1.json')
E=CyclotomicField(15); z=E.gen(); H=diagonal_matrix(E,[2,2,3-2*(z+z**-1)])
def decode(v):
    return matrix(E,3,3,[E(list(v[j:j+8])) for j in range(0,72,8)])
def encode(X): return vector(QQ, sum([a.list() for a in X.list()],[]))
def star(X): return X.transpose().apply_map(lambda a:a.conjugate())
constraint_cols=[]
for i in range(72):
    v=vector(ZZ,72);v[i]=1;X=decode(v)
    constraint_cols.append(list(encode(star(X)*H+H*X))+X.trace().list())
A=matrix(ZZ,constraint_cols).transpose()
assert A == mat(r15['constraint_matrix'])
L=mat(r15['saturated_Lie_basis']);B=mat(r15['bracket_matrix']);R=mat(r15['bracket_saturation_certificate'])
assert A*L==0 and L.rank()==32 and A.rank()==40
D,U,V=L.smith_form()
assert [D[i,i] for i in range(32)] == [1]*32
J=V*matrix(ZZ,32,72,lambda i,j:1 if i==j else 0)*U
assert J*L==identity_matrix(ZZ,32)
assert L.column_module() == A.right_kernel()
Xs=[decode(L.column(i)) for i in range(32)]
for col,(i,j) in enumerate(itertools.combinations(range(32),2)):
    bracket=encode(Xs[i]*Xs[j]-Xs[j]*Xs[i])
    assert L*B.column(col)==bracket and J*bracket==B.column(col)
assert B*R==10*identity_matrix(ZZ,32)
DB=B.smith_form()[0]
assert [abs(DB[i,i]) for i in range(32)] == [1]*28+[2]*3+[10]
# Hostile: the integral bracket is not onto at 2 or 5, despite rational rank32.
mod_ranks={str(p):int(B.change_ring(GF(p)).rank()) for p in [2,3,5,31]}
assert mod_ranks == {'2':28,'3':32,'5':31,'31':32}
N=ZZ(r15['old_OE_matrix_level']);depths=[]
for p in [2,3,5,31]:
    c=ZZ(10).valuation(p); n=max(N.valuation(p),c+4)
    m=2*n+c+2
    depths.append(dict(p=p,c=int(c),n=int(n),m=int(m),contraction_exponent=int(n-2-c)))
assert [d['m'] for d in depths]==[23,10,15,10]

# Independent cyclotomic multiplication, mixed-sign and Fermat enumeration.
r19=read(AUTHOR/'CM19-one-seed-cyclic-producer-reduction-v1.json')
E19=CyclotomicField(19); q=E19.gen(); eta=q+q**7+q**11
K=NumberField(eta.minpoly(),'e'); e=K.gen(); a=e**3
M=matrix(ZZ,18,18,lambda i,j:(eta*q**j).list()[i])
assert M==mat(r19['eta_power_basis_integral_endomorphism_matrix'])
assert M.det()==343
smith=M.smith_form()[0]
assert [abs(smith[i,i]) for i in range(18)]==[1]*15+[7]*3
assert M.change_ring(GF(2)).multiplicative_order()==63
assert (eta*eta.conjugate()).minpoly().list()==[-7,15,-8,1]
P=matrix(QQ,6,6,lambda i,j:(a**j).list()[i]);assert P.det()==-391363
assert a.minpoly().degree()==6 and a.minpoly().list()==[343,-946,1457,-740,257,-29,1]
assert P==matrix(QQ,r19['Krylov_change_of_basis'])
assert P*matrix(QQ,r19['Krylov_inverse'])==identity_matrix(QQ,6)
for ex in r19['exact_seed_examples']:
    seed=K([QQ(x) for x in ex['seed_K_coordinates']])
    orbit=matrix(QQ,6,6,lambda i,j:(seed*a**j).list()[i])
    assert orbit.det()==seed.norm()*P.det()
    for r,coeffs in enumerate(ex['three_target_coefficients']):
        assert sum(QQ(c)*seed*a**j for j,c in enumerate(coeffs))==e**r
phi=set([1,2,4,5,7,8,9,13,16])
labels=[pow(2,i,19) for i in range(18)]
sign=lambda k: 1 if k in phi else -1
chi=lambda k: kronecker(k,19)
cross2=[];mixed=[]
for ell in [1,2]:
    for b in range(1,19):
        if all(chi(ell*g)+sign((b*g)%19)==0 for g in range(1,19)):
            cross2.append((ell,b))
    for triple in itertools.combinations(range(1,19),3):
        if all(chi(ell*g)+sum(sign((b*g)%19) for b in triple)==0 for g in range(1,19)):
            mixed.append((ell,list(triple)))
assert cross2==[] and len(mixed)==6
types={}
for aa,bb in itertools.product(range(1,19),repeat=2):
    cc=(-aa-bb)%19
    if cc:
        ty=tuple(g for g in range(1,19) if sum((g*v)%19 for v in [aa,bb,cc])==19)
        assert len(ty)==9
        types.setdefault(ty,[]).append([aa,bb,cc])
assert len(types)==60 and sum(map(len,types.values()))==306
assert not any(tuple(sorted((g*v)%19 for v in phi)) in types for g in range(1,19))
# A actual member of the tested Fermat family ensures the exclusion is not vacuous.
fermat_control=tuple(g for g in range(1,19) if g+g+(17*g)%19==19)
assert fermat_control in types
Q=PolynomialRing(QQ,'u');u=Q.gen()
qC=(u-1)*(u-4)/(-2)
qB=prod((u-2**i)/(8-2**i) for i in range(19) if i!=3)
assert [qC(2**i) for i in range(3)]==[0,1,0]
assert [qB(2**i) for i in range(19)]==[0,0,0,1]+[0]*15
out=dict(schema='Theory376GeometryIndependentExactReview-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
  author_seal=pin(AUTHOR/'seal-v2.json'),sealed_files_verified=len(seal_checks),author_active_log_v1_qualification=seal['qualification'],
  independent_constraint_rank=int(A.rank()),Lie_rank=int(L.rank()),saturated_basis_Smith=[1]*32,
  saturated_coordinate_left_inverse=serial(J),left_inverse_identity='J L = I32 over Z; coefficient valuations cannot worsen in Lie coordinates',
  bracket_columns_checked=496,bracket_Smith=[1]*28+[2]*3+[10],bracket_identity='BR=10I32',hostile_bracket_mod_ranks=mod_ranks,local_depths=depths,
  eta_minpoly=str(eta.minpoly()),eta3_minpoly=str(a.minpoly()),eta_degree=int(M.det()),kernel_Smith=[1]*15+[7]*3,
  mod2_order=63,Rosati_product_minpoly=str((eta*eta.conjugate()).minpoly()),K_cyclic_determinant=str(P.det()),
  seed_examples_checked=len(r19['exact_seed_examples']),mixed_H4_sign_supports=mixed,cross_divisor_supports=cross2,
  Fermat_triples=306,Fermat_types=60,Fermat_positive_control=list(fermat_control),Fermat_actual_type_matches=0,
  actual_seed_supplied=False,actual_global_Weil_level=False,automatic_promotions=0,full_parent_closed=False,formal_proof=False)
dest=HERE/'exact-checks-v1.json';assert not dest.exists();dest.write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['schema','sealed_files_verified','Lie_rank','bracket_columns_checked','hostile_bracket_mod_ranks','local_depths','eta_degree','K_cyclic_determinant','Fermat_triples','Fermat_types']}))
