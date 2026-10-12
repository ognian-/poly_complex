"""Reviewed strict CLI around sealed Theory387 analytic mechanisms; no native promotion."""
from pathlib import Path
import argparse, json, sys, runpy, hashlib
ROOT=Path(__file__).resolve().parents[3]
PRIMARY=ROOT/'campaign-code/theory387/analytic'
HERE=Path(__file__).resolve().parent

def parse(path):
 raw=Path(path).read_bytes()
 if len(raw)>4_000_000: raise ValueError('input exceeds four megabytes')
 def pairs(xs):
  out={}
  for k,v in xs:
   if k in out: raise ValueError('duplicate JSON key: '+k)
   out[k]=v
  return out
 def forbidden(x): raise ValueError('JSON floating/nonfinite literals forbidden; use exact rational strings')
 d=json.loads(raw,object_pairs_hook=pairs,parse_float=forbidden,parse_constant=forbidden)
 def walk(x):
  if type(x) is bool: raise ValueError('boolean is not a typed numeric input')
  if isinstance(x,dict):
   for v in x.values():walk(v)
  elif isinstance(x,list):
   for v in x:walk(v)
  elif isinstance(x,str) and len(x)>1000: raise ValueError('bounded strings required')
 walk(d);return d

def run(service,d):
 contracts=json.loads((PRIMARY/'callable-contracts-v1.json').read_text())['contracts']
 selected=[c for c in contracts if c['id']==service]
 if len(selected)!=1:raise ValueError('unknown reviewed analytic service')
 if service.endswith('-msde'):
  from fractions import Fraction
  if len(set(map(Fraction,d['dampings'])))!=3:raise ValueError('three distinct positive dampings required')
 if service.endswith('-stein'):
  f=d.get('source',{}).get('families')
  if not isinstance(f,list) or len(f)!=2 or not all(isinstance(x,str) and x for x in f) or len(set(f))!=2:raise ValueError('exactly two named disjoint source families required')
 sys.path.insert(0,str(PRIMARY))
 return runpy.run_path(str(ROOT/selected[0]['implementation']['path']))['run'](d)

if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--service',required=True);a.add_argument('--input',required=True);v=a.parse_args()
 try:
  output=run(v.service,parse(v.input));output.update(schema='Theory387ReviewedAnalyticServiceResult-v1',automatic_promotions=0,native_ports=0,reviewed_adapter='Theory387FreshAnalyticStrictAdapter-v1')
  print(json.dumps(output,indent=2));sys.exit(0)
 except (ValueError,TypeError,KeyError,ZeroDivisionError,OverflowError) as e:
  print(json.dumps({'schema':'Theory387ReviewedAnalyticServiceResult-v1','status':'rejected','reason':str(e),'automatic_promotions':0,'native_ports':0}));sys.exit(2)
