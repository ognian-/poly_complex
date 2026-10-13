from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent
A=matrix(ZZ,json.load(open('campaign-code/theory393/geometry/hermitian-actual-target-v1.json'))['arithmetic_Frobenius2'])
B=(A-identity_matrix(6)).left_kernel().basis_matrix();piv=B.pivots();inv=B.matrix_from_columns(piv).inverse()
N=identity_matrix(6)+A;coords=N.matrix_from_columns(piv)*inv
assert coords*B==N and coords in MatrixSpace(ZZ,6,4)
S=coords.change_ring(ZZ).elementary_divisors();tors=[int(x)for x in S if x>1];assert tors==[2,2]
old=json.load(open(P/'categorical-and-descent-v1.json'))['changed_F2_actual_norm_cycle'];assert old['best_image_index']=='2'
out={'schema':'Theory395NormCycleMinimality-v1','automatic_promotions':0,'actual_target_fixed_basis':[[int(x)for x in r]for r in B.rows()],'norm_image_coordinates':[[int(x)for x in r]for r in coords.rows()],'target_Tate_H0':'(Z/2)^2','exact_minimum_index_in_full_rank_norm_class':2,'argument':'For every integral norm mapN=M+SMA, its induced map onTateH0 iszero. IfN were surjective, itsrank1 kernel would be the sign representation from the actual rational plus/minusdimensions. TheTate exact sequence would inject targetH0=(Z/2)^2 intoH1(kernel)=Z/2, impossible. The explicit newindex2 norm map achieves the lowerbound.','all_F2_correspondences_minimality':False,'original_H1_or_char3_bridge':False}
P.joinpath('norm-minimality-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualTateH0=(Z/2)^2, exactnormclass minimumindex2')
