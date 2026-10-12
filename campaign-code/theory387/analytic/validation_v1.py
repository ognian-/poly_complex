from pathlib import Path
import json,runpy,copy,sys,time,hashlib
P=Path(__file__).resolve().parent;sys.path.insert(0,str(P));rows=[]
# Changed inputs target a real parameter, while hostile inputs violate a literal public guard.
specs=[
 ('gamma','gamma_boost_v1.py',{'reciprocal_shape':96},{'reciprocal_shape':True}),
 ('cir','cir_zero_v1.py',{'duration':'1/100000','clock':'0'},{'clock':'-1/10'}),
 ('contact','contact_scaling_v1.py',{'time':'1/1024','kappa':'2'},{'receiver':'Robin-beta-positive'}),
 ('contact-critical','contact_critical_v1.py',{'delta':'1/256'},{'delta':'0'}),
 ('doeblin','geometric_doeblin_v1.py',{'q':'5/2'},{'receiver':'scalar-primitive'}),
 ('entropy','entropy_power_v1.py',{'exponent':'7/12'},{'exponent':'1'}),
 ('entropy-critical','entropy_logcritical_v1.py',{'logarithmic_power':'11/4'},{'logarithmic_power':'2'}),
 ('dirac','dirac_return_v1.py',{'radius':48},{'radius':25}),
 ('msde','stein_msde_v1.py',{'supports':['1','2','6']},{'weights':['1/2','1/2','1/2']}),
 ('history','history_square_v1.py',{'y':'7/4'},{'eta':'1/4'}),
 ('witt','witt_pro_v1.py',{'r':3},{'length':True}),
 ('triangle-positive','coupled_triangle_v1.py',{'amplitude':'1/768'},{'receiver':'full-depolarizer'}),
 ('crossline','crossline_square_v1.py',{}, {'eta':'1/4'}),
 ('native','native_lowering_v1.py',{'a':'1/96','b':'5/4'},{'source_law':'shared-bits'}),
 ('stein','stein_family_v1.py',{'checker_budget':1},{'question':'Guess the original continuous Thorin law from source'}),
 ('thorin','thorin_alpha_v1.py',{'x':'3/2'},{'alpha':'7/2'}),
]
for name,file,change,bad in specs:
 d=json.load(open(P/f'{name}-input-v1.json'));run=runpy.run_path(str(P/file))['run'];variants=[('primary',{}),('changed',change),('hostile',bad)]
 for role,delta in variants:
  inp=dict(d,**delta);f=P/f'validation-{name}-{role}-input-v1.json';f.write_text(json.dumps(inp,indent=2));begin=time.time()
  try:out=run(inp);out.setdefault('automatic_promotions',0);out.setdefault('native_ports',0);rejected=out['status']in('rejected','unsupported-question','no-path','guard-rejected');error=None
  except (ValueError,TypeError,KeyError)as e:out={'status':'rejected','reason':str(e),'automatic_promotions':0};rejected=True;error=type(e).__name__
  (P/f'validation-{name}-{role}-output-v1.json').write_text(json.dumps(out,indent=2));rows.append(dict(service=name,role=role,status=out['status'],expected_reject=role=='hostile',passed=(rejected==(role=='hostile')),elapsed_seconds=time.time()-begin,error_type=error,input=str(f.relative_to(P))))
  if role=='primary':(P/f'{name}-output-v1.json').write_text(json.dumps(out,indent=2))
  print(name,role,out['status'],rows[-1]['passed'],flush=True)
(P/'validation-results-v1.json').write_text(json.dumps({'rows':rows,'passed':all(r['passed']for r in rows),'source_implementation_panels':len(specs),'automatic_promotions':0},indent=2))
