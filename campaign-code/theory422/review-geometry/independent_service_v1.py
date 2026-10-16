from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent
spec=importlib.util.spec_from_file_location('checked_service','campaign-code/theory422/geometry/moment_arity4_service_v1.py')
svc=importlib.util.module_from_spec(spec);spec.loader.exec_module(svc)
template={'receiver':'original-moment-cellular','coefficient_ring':'Q','arity':4,'g':'-3/2'}
rows=[]
for g in ['-3/2','5/3']:
    req=dict(template,g=g);ans=svc.compute(req)
    assert ans['status']=='PASS' and ans['identity_tests']==1296
    rows.append({'request':req,'response':ans})
for delta in [{'receiver':'unrelated-cellular'},{'coefficient_ring':'Z'},{'arity':5}]:
    req=dict(template,**delta)
    try:svc.compute(req)
    except ValueError as exc:rows.append({'request':req,'response':{'status':'REJECTED-GUARD','reason':str(exc)}})
    else:raise AssertionError('Missing guard rejection')
out={'status':'PASS','changed_valid_parameters':['-3/2','5/3'],'new_guard_tests':3,'rows':rows,'separately_callable':True,'native_composable':False,'automatic_promotions':0}
(D/'independent-service-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','new_valid_parameters':2,'new_guard_tests':3}))
