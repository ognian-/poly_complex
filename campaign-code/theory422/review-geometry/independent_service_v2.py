from sage.all import *
from pathlib import Path
import json,importlib.util
D=Path(__file__).parent
spec=importlib.util.spec_from_file_location('checked_service','campaign-code/theory422/review-geometry/moment_arity4_service_v2.py')
svc=importlib.util.module_from_spec(spec);spec.loader.exec_module(svc)
template={'receiver':'original-moment-cellular','coefficient_ring':'Q','arity':4,'g':'-3/2'}
rows=[]
for g in ['-3/2','5/3','1/7','-11/13']:
    req=dict(template,g=g);ans=svc.compute(req)
    assert ans['status']=='PASS' and ans['identity_tests']==1296
    rows.append({'request':req,'response':ans})
for delta in [{'receiver':'unrelated-cellular'},{'coefficient_ring':'Z'},{'arity':5}]:
    req=dict(template,**delta)
    try:svc.compute(req)
    except ValueError as exc:rows.append({'request':req,'response':{'status':'REJECTED-GUARD','reason':str(exc)}})
    else:raise AssertionError('Missing guard rejection')
for g in ['2','7']:
    req=dict(template,g=g);ans=svc.compute(req)
    assert ans['status']=='PASS'
    rows.append({'request':req,'response':ans,'reason':'Changed sign implementation warrants regression check'})
req=dict(template,g='0');ans=svc.compute(req)
assert ans['status']=='REJECTED-SUPPLIED-LOWER-OPERATIONS' and ans['nonzero_obstructions']==216
rows.append({'request':req,'response':ans,'reason':'Changed sign implementation warrants original obstruction regression'})
out={'status':'PASS','changed_valid_parameters':['-3/2','5/3','1/7','-11/13'],'new_guard_tests':3,'changed_dependency_regressions':3,'rows':rows,'separately_callable':True,'native_composable':False,'automatic_promotions':0}
(D/'independent-service-output-v2.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({'status':'PASS','new_valid_parameters':4,'new_guard_tests':3}))
