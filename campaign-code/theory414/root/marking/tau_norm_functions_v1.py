"""Actual degree-five sections complete the 48-divisor principal lattice.

This is a new receiver-local computation, not a replay of the 36-divisor
constructor. The divisor/multiplicity proof is stated separately.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json

D = Path(__file__).parent
oldpath = 'campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json'
catpath = 'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'
old = json.load(open(oldpath))
cat = json.load(open(catpath))
ids = old['extended_function_catalog_indices']
classes = [cat['generators'][i]['NS_coordinates'] if i < 174 else old['new_curves'][i-174]['NS_coordinates'] for i in ids]
A = matrix(ZZ, classes)
G = matrix(ZZ, cat['primitive_NS_Gram'])
h = vector(ZZ, old['hyperplane_NS_coordinates'])
assert h * G * h == 2

# Preserve the original declared complex place: i positive imaginary,
# zeta3=exp(2*pi*i/3), c positive cube root of3. Algebraic identities below
# are exact in their number field and independent of floating point choices.
K = CyclotomicField(12)
z12 = K.gen()
S = PolynomialRing(K, 'c')
c0 = S.gen()
Lr = K.extension(c0**3-3, 'c')
L = Lr.absolute_field('a')
to_rel, from_rel = L.structure()
c = from_rel(Lr.gen())
ii = from_rel(Lr(z12**3))
zz = from_rel(Lr(z12**4))
R = PolynomialRing(L, ['t','u','z','V'])
t,u,z,V = R.gens()
P = t*z*(t*t-z*z)*(t*t-4*z*z)
surface = V*V+u**6-P
weighted_degree = lambda exponents: exponents[0]+exponents[1]+exponents[2]+3*exponents[3]
rows = [vector(ZZ,r) for r in old['function_divisors']]
weights = list(old['homogeneous_weights'])
functions = list(old['generator_functions'])
new = []
for group,scale,rpoly in [(0,1,t*t-2*z*z),(1,3,t*t+2*z*z)]:
    norm = (scale*t*z*V+ii*u**3*rpoly)*(scale*t*z*V-ii*u**3*rpoly)
    expected = (t*t-z*z)*(t*t-4*z*z)*(u**6+scale**2*t**3*z**3)
    assert (norm-expected).reduce([surface]) == 0
    for sign in [1,-1]:
        F = scale*t*z*V+sign*ii*u**3*rpoly
        assert all(weighted_degree(e)==5 for e in F.exponents())
        support=[]
        checks=[]
        # The12 branch curves, including t=0 and z=0, are checked literally.
        for j,root in enumerate([-2,-1,0,1,2,None]):
            for sheet in [1,-1]:
                index=102+2*j+(sheet==-1)
                value=F(V=sheet*ii*u**3)
                value=value(z=0) if root is None else value(t=root*z)
                vanishes=(value==0)
                if vanishes:support.append(int(index))
                checks.append(dict(catalog_index=int(index),identically_zero=bool(vanishes)))
        # Both sheets of all six tau conics are checked in the literal ideal.
        for j in range(6):
            aj=(-1 if j<3 else -c/3)*zz**(j%3)
            q=aj*u*u-t*z
            B=(ii/aj)*u*(t*t-2*z*z) if j<3 else (ii/(3*aj))*u*(t*t+2*z*z)
            assert (B*B+u**6-P).reduce([q])==0
            for opposite in [False,True]:
                index=(174 if opposite else 96)+j
                value=F(V=(-1 if opposite else 1)*B).reduce([q])
                vanishes=(value==0)
                if vanishes:support.append(index)
                checks.append(dict(catalog_index=index,identically_zero=bool(vanishes)))
        assert len(support)==7
        row=vector(ZZ,48)
        for index in support:row[ids.index(index)]=1
        assert row*A==5*h
        component_degree=sum((A[ids.index(i)]*G*h) for i in support)
        assert component_degree==10==5*(h*G*h)
        # Every listed component occurs at least once; positivity of H on
        # every curve and equality of total H-degree force multiplicity1
        # and exclude every additional component, including at infinity.
        entry=dict(kind='tau_degree_five_section',group=group,sign=sign,
            formula=('' if scale==1 else '3*')+'t*z*V'+('+' if sign==1 else '-')+'i*u^3*(t^2'+('-2' if group==0 else '+2')+'*z^2)',
            catalog_support=support,multiplicities=[1]*7,homogeneous_weight=5,
            literal_zero_tests=checks,total_component_H_degree=int(component_degree),
            divisor_NS_coordinates=list(map(int,row*A)),
            completeness_basis='Nonzero degree5 section on the original smooth projective K3; seven distinct prime curves exhaust H intersection10.')
        new.append(entry);functions.append(entry);weights.append(5);rows.append(row)

Vdiv=matrix(ZZ,rows)
E=matrix(ZZ,[weights]).right_kernel().basis_matrix()
M=E*Vdiv
full=A.left_kernel()
generated=M.row_module()
assert generated.is_submodule(full)
assert generated.rank()==full.rank()==30
coords=matrix(ZZ,[full.coordinate_vector(v) for v in generated.basis()])
assert abs(coords.det())==1
HH,U=M.hermite_form(transformation=True,include_zero_rows=True)
assert U*M==HH
H=HH[:30,:]
exponents=(U*E)[:30,:]
assert exponents*Vdiv==H and exponents*vector(ZZ,weights)==0
pivots=list(H.pivots())
right=H.matrix_from_columns(pivots).inverse()
assert right*H.matrix_from_columns(pivots)==1

# A literal degree-zero example in one of the formerly absent directions.
Fexample=new[0]
denominator_factors=[21,23,24,29]  # t+z,t-z,t-2z,q_97
assert [functions[j]['catalog_index'] for j in denominator_factors]==[104,108,110,97]
example=vector(ZZ,38);example[34]=1
for j in denominator_factors:example[j]-=1
example_divisor=example*Vdiv
assert example*vector(ZZ,weights)==0 and example_divisor*A==0
assert example_divisor not in matrix(ZZ,old['relation_basis']).row_module()

def pin(path):
    b=Path(path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory414TauNormPrincipalFunctions-v1',status='PASS',automatic_promotions=0,
    receiver='Original a=2 smooth weighted-projective K3 with the declared48 divisor labels and complex place',
    first_origin='Internal prospective lattice reduction and new tau norm identities before conditioned corpus reading; no retroactive source-discovery credit.',
    input_pins=[pin(oldpath),pin(catpath)],coefficient_place=old['coefficient_field'],
    catalog_indices=ids,NS_class_matrix=[list(map(int,r)) for r in A],
    actual_NS_rank=int(A.rank()),full_relation_rank=30,explicit_principal_rank=30,index_in_full_relation_lattice=1,
    new_section_factors=new,generator_functions=functions,homogeneous_weights=weights,
    function_divisors=[list(map(int,r)) for r in Vdiv],relation_basis=[list(map(int,r)) for r in H],
    relation_function_exponents=[list(map(int,r)) for r in exponents],pivot_columns=pivots,
    pivot_matrix_inverse=[list(map(str,r)) for r in right],
    formerly_missing_example=dict(formula='(t*z*V+i*u^3*(t^2-2*z^2))/((t+z)*(t-z)*(t-2*z)*(-zeta3*u^2-t*z))',
        exponents=list(map(int,example)),divisor=list(map(int,example_divisor))),
    limits=['Literal48-divisor receiver; not all180 catalog curves or all312 product relations.',
        'No global family descent, original134 marking or native composition follows.',
        'Geometric divisor argument requires the independently proved primality, distinctness, saturation and smooth surface inputs.'])
(D/'tau-norm-functions-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',sections=4,full_relation_rank=30,principal_rank=30,index=1,new_section_supports=[r['catalog_support'] for r in new]),indent=2))
