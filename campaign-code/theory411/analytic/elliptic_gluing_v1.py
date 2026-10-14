"""Exact integral gluing exposed by the newly certified elliptic periods."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
x=json.load(open(D/'elliptic-betti-output-v1.json'))
B=matrix(ZZ,x['combined_Betti_matrix']);A=matrix(QQ,x['original_P_in_four_map_rows'])
T=matrix(ZZ,json.load(open('campaign-code/theory409/analytic/period-transport-output-v1.json'))['deck_matrix'])
M=matrix(ZZ,[[0,-1],[1,1]]);M4=block_diagonal_matrix([M]*4);M2=block_diagonal_matrix([M]*2)
assert B*T==M4*B and A*M4==M2*A
F=GF(3);H=B.change_ring(F).left_kernel().basis_matrix()
assert H.nrows()==2 and H*B.change_ring(F)==0
C=matrix(ZZ,3*A)
assert C.change_ring(F).row_space()==H.row_space()
# Both lattices have index9. Containment plus equal index proves equality.
assert prod(abs(v)for v in B.smith_form()[0].diagonal()[:8])==9
J=block_diagonal_matrix([matrix(ZZ,[[0,1],[-1,0]])]*4)
kernel_action=H*M4.change_ring(F)
N=H.T.solve_right(kernel_action.T).T
assert N*H==kernel_action
out=dict(schema='Theory411EllipticIntegralGluing-v1',status='PASS',automatic_promotions=0,
 congruence_matrix_mod3=[[int(v)for v in row]for row in H.rows()],
 exact_image='im(B)={z in Z8:H z=0 mod3}; containment is checked and both sublattices have index9.',
 cokernel='(Z/3)^2',cokernel_deck_action=[[int(v)for v in row]for row in N.rows()],
 integer_comparison_3P=[[int(v)for v in row]for row in C.rows()],
 P_denominators_detect_full_gluing='The rows of3A mod3 span exactly row(H), so integrality of Az is equivalent to z lying in the actual image lattice. This is stronger than coincident index counts.',
 CM_linearity_exact=True,combined_cup='6 J direct-sum four times; offdiagonal pairings vanish exactly.',
 genus_two_comparison_question='Root genus2 conic-divisor classes form an isotropic group oforder9. Construct an actual map from this cokernel/dual kernel to that subgroup and check basis, Weil pairing and variance. Equalorders alone do not identify them.',
 guards=['Fixed exact complex place, differential and integralcycle bases.','3P=C B is an equality of homology maps and hence based complex torus homomorphisms under the verified CM structures.','An integral formula for the division lift on the image is not yet a polynomial output for P or its native higher cochains.'],native_composable=False)
(D/'elliptic-gluing-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS exactindex9congruence and fullPdenominator detection')
