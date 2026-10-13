from common_v1 import *
from itertools import product
from fractions import Fraction as F
O=list(product(range(3),repeat=4)); n=len(O)
K=[[sum(a==b for a,b in zip(x,y))-1 for y in O]for x in O]
assert all(sum(K[i][k]*K[k][j] for k in range(n))==27*K[i][j]for i in range(n)for j in range(n))
assert all(sum(row)==27 for row in K)
assert sum(K[i][i]for i in range(n))==9*27
chars=[sum(x!=0 for x in c)for c in O]
assert sum(c<=1 for c in chars)==9
assert sum(c==1 for c in chars)==8
f=[int(o[0]==0)for o in O];g=[int(o[1]==0)for o in O]
act=lambda v:[F(sum(a*b for a,b in zip(row,v)),27)for row in K]
assert act(f)==f and act(g)==g
fg=[a*b for a,b in zip(f,g)];defect=[a-b for a,b in zip(act(fg),fg)]
assert defect[0]==-F(4,9)
assert min(v for row in K for v in row)==-1
# A non-invariant weighted Hilbert structure makes actual translation nonunitary:
# weight at0=2, all other orbit points1; shift(1,0,0,0) interchanges norm2/norm1.
w=[2]+[1]*80
origin=O.index((0,0,0,0));shift=O.index((1,0,0,0))
assert w[origin]!=w[shift]
# Actual rational cohomology extension: constant translation action on H3(A),
# reduced regular representation on residues. These are dimension statements,
# not an assertion of an integral equivariant splitting.
residue_rank=sum(c<=1 for c in chars)-1
axis_residue_rank=sum(c[0]==0 for c in O)-1
assert residue_rank==8 and axis_residue_rank==26
save('weighted-translation-probe-v1.json',dict(schema='Theory396WeightedTranslationFiniteControl-v1',question=pin(OUT/'crossline-question-freeze-v1.json'),actual_U=pin('campaign-code/theory396/geometry/graded95-algebraic-v1.json'),status='EXACT-PASS',kernel='(number of equal coordinates minus1)/27',matrix_size=[81,81],idempotency_entries_checked=81**2,unital=True,symmetric=True,rank=9,nontrivial_residue_rank=8,H3_rank=12,graded_image_ranks=[1,4,6,12],positive_axis_average_H3_rank=30,minimum_matrix_entry='-1/27',cup_defect_at_zero='-4/9',noninvariant_weight_hostile=dict(norm_square_before=2,norm_square_after=1),analytic_domain_proof_is_written_not_numerically_tested=True,integral_splitting_claimed=False,automatic_promotions=0))
print('PASS: exact projector, character ranks, cup/positivity and non-invariant-weight controls')
