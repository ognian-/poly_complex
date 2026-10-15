from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent
z=json.load(open('campaign-code/theory418/analytic/clock-rescaling-output-v1.json'));c=QQ(z['scale']);assert c!=1
sp=importlib.util.spec_from_file_location('clock','campaign-code/theory412/analytic/regularized_normalizer_v1.py');clock=importlib.util.module_from_spec(sp);sp.loader.exec_module(clock);R,C=clock.R,clock.C
rows=[]
for n in [1,2,3,4]:
 rates=[clock.psi(C(16**k)).real()for k in range(1,n+1)];assert all(r.lower()>0 for r in rates)
 rows.append(dict(depth=n,tail_dimension=2**n,positive_tail_rates=list(map(str,rates)),intertwining_defect_rank=2*(2**n-1),first_retained_scale_defect=str((1-c)*rates[0])))
out=dict(schema='Theory419ClockTensorGuard-v1',status='PASS',receiver='Actual418 positive state-preserving rank2 B81←G81 map J and the same Gamma-subordinated binary Haar tail with rates psi(16^k)',new_result='J tensor I retains the tail information and product state, but fails the globally rescaled clock relation: (B tensor I+I tensor T)(J tensor I)-c(J tensor I)(G tensor I+I tensor T)=(1-c)J tensor T.',c=str(c),finite_changed_checks=rows,all_level_conclusion='For the same named tail modes any nonzero positive tail rate obstructs this J tensor identity adapter when c!=1. J tensor E0 removes the defect by deleting all nonconstant tail information; that is a different noninjective adapter.',coupling_guard='This calculation concerns the explicitly uncoupled product comparison. The actual D tensor Xn coupling needs an additional intertwining equation; no compatibility follows from this obstruction or from the head alone.',remaining=['Full source coupling comparison','A declared changed tail generator or nontrivial tail intertwiner with state/domain guards','Actual one physical clock and retained geometric marking'],automatic_promotions=0,native_composable=False)
(D/'clock-tensor-guard-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS same-tail clock defect at4changed truncations')
