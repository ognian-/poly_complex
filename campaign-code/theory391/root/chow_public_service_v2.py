"""Strict file-input adapter for the bounded, written C7 x C11 receiver."""
from pathlib import Path
import sys,json,argparse
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'campaign-code/theory391/geometry'))
from chow_projector_service_v1 import check

def pairs(xs):
 d={}
 for k,v in xs:
  if k in d:raise ValueError('duplicate JSON key')
  d[k]=v
 return d

def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  b=Path(a.input).read_bytes()
  if len(b)>4000:raise ValueError('bounded input size')
  q=json.loads(b,object_pairs_hook=pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON')))
  if type(q)is not dict or q.get('schema')!='Theory391BoundedChowProjectorInput-v1':raise ValueError('Exact public input schema required')
  q=dict(q);q.pop('schema')
  out=check(q);out['status']='checked'
 except (ValueError,TypeError,KeyError,OSError) as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));return 2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':raise SystemExit(main())
