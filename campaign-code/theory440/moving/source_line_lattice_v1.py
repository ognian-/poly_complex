"""Exact integral membership in the actual64line span, not full NS saturation."""
from pathlib import Path
import json
from sage.all import *
H=Path(__file__).resolve().parent
labels=[(a,b) for a in range(8) for b in range(8)]
Q=matrix(ZZ,64,lambda i,j:-6 if i==j else int(labels[i][0]==labels[j][0] or labels[i][1]==labels[j][1]))
def cosine(k):return [1,0,-1,0][k%4]
D=matrix(QQ,[[QQ(cosine(a+b-j))/32 for j in (0,1)] for a,b in labels])
assert D.transpose()*Q*D==-identity_matrix(QQ,2)/4
image=Q.column_module()
assert Q.rank()==50
membership=[]
for a,b in [(1,0),(0,1),(1,1),(1,-1),(2,1)]:
    target=D*vector(QQ,[a,b]);minimal=next(n for n in range(1,65) if n*Q*target in image)
    membership.append(dict(direction=[a,b],least_positive_integer_multiplier=minimal))
# The exact coefficient lattice: solve Q*x = Q*D*(4u,4v), integral x.
# Integer right-hand side already forces4u,4v, since cosine rows separate both.
integer_target=matrix(ZZ,4*Q*D)
kernel=block_matrix(ZZ,1,2,[Q,-integer_target]).right_kernel().basis_matrix()
uv_lattice=kernel.matrix_from_columns([64,65]).row_module()
ab_basis=4*uv_lattice.basis_matrix()
assert ab_basis.nrows()==2
assert all(Q*D*vector(QQ,row) in image for row in ab_basis.rows())
coupling=ab_basis*D.transpose()*Q*D*ab_basis.transpose()
# Produce actual integer combinations of lines for every basis vector.
solutions=[]
for row in ab_basis.rows():
    rhs=vector(ZZ,Q*D*vector(QQ,row))
    # Smith decomposition gives an actual integral preimage, not rational solve_right.
    S,U,V=Q.smith_form();transformed=U*rhs
    y=vector(ZZ,64)
    for k in range(64):
        if S[k,k]:
            assert transformed[k]%S[k,k]==0;y[k]=transformed[k]//S[k,k]
        else:assert transformed[k]==0
    coeff=V*y
    assert Q*coeff==rhs
    solutions.append(dict(D_coordinates=list(map(str,row)),
        integer_lines=[dict(line=list(labels[k]),coefficient=int(q)) for k,q in enumerate(coeff) if q],
        pairings_equal=True))
out=dict(schema='Theory440ActualFermatLineSourceLattice-v1',status='PASS-ADVISORY',
    receiver='T:A^8+B^8-C^8-D^8=0; actual L_ab:A=zeta^a*C,B=zeta^b*D',
    line_count=64,line_Gram_rank=50,D_Gram=[list(map(str,row)) for row in (D.transpose()*Q*D).rows()],
    exact_line_span_intersection_in_D0_D1=[list(map(str,row)) for row in ab_basis.rows()],
    intersection_Gram=[list(map(str,row)) for row in coupling.rows()],
    least_multipliers=membership,actual_integer_representatives=solutions,
    proof_boundary='Equality modulo Gram kernel is equality of rational divisor classes: the line span contains an ample hyperplane sum, so its orthogonal radical is zero in NS_Q by Hodge index. This is the actual integral line subgroup only.',
    full_Picard_saturation_computed=False,integral_moving_representative_constructed=False,
    consequence='The source divisor conversion can be reduced to this exact lattice; zero exceptional Betti terms alone does not supply missing integral divisor coefficients on C_s x C_t.',
    automatic_promotions=0)
(H/'source-line-lattice-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','exact_line_span_intersection_in_D0_D1','intersection_Gram','least_multipliers']},indent=2))
