"""Bounded advisory execution of declared typed actions; no atlas admission."""
import argparse,json,sys,runpy
from pathlib import Path
ROOT=Path(__file__).resolve().parents[4]
p=argparse.ArgumentParser();p.add_argument('--action',required=True);p.add_argument('--input',required=True);a=p.parse_args()
x=json.loads(Path(a.input).read_bytes())
try:
 if a.action in ('metric-profile','chain-cancellation','cm11-divisor-profile'):
  path=ROOT/'campaign-code/theory387/root';sys.path.insert(0,str(path))
  if a.action=='metric-profile':
   from metric_profile_service_v1 import profile
   y=profile(x)
  elif a.action=='chain-cancellation':
   from chain_metric_service_v1 import cancellation
   y=cancellation(x)
  else:
   from cm11_recipe_metric_v1 import construct
   y=construct(x)
 elif a.action in ('finite-ggc-source','finite-ggc-observer'):
  path=ROOT/'campaign-code/theory387/analytic';sys.path.insert(0,str(path))
  m=runpy.run_path(str(path/'stein_family_v1.py'));r=m['produce' if a.action=='finite-ggc-source' else 'observe']([x])
  if r['status']!='constructed':raise ValueError(r['value']['reason'])
  y=r['value']
 else:raise ValueError('Unknown literal action')
 print(json.dumps(dict(schema='Theory387AdvisoryActionResult-v1',status='checked',action=a.action,result=y,automatic_promotions=0),sort_keys=True))
except (ValueError,TypeError,KeyError,IndexError,AssertionError,ZeroDivisionError) as e:
 print(json.dumps(dict(schema='Theory387AdvisoryActionResult-v1',status='guard-rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
