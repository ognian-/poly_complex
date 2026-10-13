"""Bounded duplicate-free JSON entry for the actual linking cycle evaluator."""
from pathlib import Path
import argparse,json,sys
from integral_linking_service_v1 import evaluate

def unique(pairs):
 d={}
 for k,v in pairs:
  if k in d:raise ValueError('Duplicate JSON key')
  d[k]=v
 return d
def bad(v):raise ValueError('Nonfinite JSON constant')
def main():
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  raw=Path(a.input).read_bytes()
  if len(raw)>2048:raise ValueError('Request exceeds2048bytes')
  z=json.loads(raw,object_pairs_hook=unique,parse_constant=bad)
  print(json.dumps(evaluate(z),sort_keys=True));return 0
 except (ValueError,TypeError,KeyError,IndexError,UnicodeError,RecursionError)as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));return 2
if __name__=='__main__':sys.exit(main())
