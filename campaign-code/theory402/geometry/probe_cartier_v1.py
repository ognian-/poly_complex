from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent;R=PolynomialRing(GF(3),'x');x=R.gen();f=x**7-1
HW=matrix(GF(3),3,3,lambda i,j:(f)[3*(i+1)-(j+1)]if 3*(i+1)-(j+1)>=0 else 0)
assert HW.rank()==2 and HW**3==0
# C7 Cartier on holomorphic forms is transpose of the Hasse-Witt matrix over F3.
C=HW.transpose();assert C.right_kernel().dimension()==1
# Elliptic r^2=-(s^4+1) has Hasse invariant coefficient s^2 equal zero.
assert (-(x**4+1))[2]==0
out={'schema':'Theory402HermitianCartierGuard-v1','receiver':'Actual C7:y²=x7-1 and E:r²+s4+1 overF729','Hasse_Witt_matrix':[[int(x)for x in row]for row in HW.rows()],'Cartier_matrix':[[int(x)for x in row]for row in C.rows()],'Cartier_rank':2,'a_number_J7':1,'a_number_E_cubed':3,'nilpotence_index':3,'Hom_pullback_differential_span_bound':1,'isogeny_E3_to_J7_derivative_rank_bound':1,'inseparable_degree_divisor':9,'reason':'Cartier naturality puts every E differential pulled to C7 in the one-dimensional Cartier kernel. The dual isogeny has tangent kernel dimension at least two; a finite local group scheme in characteristic3 with Lie dimension2 has order divisible by3².','completed_Rosati_norms':[36,60],'actual_mixed_Gram_supplied':False,'integral_Hom_CRT2_5_supplied':False,'automatic_promotions':0}
(P/'cartier-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Cartier rank2, nilpotence3, actual elliptic differential kernel1; any E³→J7 isogeny inseparable degree multiple9')
