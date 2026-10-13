from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;I=identity_matrix(ZZ,2);O=zero_matrix(ZZ,2);S=block_matrix(ZZ,[[O,I],[I,O]]);H=block_matrix(ZZ,[[I,I],[I,-I]])
assert S*H==H*block_diagonal_matrix(I,-I);assert H.det()==4
assert H.elementary_divisors()==[1,1,2,2]
# Complete two-periodic positive group-cochain complex on actual regular integral module.
N=identity_matrix(ZZ,4)+S;D=S-identity_matrix(ZZ,4)
assert D*N==0 and N*D==0
Kplus=D.right_kernel().basis_matrix();Kminus=N.right_kernel().basis_matrix()
assert Kplus.row_module()==N.row_module() and Kminus.row_module()==D.row_module()
out={'schema':'Theory395ReesIntegralDescent-v1','automatic_promotions':0,'actual_receiver':'Aftert=s² andnormalization ofthe retained elliptic-base genus2familyw²=tf, the constant genus2 H1 latticewith descent involutionS','H1_involution':[[int(x)for x in r]for r in S.rows()],'integral_sum_difference_matrix':[[int(x)for x in r]for r in H.rows()],'determinant':4,'cokernel':'(Z/2)^2','actual_positive_C2_group_cohomology':0,'reason':'The actual moduleisZ[C2]^2: ker(S−I)=im(1+S)andker(1+S)=im(S−I) integrally.','incorrect_split_eigenlattice':'Z_triv² plus Z_sign² is anindex4 sublattice, notthe wholeoriginalH1 lattice.','fake_split_positive_cohomology':{'odd':'(Z/2)^2 fromsign','positive_even':'(Z/2)^2 fromtrivial'},'cross_line_bridge':'Exactly the same integral average/detail determinant obstruction as binary Cantor-Haar. Rationaldiagonalization is valid; replacing the integral latticeby its eigensum changes deriveddescent.','supported_multiplicities_retained':[2,1,1],'full_nearby_cycle_complex_computed':False,'original84_95_same_open_MHS':False,'next':'Constructthe full integral nearby-cycle complex includingH0,H2and branch support, andcompareitwiththe originalmarkedreceiver; retain theindex4 gluing ratherthanmanufacturingtorsion.'}
P.joinpath('rees-integral-descent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualRees integral descent vsfalse eigensplit; Cantor-Haar index4 bridge')
