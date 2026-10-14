from sage.all import *
from pathlib import Path
import json, hashlib
D=Path(__file__).parent
cp='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
cat=json.load(open(cp)); N=matrix(QQ,cat['primitive_NS_original22'])
h=vector(QQ,[0]*20+[1,1]); hn=N.solve_left(h)
assert all(x in ZZ for x in hn)
G=matrix(ZZ,cat['primitive_NS_Gram']); old=cat['generators']
K=CyclotomicField(12); z12=K.gen(); ii=z12**3; zz=z12**4
S=PolynomialRing(K,'c'); c0=S.gen(); Lr=K.extension(c0**3-3,'c')
L=Lr.absolute_field('a'); to_rel,from_rel=L.structure()
c=from_rel(Lr.gen());ii=from_rel(Lr(ii));zz=from_rel(Lr(zz))
R=PolynomialRing(L,['t','u','z']);t,u,z=R.gens()
P=t*z*(t*t-z*z)*(t*t-4*z*z)
new=[]; residuals=[]
for j in range(6):
    a=(-1 if j<3 else -c/3)*zz**(j%3)
    q=a*u*u-t*z
    b=(ii/a)*u*(t*t-2*z*z) if j<3 else (ii/(3*a))*u*(t*t+2*z*z)
    sextic=b*b+u**6-P
    rem=sextic.reduce([q]); assert rem==0
    div=sextic//q; assert div*q==sextic
    # q is a smooth conic: t,z partials force t=z=0, then u=0.
    assert a!=0
    # B is nonzero in the conic function field; hence the two lifts are
    # distinct, and V+B is a unit at the generic point of V-B (and conversely).
    assert b.reduce([q])!=0
    plus=vector(ZZ,old[96+j]['NS_coordinates']);minus=2*hn-plus
    assert minus*G*minus==-2 and minus*G*hn==2
    matches=[i for i,row in enumerate(old) if vector(QQ,row['NS_coordinates'])==minus]
    assert not matches
    new.append(dict(id='opposite-tauplus-conic-'+str(j),old_catalog_index=96+j,
        new_catalog_index=174+j,ideal_generators=[str(q),'V+('+str(b)+')'],
        opposite_of=old[96+j]['id'],NS_coordinates=list(map(int,minus)),
        original22=list(map(str,minus*N)),multiplicity=1,smooth=True,prime_saturated=True,
        section_divisor='div('+str(q)+')=C_'+str(96+j)+'+C_'+str(174+j)))
    residuals.append(dict(index=96+j,residual_quartic=str(div),
        factor_degrees=[int(f.total_degree()) for f,e in div.factor()],
        factor_multiplicities=[int(e) for f,e in div.factor()]))
ids=list(range(24,36))+list(range(48,60))+list(range(102,114))+list(range(96,102))+list(range(174,180))
olddata=json.load(open('campaign-code/theory412/root/marking/norm-branch-principal-data-v1.json'))
classes=[vector(ZZ,old[i]['NS_coordinates']) if i<174 else vector(ZZ,new[i-174]['NS_coordinates']) for i in ids]
A=matrix(ZZ,classes)
divisors=[vector(ZZ,list(row)+[0]*12) for row in olddata['function_divisors']]
weights=list(olddata['homogeneous_weights']);functions=list(olddata['generator_functions'])
for j in range(6):
    v=vector(ZZ,48);v[36+j]=v[42+j]=1;divisors.append(v);weights.append(2)
    functions.append(dict(kind='tau_quadratic',catalog_index=96+j,formula=new[j]['ideal_generators'][0]))
V=matrix(ZZ,divisors); E=matrix(ZZ,[weights]).right_kernel().basis_matrix()
M=E*V; full=A.left_kernel(); generated=M.row_module()
assert generated.is_submodule(full)
H,U=M.hermite_form(transformation=True,include_zero_rows=True)
rank=generated.rank(); H=H[:rank,:]; exponents=(U*E)[:rank,:]
assert exponents*V==H and exponents*vector(ZZ,weights)==0
out=dict(schema='Theory413OppositeTauSheets-v1',status='PASS',automatic_promotions=0,
    receiver='original a=2 K3, weighted coordinates(t,u,z,V), retained common complex place',
    coefficient_field='Q(zeta12,c), zeta12=exp(pi*i/6), c=positive cube root3',
    new_curves=new,old_catalog_count=174,extended_catalog_count=180,
    hyperplane_NS_coordinates=list(map(int,hn)),
    extended_function_catalog_indices=ids,actual_NS_rank=int(A.rank()),
    full_relation_rank=int(full.rank()),explicit_principal_rank=int(rank),
    unresolved_relation_rank=int(full.rank()-rank),relation_basis=[list(map(int,r)) for r in H],
    relation_function_exponents=[list(map(int,r)) for r in exponents],
    generator_functions=functions,homogeneous_weights=weights,
    function_divisors=[list(map(int,r))for r in V],residual_quartic_probe=residuals,
    limits=['Six new opposite-sheet conics and their six quadratic section identities only.',
        'Do not infer that every relation on the48divisor extension has a function.',
        'Residual quartics need independent component/class analysis before catalog inclusion.',
        'No general codimension2 Chow relation or family descent.'],native_composable=False)
b=Path(cp).read_bytes();out['source_pin']=dict(path=cp,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
(D/'opposite-tau-sheets-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','extended_catalog_count','actual_NS_rank','full_relation_rank','explicit_principal_rank','unresolved_relation_rank']}))
