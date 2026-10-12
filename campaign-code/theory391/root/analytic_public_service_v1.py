"""Public result envelopes; the two original finite computations are unchanged."""
import sys,json,argparse
from pathlib import Path
R=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(R/'campaign-code/theory391/analytic'))
from joint_gamma_v1 import load,run as gamma

def execute(d):
 if type(d)is not dict:raise ValueError('object input required')
 if d.get('schema')=='Theory391SharedGamma-v1':out=gamma(d)
 elif d.get('schema')=='Theory391CanonicalPB-v1':
  from canonical_pb_v1 import run
  out=run(d)
 else:raise ValueError('exact registered schema required')
 return dict(out,schema=d['schema'].replace('-v1','Result-v1'),automatic_promotions=0,native_composable=False,native_source_port=False)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:
  if Path(a.input).stat().st_size>4000:raise ValueError('bounded input size')
  out=execute(load(a.input))
 except (ValueError,TypeError,KeyError,ZeroDivisionError,OSError) as e:
  print(json.dumps(dict(status='guard-rejected',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
 print(json.dumps(out,sort_keys=True))
