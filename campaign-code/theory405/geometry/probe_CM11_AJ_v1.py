from sage.all import *
from itertools import combinations
from pathlib import Path
import json,time
P=Path(__file__).parent;start=time.time();src=json.load(open('campaign-code/theory393/geometry/tate-chow-quotient-v1.json'))['CM11_2adic_marking'];rows=[]
for modulus in [4,8]:
 R=Integers(modulus);pi=matrix(R,src['precision_rows'][-1]['Frobenius_H1']);zeta=matrix(R,src['integral_zeta']);ss=list(combinations(range(10),7))
 def ext(M):return matrix(R,len(ss),lambda i,j:M.matrix_from_rows_and_columns(ss[i],ss[j]).det())
 F=ext(pi)/R(3)**4;Z=ext(zeta);I=identity_matrix(R,len(ss));Pr=sum((Z**i for i in range(11)),zero_matrix(R,len(ss)))/R(11)
 assert Pr*Pr==Pr and F*Pr==Pr*F
 cols=Pr.change_ring(GF(2)).pivots();assert len(cols)==10;B=Pr.matrix_from_columns(cols);rr=B.transpose().change_ring(GF(2)).pivots();A=B.matrix_from_rows(rr);assert A.det().is_unit();T=A.inverse()*(F*B).matrix_from_rows(rr);assert B*T==F*B
 # H7(4) is constructed with the inherited H1 convention. Tate twist scalar3^-4 explicit.
 Tlift=T.change_ring(ZZ);Mat=block_matrix(ZZ,[[Tlift-identity_matrix(ZZ,10),modulus*identity_matrix(ZZ,10)]]);sf=Mat.smith_form()[0];coker=[int(abs(sf[i,i]))for i in range(10)];card=prod(coker)
 # Kernel and cokernel of an endomorphism of a finite group have same cardinality.
 assert all(d in [1,2]for d in coker)
 rows.append({'modulus':modulus,'order11_invariant_rank':10,'Frobenius_matrix':[[int(x)for x in r]for r in T.rows()],'F_minus1_cokernel_invariants':[d for d in coker if d>1],'F_fixed_cardinality':int(card),'F_fixed_exponent_divides':2})
out={'schema':'Theory405CM11HigherEtaleDetector-v1','status':'PASS','receiver':'Actual chosen C11 Tate2 marking; zeta11 invariant submodule of exterior7 H1(4), coefficients Z/4 and Z/8','input_source':'campaign-code/theory393/geometry/tate-chow-quotient-v1.json, actual Tate marking proof preserved','rows':rows,'new_result':'The relevant geometric order11-invariant, F3-fixed higher etale target has only exponent2 at these levels; it is nonzero, so this detector cannot prove D=0 by target vanishing.','D_value_computed':False,'Chow_injectivity_claim':False,'field_guard':'F3-fixed target only. If actual class descends only toF243 use F^5 separately; no arithmetic descent assumed.','automatic_promotions':0,'seconds':time.time()-start}
(P/'CM11-AJ-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS CM11 higherAJ',[(r['modulus'],r['F_minus1_cokernel_invariants'])for r in rows],flush=True)
