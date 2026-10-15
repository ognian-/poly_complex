from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('a','r','y','sm','A','B','C','D','h'));a,r,y,sm,A,B,C,DD,h=R.gens();K=R.fraction_field();Q=r/y
# Actual relative central extension h²=r/y; rationalize on the denominator norm unit open.
norm=C*C-DD*DD*Q;even=(A*C-B*DD*Q)/norm;odd=(B*C-A*DD)/norm
numer=K((even+odd*h)*(C+DD*h)-(A+B*h)).numerator();assert numer.reduce(R.ideal(y*h*h-r).groebner_basis())==0
samples=[('actual_c',sm*sm*Q,0,1,0,True),('actual_g',0,(a-1)*Q,1,0,False),('actual_h',0,1,1,0,False),('actual_g_squared',(a-1)**2*Q**3,0,1,0,True),('cancellation',(a-1),2*(a-1),1,2,True),('changed_mixed',1,1,2,1,False)]
rows=[]
for name,aa,bb,cc,dd,want in samples:
 ee=K((aa*cc-bb*dd*Q)/(cc*cc-dd*dd*Q));oo=K((bb*cc-aa*dd)/(cc*cc-dd*dd*Q));assert bool(oo==0)==want
 rows.append(dict(name=name,even=str(ee),odd_h_coefficient=str(oo),descends=want,norm_denominator=str(cc*cc-dd*dd*Q)))
prym=Path('campaign-code/theory419/root/marking/ns-cellular-prym-output-v1.json');p=json.load(open(prym));assert p['eta_nonzero_and_annihilates_push'] and p['embedded_kernel_dimension']==1
out=dict(schema='Theory419NSActualFunctionDescent-v1',status='PASS-CONDITIONAL-ON-ROOT-CELLULAR-ADMISSION',automatic_promotions=0,receiver='Actual central etale C49→M25 extension in NS144 tower, h²=r/y with central involution h→−h',formula={'even':str(even),'odd':str(odd),'norm_denominator':str(norm)},samples=rows,Picard0_boundary='The root embedded eta is nonzero, so the half-divisor line of r/y is nonprincipal on M. Squared functions descend; an odd function cannot be made invariant by multiplying a nonzero base scalar.',root_cellular_input=dict(path=str(prym),bytes=prym.stat().st_size,sha256=hashlib.sha256(prym.read_bytes()).hexdigest()),source_mechanism='2609.33491 normalization.tex lines28–43 and182–187 supplies cyclic marking action and compatible charts. The rationalization formula and actual NS Picard0 conclusion are receiver-local work, not source theorems; the source Picard group statement is not transferred.',hostiles=['Vanishing odd coefficient is tested after rationalization, not by inspecting numerator alone.','A zero norm denominator is outside the chart.','Even boundary valuations do not trivialize the embedded nonzero eta or provide a scalar rigidification.'],remaining=['Apply to actual original174/312 higher composition functions, retaining compact divisors, Picard0 line and original18/84/134 comparison.','This is central-subextension descent; full group144 descent and Chow equality require their own tests.'])
(D/'NS-function-descent-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual c,g,h and rational cancellation descent')
