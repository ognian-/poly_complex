from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;old=json.load(open('campaign-code/theory405/geometry/CM11-AJ-output-v1.json'));rows=[]
for row in old['rows']:
 modulus=row['modulus'];R=Integers(modulus);F=matrix(R,row['Frobenius_matrix'])
 for power in [1,5]:
  A=(F**power).change_ring(ZZ)-identity_matrix(ZZ,10);H=block_matrix(ZZ,[[A,modulus*identity_matrix(ZZ,10)]]);S=H.smith_form()[0];inv=[int(abs(S[i,i]))for i in range(10)if abs(S[i,i])>1]
  rows.append({'coefficient_modulus':modulus,'field':'F3'if power==1 else'F243','Frobenius_power':power,'fixed_group_invariants':inv,'exponent':int(lcm(inv))if inv else 1})
 # transition todirectlimit is multiply2, not reduction. Compare on mod8 actual kernel directly.
print(rows)
out={'schema':'Theory406CM11CorrectFieldDetector-v1','actual_receiver':'order11 invariant exterior7H1(4) in inherited chosen marking','rows':rows,'Bloch_map_domain':'CH4(J11_bar)[2∞] → H7_et(J11_bar,Q2/Z2(4)); use Galois invariance only at actual field of definition.','finite_level_guard':'A finite coefficient representative requires a Bockstein/higher-cycle lift of D, not an arbitrary element of H7(Z/4).','required_cycle_operand':'Explicit rational-equivalence chain bounding4D or independently normalized Bloch class; inherited4D=0 proof is a source of chains but has not supplied their etale cochains.','D_value_computed':False,'injectivity_in_codimension4':False,'automatic_promotions':0}
(D/'CM11-detector-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
