from pathlib import Path
import json,sys,runpy,time
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P));v=json.load(open(P/'validation-results-v1.json'))
for name,file,role,changes in [('entropy','entropy_power_v1.py','changed',{'exponent':'7/12'}),('entropy','entropy_power_v1.py','hostile',{'exponent':'1'}),('witt','witt_pro_v1.py','changed',{'r':3})]:
 d=json.load(open(P/f'{name}-input-v1.json'));d.update(changes);(P/f'validation-{name}-{role}-input-v1.json').write_text(json.dumps(d,indent=2));t=time.time()
 try:o=runpy.run_path(str(P/file))['run'](d);rejected=False
 except (ValueError,TypeError,KeyError)as e:o={'status':'rejected','reason':str(e)};rejected=True
 o['automatic_promotions']=0;(P/f'validation-{name}-{role}-output-v1.json').write_text(json.dumps(o,indent=2))
 for r in v['rows']:
  if r['service']==name and r['role']==role:r.update(status=o['status'],passed=rejected==(role=='hostile'),elapsed_seconds=time.time()-t,error_type=None)
 print(name,role,o['status'],flush=True)
v['passed']=all(r['passed']for r in v['rows']);v['correction']='two harness parameter names corrected; no mathematical-code correction';(P/'validation-results-v1.json').write_text(json.dumps(v,indent=2))
