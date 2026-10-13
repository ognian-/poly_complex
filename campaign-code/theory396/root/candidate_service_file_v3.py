"""Bounded file adapter for independently reviewable Theory396 candidates."""
from pathlib import Path
import argparse,json,sys

def need(x,s):
 if not x:raise ValueError(s)
def unique(pairs):
 d={}
 for k,v in pairs:need(k not in d,'duplicate JSON key');d[k]=v
 return d

def main():
 p=argparse.ArgumentParser();p.add_argument('--service',required=True,choices=['af','bar','zeta']);p.add_argument('--input',required=True);a=p.parse_args()
 try:
  with open(a.input,'rb')as f:b=f.read(16385)
  need(len(b)<=16384,'input exceeds16384bytes')
  z=json.loads(b.decode('utf-8'),object_pairs_hook=unique)
  if a.service=='af':
   from actual_af_expectation_service_v1 import execute
  elif a.service=='bar':
   from concurrent_bar_service_v2 import execute
  else:
   from shifted_af_zeta_v1 import evaluate as execute
  out=execute(z);print(json.dumps(out,sort_keys=True));return 0
 except (ValueError,TypeError,KeyError,IndexError,UnicodeError,OSError,RecursionError)as e:
  print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0),sort_keys=True));return 2
if __name__=='__main__':sys.exit(main())
