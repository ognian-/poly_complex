"""Exact maximal coupling with lexical rational guards before Fraction allocation.

Append-only repair of the v1 parser; coupling mathematics and output unchanged.
Scientific, decimal, whitespace and signed inputs are rejected; each integer is
bounded by the100-character scalar cap. No random primitive is supplied."""
from fractions import Fraction as Q
from pathlib import Path
import json,argparse,re

def execute(z):
 if type(z)is not dict or set(z)!={'schema','p','q'}or z['schema']!='Theory413FiniteCouplingRequest-v1':raise ValueError('exactschema')
 p,q=z['p'],z['q']
 if any(type(a)is not list for a in [p,q])or not 1<=len(p)==len(q)<=81:raise ValueError('matching1..81laws')
 if any(type(x)is not str or len(x)>100 or re.fullmatch(r'(?:0|[1-9][0-9]*)(?:/[1-9][0-9]*)?',x) is None for a in [p,q]for x in a):raise ValueError('bounded nonnegative integer or integer/integer required')
 try:p,q=[[Q(x)for x in a]for a in [p,q]]
 except(ZeroDivisionError,ValueError):raise ValueError('invalidrational')
 if any(x<0 for x in p+q)or sum(p)!=1 or sum(q)!=1:raise ValueError('nonnegativeprobabilitysum1')
 n=len(p);a=[min(x,y)for x,y in zip(p,q)];tv=1-sum(a);J=[[Q(0)for _ in p]for _ in p]
 for i in range(n):
  J[i][i]=a[i]
  for j in range(n):
   if tv:J[i][j]+=(p[i]-a[i])*(q[j]-a[j])/tv
 assert [sum(r)for r in J]==p and [sum(J[i][j]for i in range(n))for j in range(n)]==q
 assert sum(J[i][i]for i in range(n))==1-tv
 return {'schema':'Theory413FiniteCouplingResponse-v1','status':'PASS','joint':[[str(x)for x in r]for r in J],'total_variation':str(tv),'maximum_equality_probability':str(1-tv),'law_equality':tv==0,'random_primitive_supplied':False,'native_composable':False,'automatic_promotions':0}

def main():
 a=argparse.ArgumentParser();a.add_argument('--input',required=True);p=a.parse_args()
 try:
  with Path(p.input).open('rb') as f:b=f.read(20001)
  if len(b)>20000:raise ValueError('inputbudget')
  def obj(items):
   d={}
   for k,v in items:
    if k in d:raise ValueError('duplicatekey')
    d[k]=v
   return d
  print(json.dumps(execute(json.loads(b,object_pairs_hook=obj))));return 0
 except(ValueError,TypeError,KeyError,OSError)as e:print(json.dumps({'status':'GUARD_REJECTED','reason':str(e)}));return 2
if __name__=='__main__':raise SystemExit(main())
