"""Actual 60-divisor principal functions, including twelve genus-three graphs."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D=Path(__file__).parent
oldpath='campaign-code/theory414/root/marking/tau-norm-functions-output-v1.json'
quarticpath='campaign-code/theory414/root/marking/tau-quartic-smoothness-output-v1.json'
catpath='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
sheetpath='campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json'
old=json.load(open(oldpath));quartics=json.load(open(quarticpath))
cat=json.load(open(catpath));sheets=json.load(open(sheetpath))
ids=old['catalog_indices']+list(range(180,192))
A=matrix(ZZ,old['NS_class_matrix']+[q['NS_coordinates'] for q in quartics['curves']])
G=matrix(ZZ,cat['primitive_NS_Gram']);h=vector(ZZ,sheets['hyperplane_NS_coordinates'])
K=CyclotomicField(12);P=PolynomialRing(K,'r');r=P.gen()
Lr=K.extension(r**3-3,'c');L=Lr.absolute_field('a');_,emb=L.structure()
c=emb(Lr.gen());ii=emb(Lr(K.gen()**3));zz=emb(Lr(K.gen()**4))
R=PolynomialRing(L,['t','u','z','V']);t,u,z,V=R.gens()
surface=V*V+u**6-t*z*(t*t-z*z)*(t*t-4*z*z)
rows=[vector(ZZ,v+[0]*12) for v in old['function_divisors']]
weights=list(old['homogeneous_weights']);functions=list(old['generator_functions']);new=[]
for k,entry in enumerate(quartics['curves']):
    ci=entry['input_conic'];opposite=ci>=174;j=ci-(174 if opposite else 96)
    d=1 if j<3 else 3;alpha=(-1 if j<3 else -c/3)*zz**(j%3)
    q=alpha*u*u-t*z
    B=ii*u*(t*t+(-2 if j<3 else 2)*z*z)/(alpha*d)
    Q=(t*t-z*z)*(t*t-4*z*z)-d*d*alpha*u*u*t*z-d*d*alpha*alpha*u**4
    sign=-1 if opposite else 1;F=V-sign*B
    assert (V*V-B*B-surface)==-q*Q
    assert (surface(V=sign*B)-q*Q)==0
    assert all(e[0]+e[1]+e[2]+3*e[3]==3 for e in F.exponents())
    row=vector(ZZ,60);row[ids.index(ci)]=1;row[48+k]=1
    assert row*A==3*h
    assert A[ids.index(ci)]*G*h+A[48+k]*G*h==6
    alpha_expression=('(-1)' if j<3 else '(-cube_root_3/3)')+'*zeta3^'+str(j%3)
    B_expression='i/('+str(d)+'*('+alpha_expression+'))*u*(t^2'+('-2' if j<3 else '+2')+'*z^2)'
    section=dict(kind='tau_quartic_graph_section',catalog_support=[ci,180+k],
        formula='V'+('+' if opposite else '-')+'('+B_expression+')',
        named_factor='V'+('+' if opposite else '-')+'B_'+str(j),
        alpha_expression=alpha_expression,B_expression=B_expression,
        coefficient_place=dict(symbols=['i','zeta3','cube_root_3'],relations=['i^2+1','zeta3^2+zeta3+1','cube_root_3^3-3'],
            embedding='i positive imaginary; zeta3=exp(2*pi*i/3); cube_root_3 positive real',
            computation_absolute_polynomial=str(L.polynomial()),i_in_absolute=str(ii),zeta3_in_absolute=str(zz),cube_root_3_in_absolute=str(c)),
        literal_B=str(B),literal_conic=str(q),literal_quartic=str(Q),
        homogeneous_weight=3,multiplicities=[1,1],
        completeness='Inherited distinct prime graph curves have total ample H degree6, exhausting a nonzero section of3H; includes infinity.')
    rows.append(row);weights.append(3);functions.append(section);new.append(section)
Vdiv=matrix(ZZ,rows);E=matrix(ZZ,[weights]).right_kernel().basis_matrix();M=E*Vdiv
full=A.left_kernel();generated=M.row_module()
assert generated.is_submodule(full)
assert full.rank()==generated.rank()==42
coords=matrix(ZZ,[full.coordinate_vector(v) for v in generated.basis()])
assert abs(coords.det())==1
HH,U=M.hermite_form(transformation=True,include_zero_rows=True)
H=HH[:42,:];exponents=(U*E)[:42,:]
assert U*M==HH and exponents*Vdiv==H and exponents*vector(ZZ,weights)==0
pivots=list(H.pivots());inv=H.matrix_from_columns(pivots).inverse()
# The new relation really uses a new prime graph and is not an old48 row.
example=vector(ZZ,50);example[38]=1
zindex=next(i for i,f in enumerate(functions[:38]) if f.get('formula')=='z') if any(f.get('formula')=='z' for f in functions[:38]) else None
if zindex is None:
    # The inherited linear factors record their literal expression separately.
    zindex=next(i for i,f in enumerate(functions[:38]) if f.get('catalog_index')==112)
assert weights[zindex]==1
example[zindex]=-3
assert example*vector(ZZ,weights)==0 and example*Vdiv*A==0
assert any(x for x in (example*Vdiv)[48:])
def pin(p):
    p=Path(p);p=p.relative_to(Path.cwd()) if p.is_absolute() else p
    b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory415ExtendedPrincipalFunctions-v1',status='PASS',automatic_promotions=0,
    input_pins=list(map(pin,[oldpath,quarticpath,catpath,sheetpath])),implementation=pin(__file__),
    receiver='Original a2 K3 with the declared60 prime divisors: previous48 plus twelve genus3 graphs',
    first_origin='Internal prospective question frozen before corpus conditioning; not literature discovery credit.',
    coefficient_place=old['coefficient_place'],catalog_indices=ids,NS_class_matrix=[list(map(int,row)) for row in A],
    actual_NS_rank=int(A.rank()),full_relation_rank=42,explicit_principal_rank=42,index_in_full_relation_lattice=1,
    generator_functions=functions,homogeneous_weights=weights,new_section_factors=new,
    function_divisors=[list(map(int,row)) for row in Vdiv],relation_basis=[list(map(int,row)) for row in H],
    relation_function_exponents=[list(map(int,row)) for row in exponents],pivot_columns=pivots,
    pivot_matrix_inverse=[list(map(str,row)) for row in inv],
    changed_example=dict(formula='(V-B_0)/z^3',exponents=list(map(int,example)),divisor=list(map(int,example*Vdiv))),
    guards=['Full integral principal lattice only on these60 labeled prime curves.',
        'Remaining132 catalog curves and original312 product relations are not solved by this subcatalog.',
        'No original134 marking, family descent or native composition is inferred.'])
(D/'extended-principal-functions-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',divisors=60,factors=50,principal_rank=42,index=1)))
