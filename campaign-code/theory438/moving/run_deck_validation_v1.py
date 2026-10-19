from copy import deepcopy
from pathlib import Path
import json
from moving_deck_checker_v1 import calculate
HERE=Path(__file__).resolve().parent
base=json.loads((HERE/'requests/changed.json').read_text())
results=[]
for label,ell,a,eps,k in [('changed','2',1,1,3),('second-valid','1',3,0,7),('third-valid','-4',2,1,5)]:
 req=dict(base,ell=ell,source_deck_exponent=a,lambda_flip=eps,arithmetic_unit=k)
 out=calculate(req);assert out['status']=='PASS';results.append(dict(case=label,status='PASS',request=req))
for label,change in [('singular-three',{'ell':'3'}),('singular-minus-one',{'ell':'-1'}),('singular-minus-three-halves',{'ell':'-3/2'}),('boolean-deck',{'source_deck_exponent':True}),('boolean-flip',{'lambda_flip':False}),('even-arithmetic',{'arithmetic_unit':2}),('wrong-schema',{'schema':'other'}),('authority-extra',{'automatic_promotions':0}),('oversized',{'ell':'1025'}),('float-input',{'ell':1.5})]:
 req=dict(base,**change)
 try:calculate(req)
 except (ValueError,ZeroDivisionError)as exc:results.append(dict(case=label,status='REJECTED',reason=str(exc)))
 else:raise AssertionError(label)
(HERE/'deck-validation-v1.json').write_text(json.dumps(dict(schema='Theory438MovingCoverValidation-v1',status='PASS',automatic_promotions=0,valid=3,hostile=10,tests=results,independent_review=False),indent=2)+'\n')
print('PASS: 3 changed valid requests, 10 rejected hostiles; symbolic graph and2048-term checks run on each valid request')
