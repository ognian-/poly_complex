from pathlib import Path
from fractions import Fraction as F
import json,copy,subprocess,sys
from five_scale_service_v1 import execute
D=Path(__file__).parent;c=json.load(open(D/'richer-family-certificate-v1.json'));base={'schema':'Theory398FiveScaleRequest-v1','receiver':'literal-time5-Thorin-versus-five-BetaPrime-5over2-1over2-scales','p1':str(sum(map(F,c['p1']))/2),'p2':str(sum(map(F,c['p2']))/2)};rows=[]
for i in [0,7,28,35,56,63]:
 cell=c['parameter_cells'][i];z={**base,'p1':str(sum(map(F,cell['p1']))/2),'p2':str(sum(map(F,cell['p2']))/2)};r=execute(z);assert r['parameter_cell']==i;rows.append({'input':z,'expected':'accept','output':r})
for patch in [{'p1':str(F(c['p1'][0])-F(1,10**10))},{'p2':str(F(c['p2'][1])+F(1,10**10))},{'p1':.1},{'p1':True},{'p1':'2/4'},{'p1':'-0'},{'schema':'wrong'},{'receiver':'BetaPrime-3-1'},{'fifth_inverse_scale':'26'},{'p1':'1/0'},{'p2':'9'*161}]:
 z={**base,**patch}
 try:r=execute(z)
 except(ValueError,ZeroDivisionError,TypeError)as e:r={'rejected':str(e)}
 else:raise AssertionError(z)
 rows.append({'input':z,'expected':'reject','output':r})
raws=['{"p1":"1","p1":"2"}','{"p1":NaN}','x'*2049,'[true]']
for raw in raws:
 p=subprocess.run([sys.executable,str(D/'five_scale_service_v1.py')],input=raw,text=True,capture_output=True);assert p.returncode!=0;rows.append({'raw_input_bound':raw[:80],'bytes':len(raw),'expected':'parserreject','returncode':p.returncode})
(D/'five-scale-probes-v1.json').write_text(json.dumps({'schema':'Theory398FiveScaleProbes-v1','rows':rows,'positive_changed_cells':6,'mathematical_guard_rejections':11,'parser_rejections':4,'companion_receipts_one_family':True,'automatic_promotions':0},indent=2)+'\n');(D/'five-scale-request-v1.json').write_text(json.dumps(base,indent=2)+'\n');print('five scale service',len(rows),'controls')
