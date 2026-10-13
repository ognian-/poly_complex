from sage.all import *
from itertools import combinations
from pathlib import Path
import json
D=Path(__file__).parent
s=Path('campaign-code/theory398/integral-history/prime5_coset_v1.py').read_text();env={'__file__':__file__};exec(s[:s.index("(D/'prime5-translated")],env)
P,Q,E,frob=[env[k]for k in['P','Q','E','frob']];sg=next(t for t in[-1,1]if frob(P)==-P+t*2*Q);M=matrix(ZZ,[[-1,-2*sg],[2*sg,-1]]);assert M.det()==5 and M.trace()==-2
H=block_diagonal_matrix(M.transpose(),M.transpose());J=block_diagonal_matrix(matrix(ZZ,[[0,1],[-1,0]]),matrix(ZZ,[[0,1],[-1,0]]));assert H.transpose()*J*H==5*J
wedge={}
for k in range(5):
 subsets=list(combinations(range(4),k));F=matrix(ZZ,[[H.matrix_from_rows_and_columns(a,b).det() for b in subsets]for a in subsets]);wedge[k]=F
assert wedge[4][0,0]==25
# Every degree1×degree1 cup intertwines the explicit exterior-square map.
checks=0
for i in range(4):
 for j in range(i+1,4):
  col=vector(ZZ,[H[a,i]*H[b,j]-H[b,i]*H[a,j]for a,b in combinations(range(4),2)]);assert col==wedge[2].column(list(combinations(range(4),2)).index((i,j)));checks+=1
enc=lambda A:[[int(x)for x in row]for row in A.rows()]
out={'schema':'Theory399Prime5CompactCupAndOpenGuard-v1','actual_curve':'y²=x³-x overF_(5^8) with inheritedP,Q=iP andT=(0,0)','Frobenius_CM_sign':sg,'actual_Tate_level3_homology_matrix':enc(M),'compact_Betti_isogeny':'pi=-1+sign*2i on the CM elliptic curve; pi has degree5','compact_H1_pullback':enc(H),'compact_symplectic_matrix':enc(J),'polarization_similitude_multiplier':5,'all_exterior_cup_actions':{str(k):enc(A)for k,A in wedge.items()},'degree1_cup_checks':checks,'puncture_81_Frobenius_permutation':env['markpermutation'],'open_complex_preimage_count':2025,'new_complex_punctures_required':1944,'actual_open_obstruction':'The complex degree25 isogeny pi×pi is etale. Since it permutes the81original labels modulo3, each puncture has25preimages, requiring2025deleted points;1944are new. Thus this compact CM cup comparison does not restrict to the original open U. Characteristic5 Frobenius is inseparable and cannot be silently treated as that same complex open selfmap.','guard':'These are chosen compact CM integral cup/Tate matrices and labeled residue transport. No characteristic3primitive Tate64basis, original mixed-Hodge map or canonical integral open Betti/etale isomorphism is supplied.','automatic_promotions':0}
(D/'prime5-compact-cup-open-guard-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('compactcup multiplier5;allwedge;openisogeny needs1944newpunctures')
