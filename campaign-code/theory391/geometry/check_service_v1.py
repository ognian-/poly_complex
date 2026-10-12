from pathlib import Path
import json,importlib.util
P=Path(__file__).parent
s=importlib.util.spec_from_file_location('service',P/'chow_projector_service_v1.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
base={'receiver':'C7xC11-relative','base':'Q','t':0,'transport':'identity','coefficient_ring':'Z','variance':'cohomological-pushforward','codimension':8}
out=[]
for name,delta in [('relative',{'base':'Z[1/154]'}),('changed-choice',{'base':'F3','t':3}),('quotient-integral',{'transport':'diagonal-order2-quotient'}),('quotient-rational',{'transport':'diagonal-order2-quotient','coefficient_ring':'Q'})]:
 q=base|delta;r=m.check(q);out.append({'name':name,'input':q,'result':r})
assert out[0]['result']['idempotent_with_requested_coefficients']
assert out[1]['result']['signed_curve_coefficients']==[17,-10]
assert not out[2]['result']['idempotent_with_requested_coefficients']
assert out[3]['result']['normalizing_coefficient']=='1/2'
for name,delta in [('bad-fibre',{'base':'F7'}),('unbound-CM15',{'receiver':'CM15'}),('wrong-variance',{'variance':'pullback'}),('wrong-dimension',{'codimension':7}),('bool-choice',{'t':True}),('float-choice',{'t':0.0})]:
 try:m.check(base|delta)
 except ValueError as e:out.append({'name':name,'rejected':True,'reason':str(e)})
 else:raise AssertionError(name)
(P/'service-validation-v1.json').write_text(json.dumps({'schema':'Theory391ServiceValidation-v1','status':'PASS','automatic_promotions':0,'checks':out},indent=2)+'\n')
print('PASS4positive/guarded cases and6 hostile receiver/coefficient/variance controls')
