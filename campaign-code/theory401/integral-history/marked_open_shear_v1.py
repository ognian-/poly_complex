from sage.all import *
from itertools import product,combinations
from pathlib import Path
import json
D=Path(__file__).parent;S=list(product([QQ(1)/6,QQ(1)/2,QQ(5)/6],repeat=4));T=vector(QQ,[QQ(1)/2]*4);M=identity_matrix(ZZ,4);M[0,2]=3;M[1,3]=3
mod1=lambda x:tuple(v-floor(v)for v in x)
assert all(mod1(T+M*(vector(QQ,p)-T))==p for p in S)
N=M.inverse();assert N in MatrixSpace(ZZ,4) and N*M==identity_matrix(ZZ,4)
J=matrix(ZZ,[[0,0,-1,0],[0,0,0,-1],[1,0,0,0],[0,1,0,0]]);perm=[S.index(mod1(T+J*(vector(QQ,p)-T)))for p in S];assert J**4==identity_matrix(ZZ,4)
exteriors=[]
for d in range(1,5):
 ids=list(combinations(range(4),d));W=matrix(ZZ,[[M.matrix_from_rows_and_columns(i,j).det()for j in ids]for i in ids]);exteriors.append(W)
assert exteriors[3][0,0]==1
G=M.transpose()*M;assert G!=identity_matrix(ZZ,4);enc=lambda m:[[int(v)for v in r]for r in m.rows()]
# On H^3 of the punctured surface retain the exact residue extension, not an invented canonical splitting.
out={'schema':'Theory401OriginalMarkedOpenNontranslationAutomorphism-v1','complex_variety':'A=E x E with its original four ordered periods; U=A\(T+A[3]), T=(1/2,1/2,1/2,1/2).','algebraic_map':'f(P,Q)=(P+3(Q-T2),Q), equivalently T+M((P,Q)-T). Its inverse uses -3. Multiplication/addition on E make this an algebraic automorphism.','M_on_H1':enc(M),'inverse':enc(N),'all81_original_punctures_fixed_individually':True,'exterior_chain_actions':{str(i+1):enc(w)for i,w in enumerate(exteriors)},'puncture_residue_action':'identity on ker(Z^81 -> Z), rank80; compact cohomological H^3 pullback is transpose(wedge^3 M). The exact sequence 0 -> H^3(A,Z) -> H^3(U,Z) -> ker(Z^81 -> Z) -> 0 is preserved, but no canonical integral/MHS splitting is asserted.','nontriviality':'M-I has rank2 and (M-I)^2=0, so f has infinite order and nontrivial compact H1 action while fixing every puncture mark.','rank_M_minus_I':int((M-identity_matrix(ZZ,4)).rank()),'euclidean_Gram_pullback':enc(G),'determinant':int(M.det()),'order4_branch_map':{'matrix':enc(J),'puncture_permutation':perm,'order':4,'all_four_returns_checked':all(J**i*J**(4-i)==identity_matrix(ZZ,4)for i in range(1,5))},'guards':['An algebraic automorphism induces a mixed-Hodge automorphism, but the residue extension must be retained rather than replaced by a block-diagonal split.','The map preserves the original fixed open and all81 labelled punctures. It does not preserve the chosen flat product metric/polarization or original weighted Work2 minimizer.','No original physical force/core intertwiner, secondary period operation, or prescribed nontranslation monodromy family is inferred.','The order4 branch map permutes marks; it is distinct from the congruence shear that fixes them individually.'],'automatic_promotions':0}
(D/'marked-open-shear-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE originalfixedopen nontranslationmarked shear; rank2 H1 change, determinant1, changedGram',flush=True)
