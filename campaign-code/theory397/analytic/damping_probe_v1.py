from pathlib import Path
from damping_service_v1 import execute,unique_object
import copy,json
D=Path(__file__).parent
base=dict(schema='Theory397DampingRequest-v1',receiver='literal-time5-Thorin-law',a='2/3',p='8/3',theta_interval=['1/2','3/2'],derivative_order=2,legs=['A','A'],claim='uniform-derivative-envelope')
rows=[]
for changes,accepted in [({},True),({'p':'2','claim':'same-copy-trace'},False),({'p':'9/4','claim':'same-copy-trace'},True),({'claim':'independent-two-leg'},False),({'theta_interval':['0','1']},False),({'claim':'independent-two-leg','legs':['A','B']},True),({'p':'7/3'},False),({'a':True},False),({'derivative_order':True},False),({'a':'4/6'},False),({'a':'-0'},False),({'extra':1},False)]:
 z={**base,**changes}
 try:r=execute(z);ok=True
 except(ValueError,TypeError)as e:r={'reason':str(e)};ok=False
 assert ok==accepted,(z,r);rows.append({'input':z,'accepted':ok,'result':r})
try:json.loads('{"a":"2/3","a":"1"}',object_pairs_hook=unique_object)
except ValueError:duplicate_rejected=True
else:duplicate_rejected=False
assert duplicate_rejected
(D/'damping-probes-v1.json').write_text(json.dumps({'schema':'Theory397DampingProbes-v1','rows':rows,'duplicate_JSON_key_rejected':duplicate_rejected,'equal_checker_budget_evaluation':'Root owned; these companion receipts are one mathematical family.','automatic_promotions':0},indent=2)+'\n')
(D/'damping-changed-request-v1.json').write_text(json.dumps(base,indent=2)+'\n');print('strict damping probes',len(rows))
