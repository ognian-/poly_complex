"""Strict transport for four reviewed finite analytic receivers; no native composition."""
from pathlib import Path
import argparse,json,runpy,sys
from fractions import Fraction
ROOT=Path(__file__).resolve().parents[3]
SCHEMA='Theory389AnalyticCheckedResult-v1'
MODES={'cantor','weighted','heisenberg','thorin'}
def parse(raw):
 if type(raw)is not bytes or len(raw)>4000000:raise ValueError('bounded input bytes')
 def pairs(items):
  d={}
  for k,v in items:
   if k in d:raise ValueError('duplicate JSON key')
   d[k]=v
  return d
 def forbidden(x):raise ValueError('use exact rational strings, not JSON floating/nonfinite values')
 return json.loads(raw,object_pairs_hook=pairs,parse_float=forbidden,parse_constant=forbidden)
def run(mode,raw):
 if mode not in MODES:raise ValueError('unknown analytic mode')
 obj=parse(raw)
 if type(obj)is not dict:raise ValueError('receiver object required')
 def rational_field(v):
  if type(v)is not str or not 1<=len(v)<=64:raise ValueError('bounded exact rational string required')
  return Fraction(v)
 fields={'cantor':['p'],'weighted':['probability','shape'],'heisenberg':[],'thorin':['clock','cut','low']}[mode]
 for field in fields:
  if field not in obj:raise ValueError('missing rational field '+field)
  rational_field(obj[field])
 if mode=='heisenberg':
  modes=obj.get('modes')
  if type(modes)is not list or not 1<=len(modes)<=64 or any(type(pair)is not list or len(pair)!=2 or any(type(n)is not int or abs(n)>1000000 for n in pair) for pair in modes):raise ValueError('1..64 bounded integral character pairs required')
 if mode=='thorin':
  cs=obj.get('c_values')
  if type(cs)is not list or not 1<=len(cs)<=8 or any(not 0<rational_field(c)<=128 for c in cs):raise ValueError('1..8 positive parameters at most128')
  if not 0<rational_field(obj['clock'])<=128 or not Fraction(1,2**64)<=rational_field(obj['low'])<1 or not 1<rational_field(obj['cut'])<=128:raise ValueError('bounded clock and quadrature range')
 mod=runpy.run_path(str(ROOT/'campaign-code/theory389/analytic/checks_v1.py'))
 result=mod[mode](obj)
 if type(result)is not dict:raise RuntimeError('checker output is not an object')
 if 'schema'in result:result['underlying_output_schema']=result['schema']
 return dict(result,schema=SCHEMA,automatic_promotions=0,native_ports=0,transport='Theory389AnalyticCheckedTransport-v1')
def main():
 p=argparse.ArgumentParser();p.add_argument('--mode',required=True,choices=sorted(MODES));p.add_argument('--input',required=True);a=p.parse_args()
 try:out=run(a.mode,Path(a.input).read_bytes());code=0
 except (ValueError,ZeroDivisionError)as e:out={'schema':SCHEMA,'status':'guard-rejected','reason':str(e),'automatic_promotions':0,'native_ports':0};code=2
 print(json.dumps(out,sort_keys=True,allow_nan=False));return code
if __name__=='__main__':raise SystemExit(main())
