import json,hashlib,copy
from pathlib import Path
from trace_service_v1 import checked_instance
D=Path(__file__).parent;p=json.load(open(D/'trace-strict-input-v1.json'));positive=checked_instance(p)
hostiles=[]
for desc,patch in [('unknownreceiver',{'receiver':'physical'}),('numericfloat',{'t':{'real':1.5,'imag':'0'}}),('precisionbool',{'absolute_bits':True}),('precisioncap',{'absolute_bits':201}),('pole',{'t':{'real':'1','imag':'0'}}),('compactbudget',{'t':{'real':'11','imag':'0'}}),('untrustedexpression',{'t':{'real':'__import__("os")','imag':'0'}}),('extrafield',{'native':True})]:
 bad=copy.deepcopy(p);bad.update(patch)
 try:checked_instance(bad)
 except ValueError as e:hostiles.append({'case':desc,'input':bad,'status':'rejected','reason':str(e)})
 else:raise AssertionError('hostileaccepted'+desc)
(D/'trace-strict-validation-v1.json').write_text(json.dumps({'schema':'Theory394TraceStrictValidation-v1','positive':positive,'hostile':hostiles,'implementation_sha256':hashlib.sha256((D/'trace_service_v1.py').read_bytes()).hexdigest(),'automatic_promotions':0,'native_composition':False},indent=2)+'\n');print('freshpositive and8hostilechecks passed')
