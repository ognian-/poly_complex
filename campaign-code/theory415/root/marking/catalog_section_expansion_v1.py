"""Literal conic/cubic sections on all96 anti-conics; full192 residual retained."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
D=Path(__file__).parent
catpath='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
sheetpath='campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json'
quarticpath='campaign-code/theory414/root/marking/tau-quartic-smoothness-output-v1.json'
extpath=D/'extended-principal-functions-output-v1.json'
cat=json.load(open(catpath));sheets=json.load(open(sheetpath));quarts=json.load(open(quarticpath));old=json.load(open(extpath))
curves=cat['generators'];classes=[x['NS_coordinates'] for x in curves]+[x['NS_coordinates'] for x in sheets['new_curves']]+[x['NS_coordinates'] for x in quarts['curves']]
A=matrix(ZZ,classes);G=matrix(ZZ,cat['primitive_NS_Gram']);h=vector(ZZ,sheets['hyperplane_NS_coordinates'])
assert A.nrows()==192 and A.rank()==18
P=PolynomialRing(QQ,['t','u','z','V','g','c','ii','zz3','rt2']);t,u,z,V,g,c,ii,zz3,rt2=P.gens()
env=dict(zip(P.variable_names(),P.gens()))
def weighted(f):return {e[0]+e[1]+e[2]+3*e[3] for e in f.exponents()}
def ref(i):return dict(path=catpath,json_pointer=f'/generators/{i}')
rows=[]
for oldrow in old['function_divisors']:
    v=vector(ZZ,192)
    for i,a in zip(old['catalog_indices'],oldrow):v[i]=a
    rows.append(v)
functions=list(old['generator_functions']);weights=list(old['homogeneous_weights']);new=[]
seen=set()
for i in range(96):
    js=[j for j in range(96) if A[j]==2*h-A[i]];assert len(js)==1;j=js[0]
    pair=tuple(sorted((i,j)))
    if pair in seen:continue
    seen.add(pair)
    assert curves[i]['ideal_generators'][0]==curves[j]['ideal_generators'][0]
    assert curves[i]['coefficient_field']==curves[j]['coefficient_field']
    q=P(sage_eval(curves[i]['ideal_generators'][0],locals=env))
    assert q.monomial_coefficient(u*u)==1 and weighted(q)=={2}
    assert A[i]*G*h==A[j]*G*h==2 and A[i]*G*A[i]==A[j]*G*A[j]==-2
    row=vector(ZZ,192);row[i]=row[j]=1
    assert row*A==2*h
    item=dict(kind='actual_anticonic_projection_section',catalog_support=list(pair),multiplicities=[1,1],
        homogeneous_weight=2,formula=curves[i]['ideal_generators'][0],coefficient_place=curves[i]['coefficient_field'],
        literal_ideal_inputs=[ref(i),ref(j)],
        completeness='Same nonzero homogeneous quadratic in both actual prime ideals; their ample H degrees2+2 exhaust2H, forcing multiplicity1 and no extra component.')
    rows.append(row);weights.append(2);functions.append(item);new.append(item)
for i in range(0,96,3):
    inds=list(range(i,i+3));assert len({curves[j]['ideal_generators'][1] for j in inds})==1
    assert all(curves[j]['coefficient_field']==curves[i]['coefficient_field'] for j in inds)
    b=P(sage_eval(curves[i]['ideal_generators'][1],locals=env))
    assert b.monomial_coefficient(V)==1 and weighted(b)=={3}
    row=vector(ZZ,192)
    for j in inds:row[j]=1
    assert row*A==3*h and sum(A[j]*G*h for j in inds)==6
    item=dict(kind='actual_anticonic_cubic_sheet_section',catalog_support=inds,multiplicities=[1]*3,
        homogeneous_weight=3,formula=curves[i]['ideal_generators'][1],coefficient_place=curves[i]['coefficient_field'],
        literal_ideal_inputs=[ref(j) for j in inds],
        completeness='Identical nonzero homogeneous cubic in three distinct actual prime ideals; H degrees2+2+2 exhaust3H, including infinity.')
    rows.append(row);weights.append(3);functions.append(item);new.append(item)
Vdiv=matrix(ZZ,rows);E=matrix(ZZ,[weights]).right_kernel().basis_matrix();M=E*Vdiv
full=A.left_kernel();generated=M.row_module();assert generated.is_submodule(full)
coords=matrix(ZZ,[full.coordinate_vector(v) for v in generated.basis()])
torsion=[int(abs(x)) for x in coords.elementary_divisors() if abs(x)>1]
HH,U=M.hermite_form(transformation=True,include_zero_rows=True)
H=HH[:generated.rank(),:];function_exponents=(U*E)[:generated.rank(),:]
assert U*M==HH and function_exponents*Vdiv==H and function_exponents*vector(ZZ,weights)==0
pivots=list(H.pivots());pivot_inverse=H.matrix_from_columns(pivots).inverse()
subids=sorted(set(old['catalog_indices'])|set(range(96)))
Asub=A.matrix_from_rows(subids);Msub=M.matrix_from_columns(subids)
subfull=Asub.left_kernel();subgen=Msub.row_module()
assert subgen.is_submodule(subfull)
subcoords=matrix(ZZ,[subfull.coordinate_vector(v) for v in subgen.basis()])
subtorsion=[int(abs(x)) for x in subcoords.elementary_divisors() if abs(x)>1]
missing=[]
for i in range(114,174):
    assert not any(A[j]==2*h-A[i] for j in range(192))
    missing.append(dict(catalog_index=i,projection_section=ref(i),missing_opposite_class=list(map(int,2*h-A[i])),
        obstruction='The actual other graph sheet of this conic projection is outside the192 catalog. A q-section alone is not a relation supported on the declared192 curves.'))
def pin(p):
    p=Path(p);p=p.relative_to(Path.cwd()) if p.is_absolute() else p
    b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory415ActualCatalogSectionExpansion-v1',status='PASS',automatic_promotions=0,
    pins=list(map(pin,[catpath,sheetpath,quarticpath,extpath,__file__])),
    first_origin='Root receiver-local follow-through from the prospective full-catalog principal-function question, not source discovery credit.',
    full_catalog_divisors=192,full_NS_rank=18,full_relation_rank=int(full.rank()),
    constructed_principal_rank=int(generated.rank()),full_quotient_free_rank=int(full.rank()-generated.rank()),
    full_quotient_torsion_invariants=torsion,new_literal_section_count=len(new),
    subcatalog_indices=subids,subcatalog_NS_rank=int(Asub.rank()),subcatalog_relation_rank=int(subfull.rank()),
    subcatalog_unconstructed_free_rank=int(subfull.rank()-subgen.rank()),subcatalog_quotient_torsion=subtorsion,
    function_divisors=[list(map(int,row)) for row in Vdiv],homogeneous_weights=weights,
    generator_functions=functions,constructed_relation_basis=[list(map(int,row)) for row in generated.basis()],
    NS_class_matrix=[list(map(int,row)) for row in A],
    relation_basis=[list(map(int,row)) for row in H],
    relation_function_exponents=[list(map(int,row)) for row in function_exponents],
    pivot_columns=pivots,pivot_matrix_inverse=[list(map(str,row)) for row in pivot_inverse],
    missing_sixty_opposite_sheets=missing,
    authority='Exact lattice computation plus explicit ample-degree divisor proof on previously proved prime curves; independent review required.',
    guards=['Different factor coefficient places remain individually retained inside the fixed complex algebraic closure; no new common small number field is asserted.',
        'No principal function is claimed for the quotient free directions or torsion without further construction.',
        'Original312 product relations and original134 comparison remain pending.'])
(D/'catalog-section-expansion-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','full_relation_rank','constructed_principal_rank','full_quotient_free_rank','full_quotient_torsion_invariants','subcatalog_relation_rank','subcatalog_unconstructed_free_rank','subcatalog_quotient_torsion']}))
