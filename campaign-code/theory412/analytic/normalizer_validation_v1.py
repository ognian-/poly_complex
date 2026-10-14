from pathlib import Path
import json
from regularized_normalizer_v1 import evaluate,psi,unique,R,C,QQ
D=Path(__file__).resolve().parent
base=dict(schema='Theory412RegularizedNormalizerRequest-v1',receiver='original-k1-r2-clock',u='1/4',a='3/2',absolute_error='1/100')
changed=evaluate(base);(D/'normalizer-changed-output-v1.json').write_text(json.dumps(changed,indent=2)+'\n')
req=dict(base,u='1/2',a='1');control=evaluate(req);exact=1-(-QQ(1)/2*psi(C(1))).exp().real();assert R(control['value_ball']).overlaps(exact)
control['independent_a1_formula_ball']=str(exact);control['independent_a1_overlap']=True;(D/'normalizer-integer-control-output-v1.json').write_text(json.dumps(control,indent=2)+'\n')
hostiles=[]
for label,alter in [('wrongreceiver',{'receiver':'Gamma-fit'}),('oldschema',{'schema':'Theory411SelectedNormalizerRequest-v1'}),('u0',{'u':'0'}),('uout',{'u':'1/5'}),('a0',{'a':'0'}),('bool',{'u':True}),('noncanonical',{'u':'2/4'}),('unknownkey',{'extra':1}),('workbudget',{'u':'1/4','absolute_error':'1/10000000'})]:
 try:evaluate(dict(base,**alter));raise AssertionError(label+' accepted')
 except ValueError as e:hostiles.append(dict(label=label,status='REJECT',reason=str(e)))
try:json.loads('{"u":"1/2","u":"3/2"}',object_pairs_hook=unique);raise AssertionError('duplicate accepted')
except ValueError as e:hostiles.append(dict(label='duplicate',status='REJECT',reason=str(e)))
# Check the new exact tail majorant on actual complex points, independent from quadrature.
checks=[]
for u,t in [(QQ(1)/4,QQ(8)),(QQ(1)/2,QQ(32)),(QQ(3),QQ(17))]:
 z=C(QQ(1)/8,-t);m=u/2;K=R(QQ(3)/4)**(-m)*(-u*R.euler_constant()).exp();err=abs((-u*psi(z)).exp()-K*z**(-m));bound=K*u/(QQ(3)/4)*abs(z)**(-m-1);assert err.upper()<bound.lower();checks.append(dict(u=str(u),t=str(t),error_ball=str(err),bound_ball=str(bound)))
out=dict(schema='Theory412RegularizedNormalizerValidation-v1',status='PASS',automatic_promotions=0,changed_valid=changed,independent_control=control,hostile_checks=hostiles,complex_remainder_checks=checks,public_invocation='./campaign-code/theory361/run-python.sh campaign-code/theory412/analytic/regularized_normalizer_v1.py campaign-code/theory412/analytic/normalizer-small-u-input-v1.json',native_composable=False)
(D/'normalizer-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS newnormalizer changedu1/4, a1control,10hostiles')
