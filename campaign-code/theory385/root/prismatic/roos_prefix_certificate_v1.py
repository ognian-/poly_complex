"""Finite oracle-free monomial controls for a retained infinite coset recursion."""
from fractions import Fraction as F
import json,sys

def add(a,b):
 c=dict(a)
 for k,v in b.items():c[k]=(c.get(k,0)+v)%3
 return {k:v for k,v in c.items() if v}
def neg(a):return {k:-v%3 for k,v in a.items()}
def val(a):return min(a) if a else None
def contains(x,d,beta):
 v=val(add(x,neg(d)));return v is None or v>=beta

def certificate(request):
 if set(request)!={'r','row','depth'}:raise ValueError('exact fields r,row,depth required')
 r,j,n=(request[k] for k in ['r','row','depth'])
 if any(type(v)is not int for v in [r,j,n]) or not 1<=r<=6 or j not in [0,1] or not 1<=n<=48:raise ValueError('literal bounded integer inputs required')
 beta=F(0);thresholds=[]
 for s in range(300):
  beta+=F(r-((s+j)%2),3**s)
  if not thresholds or beta>thresholds[-1]:thresholds.append(beta)
  if len(thresholds)>=n+1:break
 alpha=F(12*r-3-6*j,8);assert thresholds[-1]<alpha
 x={};cosets=[];excluded=[];rows=[]
 for k in range(n):
  lo,hi=thresholds[k:k+2];assert lo<hi
  # A specified finite list; not represented as a full dense enumeration of C3-flat.
  d={} if k==0 else {F(k%3):1,(lo+hi)/2:2}
  z={lo:1};y=x if not contains(x,d,hi) else add(x,z)
  assert not contains(y,d,hi) and contains(x,y,lo)
  for old,b in cosets:assert contains(old,y,b)
  for old,b in excluded:assert not contains(y,old,b)
  cosets.append((y,hi));excluded.append((d,hi));x=y
  rows.append(dict(stage=k,previous_threshold=str(lo),new_threshold=str(hi),center=[[str(e),c] for e,c in sorted(x.items())],excluded=[[str(e),c] for e,c in sorted(d.items())]))
 return dict(schema='CMReducedSolidPrefixCertificate-v1',status='finite-prefix-checked',request=request,alpha=str(alpha),steps=rows,checks=sum(range(1,n+1))*2,automatic_promotions=0,native_ports=0,infinite_nonvanishing_certified=False,actual_C3_enumeration_executed=False,authority='Exact characteristic3 monomial prefix model of the written valued-field recursion; infinite C3-flat realization uses retained enumeration and valuation oracle in the proof.')
if __name__=='__main__':
 try:
  q=json.load(open(sys.argv[1])) if len(sys.argv)==2 else json.load(sys.stdin)
  print(json.dumps(certificate(q),indent=2,sort_keys=True))
 except (ValueError,TypeError,KeyError,OSError,json.JSONDecodeError) as e:
  print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)));sys.exit(2)
