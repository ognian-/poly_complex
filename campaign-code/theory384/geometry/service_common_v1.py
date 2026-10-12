import argparse,json,sys
from pathlib import Path
def main(run):
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 def pairs(ps):
  d={}
  for k,v in ps:
   if k in d:raise ValueError('duplicate field '+k)
   d[k]=v
  return d
 try:
  raw=Path(a.input).read_bytes()
  if len(raw)>100000:raise ValueError('maximum input size100000')
  x=json.loads(raw,object_pairs_hook=pairs)
  if type(x)is not dict:raise ValueError('JSON object required')
  out=run(x);code=0
 except(ValueError,TypeError,KeyError,ZeroDivisionError)as e:out=dict(status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2));return code
