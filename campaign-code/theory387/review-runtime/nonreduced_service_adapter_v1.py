"""Fixed-schema transport for the independently reviewed nonreduced checker."""
from pathlib import Path
import argparse,json,runpy,sys
R=Path(__file__).resolve().parents[3]

def run(d):
 m=runpy.run_path(str(R/'campaign-code/theory387/review-geometry/nonreduced_series_v2.py'))
 out=m['execute'](d)
 return dict(out,schema='Theory387NonreducedSeriesResult-v1',automatic_promotions=0,native_source_port=False)

if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);args=p.parse_args()
 try:
  raw=Path(args.input).read_bytes()
  if len(raw)>10000:raise ValueError('Input exceeds10000bytes')
  def pairs(xs):
   d={}
   for k,v in xs:
    if k in d:raise ValueError('Duplicate JSON key')
    d[k]=v
   return d
  def forbidden(x):raise ValueError('JSON float/nonfinite input rejected')
  d=json.loads(raw,object_pairs_hook=pairs,parse_float=forbidden,parse_constant=forbidden)
  out=run(d);print(json.dumps(out,sort_keys=True));sys.exit(0 if out['status']=='checked'else 2)
 except(ValueError,TypeError,KeyError,AssertionError,IndexError,OSError,RecursionError)as e:
  print(json.dumps(dict(schema='Theory387NonreducedSeriesResult-v1',status='guard-rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
