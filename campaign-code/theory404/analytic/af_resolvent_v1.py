"""Qualified exact resolvent on full finite stages of the actual403 AF algebra."""
from pathlib import Path
from fractions import Fraction as F
import json,argparse,sys,hashlib
ROOT=Path(__file__).resolve().parents[3]
SOURCE='campaign-code/theory403/root-cantor/af-intertwining-v1.json'
def execute(x):
 if type(x)is not dict or set(x)!={'schema','depth','rates','s','receiver'}:raise ValueError('exact request fields required')
 if x['schema']!='Theory404AFResolventRequest-v1' or x['receiver']!='t403-full-simple-AF-stages':raise ValueError('wrong receiver or schema')
 n=x['depth'];rs=x['rates']
 if type(n)is not int or not 1<=n<=4 or type(rs)is not list or len(rs)!=n:raise ValueError('depth1..4 andone rate peractualstage required')
 if any(type(v)is not str or len(v)>80 for v in rs+[x['s']]):raise ValueError('bounded rational strings required')
 rates=[F(v)for v in rs];s=F(x['s'])
 if not 0<s<=100 or not 0<rates[0]or any(rates[i]>rates[i+1]for i in range(n-1))or any(r>10**12 for r in rates):raise ValueError('positive s and positive increasing bounded rates required')
 p=ROOT/SOURCE;st=json.loads(p.read_bytes())['stages'][:n];dims=[1]+[z['cylinders']*z['matrix_size']**2 for z in st]
 a=[F(1)]+[1/(1+s*r)for r in rates]+[F(0)];weights=[a[i]-a[i+1]for i in range(n+1)]
 assert all(w>=0 for w in weights)and sum(weights)==1
 trace=F(1)+sum((dims[i]-dims[i-1])*a[i]for i in range(1,n+1))
 return dict(schema='Theory404AFResolventResponse-v1',status='PASS',automatic_promotions=0,receiver=x['receiver'],depth=n,rates=list(map(str,rates)),s=str(s),conditional_expectation_weights=list(map(str,weights)),actual_L2_dimensions=dims,exact_Hilbert_resolvent_trace=str(trace),normalized_algebra_trace_of_identity='1',first_matrix_unit_eigenvalue=str(a[1]),source=dict(path=SOURCE,sha256=hashlib.sha256(p.read_bytes()).hexdigest()),native_composable=False,guards=['Fullnoncommutative stage expectations; notoldcylinder-onlyexpectations.','Specified rates do not identify originalGamma/PBclock.','Hilberttrace differs from normalized algebra trace; no F2equivariance.'])
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);args=ap.parse_args()
 try:
  b=Path(args.input).read_bytes()
  if len(b)>4096:raise ValueError('inputtoo large')
  def strict(pairs):
   d={}
   for k,v in pairs:
    if k in d:raise ValueError('duplicateJSONkey')
    d[k]=v
   return d
  out=execute(json.loads(b,object_pairs_hook=strict))
 except (ValueError,TypeError,KeyError,OSError,ZeroDivisionError)as e:print(json.dumps(dict(status='GUARD_REJECTED',error=str(e),automatic_promotions=0)));return2=2;return return2
 print(json.dumps(out,sort_keys=True));return 0
if __name__=='__main__':sys.exit(main())
