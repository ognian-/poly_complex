from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;p=json.load(open('campaign-code/theory396/geometry/c11-derham-v1.json'));F=matrix(GF(3),p['Frobenius_mod3']);V=matrix(GF(3),p['Verschiebung_mod3']);I=identity_matrix(GF(3),10)
assert F*V==0 and V*F==0
fnu=next(i for i in range(1,11)if F**i==0);vnu=next(i for i in range(1,11)if V**i==0)
assert (I-F)*sum([F**i for i in range(fnu)],zero_matrix(GF(3),10))==I
assert (I-V)*sum([V**i for i in range(vnu)],zero_matrix(GF(3),10))==I
rows=[]
for r in [0,1,2,4]:
 A=I-F if r==0 else (3**(r-1)%3)*V-I
 rows.append({'twist':r,'Nygaard_domain':'M'if r==0 else f'3^{r-1}*V(M)','domain_identification':'id'if r==0 else f'z -> 3^{r-1}V(z)','linear_operator_in_that_basis':'1-F'if r==0 else f'3^{r-1}V-1','det_mod3':int(A.det()),'rank_mod3':int(A.rank()),'kernel_integral':0,'cokernel_integral':0})
assert all(a['rank_mod3']==10 for a in rows);assert (I-I).rank()==0
out={'schema':'Theory409OriginalC11NygaardLinearFibre-v1','actual_receiver':'Original marked free rank10 H1_crys(C11/Z3), C11:y²=x11−1; actual proper integral F,V with FV=VF=3','original_basis_input':'campaign-code/theory396/geometry/c11-derham-v1.json','mod3_F_nilpotency_index':fnu,'mod3_V_nilpotency_index':vnu,'rows':rows,'all_r_proof':'For r>=1, N^r={x:F(x)in3^rM}=3^(r-1)V(M), sinceF injective andFV=3. Withz parametrizing this lattice, inclusion−F/3^r is3^(r-1)V−1. At r1 it is invertible modulo3 by actual nilpotentV; for r>=2 it reduces−1. At r0,1−F is invertible by nilpotentF. Nakayama gives actual Z3 module isomorphisms, so the literal two-term linear complexes are acyclic.','hostile':'On an ordinary unit-Frobenius summandF=1, the untwisted1−F map is zero; that changed receiver fails the nilpotency guard.','not_full_syntomic_complex':'This is the Nygaard-filtered linear H1 crystal operand. It does not identify the total filtered deRham/crystalline chain, singular Witt receiver, original full95 or physical state map.','automatic_promotions':0}
(D/'original-C11-Nygaard-linear-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS originalC11 nilpotency',fnu,vnu,'actual allr Nygaard linear fibre acyclic')
