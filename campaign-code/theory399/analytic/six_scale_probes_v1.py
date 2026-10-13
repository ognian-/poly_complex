from pathlib import Path
from fractions import Fraction as F
import json,copy,subprocess,sys
from six_scale_service_v1 import execute,parse
D=Path(__file__).parent;c=json.load(open(D/'six-scale-certificate-v1.json'));bounds=[list(map(F,v))for v in c['parameter_rectangle']]
base={'schema':'Theory399SixScaleRequest-v1','receiver':'literal-time5-Thorin-six-positive-BetaPrime-scales'}
valid=[]
for q in [F(0),F(1,7),F(1,3),F(2,3),F(6,7),F(1)]:
 req={**base,**{k:str(a+q*(b-a))for k,(a,b)in zip(c['parameter_names'],bounds)}};res=execute(req);valid.append({'input':req,'output':res})
req=valid[2]['input'];(D/'six-scale-request-v1.json').write_text(json.dumps(req,indent=2)+'\n')
changes=[('schema','bad'),('receiver','five-scales'),('half','0'),('p1','1'),('p2','-1'),('half','2/4'),('p1',True),('p2',1.2),('half','01'),('p2','0/1')];host=[]
for k,v in changes:
 z={**req,k:v}
 try:execute(z);raise AssertionError('hostile accepted')
 except ValueError as e:host.append({'input':z,'rejection':str(e)})
for label,z in [('missing',{k:v for k,v in req.items()if k!='half'}),('extra',{**req,'native':True})]:
 try:execute(z);raise AssertionError('hostile accepted')
 except ValueError as e:host.append({'label':label,'rejection':str(e)})
parser=[]
for raw in [b'{"a":1,"a":2}',b'{"x":NaN}',b'{"x":Infinity}',b' '*2049]:
 try:parse(raw);raise AssertionError('parser hostile accepted')
 except ValueError as e:parser.append({'input':raw[:80].decode(),'rejection':str(e)})
proc=subprocess.run([sys.executable,str(D/'six_scale_service_v1.py')],input=json.dumps(req),text=True,capture_output=True,check=True);public=json.loads(proc.stdout);assert public==execute(req)
out={'schema':'Theory399SixScalePublicProbes-v1','changed_valid':valid,'hostile':host,'parser_hostile':parser,'public_invocation':'python campaign-code/theory399/analytic/six_scale_service_v1.py < campaign-code/theory399/analytic/six-scale-request-v1.json','public_output':public,'native_composition':False,'automatic_promotions':0};(D/'six-scale-probes-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('changed6 hostiles12 parser4 publicCLI passes')
