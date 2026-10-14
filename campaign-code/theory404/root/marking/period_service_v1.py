"""Strict bounded integer combinations of certified ORIGINAL Pham periods."""
from pathlib import Path
from fractions import Fraction as F
from hashlib import sha256
import argparse,json
D=Path(__file__).parent
DATA=D/'period-rectangle-data-v1.json'
EXPECTED='5dc9de107e97b18ecf0882a91c72248712679793ee0da9a016da2b3511c7896b'
def need(ok,message):
 if not ok:raise ValueError(message)
def strict_pairs(pairs):
 d={}
 for k,v in pairs:
  need(k not in d,'duplicate JSON key');d[k]=v
 return d
def parse(path):
 b=Path(path).read_bytes();need(len(b)<=16384,'input too large')
 return json.loads(b,object_pairs_hook=strict_pairs,parse_constant=lambda x:(_ for _ in ()).throw(ValueError('nonfinite JSON number')))
def scale(n,iv):
 a,b=map(F,iv);return (n*a,n*b)if n>=0 else(n*b,n*a)
def add(a,b):return(a[0]+b[0],a[1]+b[1])
def product(a,b):
 v=[x*y for x in a for y in b];return(min(v),max(v))
def solve(q):
 need(type(q)is dict and set(q)=={'schema','receiver','coefficients'},'exact request keys required')
 need(q['schema']=='Theory404OriginalPhamPeriodRequest-v1','wrong schema')
 need(q['receiver']=='Theory396-ordered-integral-complement-K-positive-Pham','wrong original marking')
 v=q['coefficients'];need(type(v)is list and len(v)==16,'sixteen integer coefficients required')
 need(all(type(n)is int and abs(n)<=1000000 for n in v),'bounded integers required')
 b=DATA.read_bytes();need(sha256(b).hexdigest()==EXPECTED,'certified rectangle data changed');d=json.loads(b)
 re=im=(F(0),F(0))
 for n,row in zip(v,d['period_rectangles']):re=add(re,scale(n,row['real']));im=add(im,scale(n,row['imag']))
 fac=tuple(map(F,d['correspondence_factor']));cre=product(fac,re);cim=product(fac,im)
 excludes=lambda a:a[1]<0 or a[0]>0
 nonzero=excludes(re)or excludes(im)
 status='ZERO-INPUT' if not any(v) else ('CERTIFIED-NONZERO-PERIOD' if nonzero else 'UNRESOLVED-ENCLOSURE')
 exact=[sum(v[i]*d['Pham_basis'][i][j] for i in range(16)) for j in range(20)]
 return dict(schema='Theory404OriginalPhamPeriodResponse-v1',status=status,automatic_promotions=0,original_twenty_integer_pham_coefficients=exact,period=dict(real=list(map(str,re)),imag=list(map(str,im))),correspondence_push_period=dict(real=list(map(str,cre)),imag=list(map(str,cim))),hodge_11_excluded=nonzero,rational_betti_correspondence_matrix=False,integral_saturation=False,original_marking_retained=True,source=d['provenance'],authority='Certified numerical enclosure with exact rational linear-combination arithmetic; target period uses the established correspondence identity. No numerical zero becomes a rational Hodge kernel.')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--input',required=True);a=p.parse_args()
 try:print(json.dumps(solve(parse(a.input)),sort_keys=True))
 except (ValueError,TypeError,KeyError,OverflowError)as e:print(json.dumps(dict(status='rejected',reason=str(e),automatic_promotions=0)));raise SystemExit(2)
