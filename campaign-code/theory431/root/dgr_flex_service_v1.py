"""Strict finite-profile exact construction of actual DGR elliptic curve maps."""
from pathlib import Path
import json,sys
from sage.all import *
PROFILES={'oneone':(1,1),'twofive':(2,5),'exceptional':(1,-2),'zeroone':(0,1)}
RECEIVER='actual-DGR-genus4-curve-four-retained-fibers'
def fail(reason):return dict(status='REFUSED',reason=reason,automatic_promotions=0)
def unique_pairs(items):
 out={}
 for k,v in items:
  if k in out:raise ValueError('Duplicate request field.')
  out[k]=v
 return out
def box(a):
 z=a.interval(ComplexIntervalField(192))
 return [[str(t.lower().exact_rational()),str(t.upper().exact_rational())]for t in [z.real(),z.imag()]]
def execute(req):
 if not isinstance(req,dict)or set(req)!={'schema','receiver','profile','map_pair'}:return fail('Exact request fields required.')
 if req['schema']!='Theory431DGRFlexInput-v1'or req['receiver']!=RECEIVER:return fail('Wrong schema or actual curve receiver.')
 if req['profile']not in PROFILES:return fail('Only four frozen actual smooth fibers are admitted.')
 pair=req['map_pair']
 if not isinstance(pair,list)or len(pair)!=2 or any(type(v)is not int or not 0<=v<4 for v in pair)or pair[0]>=pair[1]:return fail('Require two distinct increasing exact integer map indices.')
 hv,gv=map(QQ,PROFILES[req['profile']]);c3=9*gv/4;k=1/c3
 R=PolynomialRing(QQbar,'lambda');x=R.gen();f=c3*x**3-9*hv*x*x-6*x
 q=4*gv*gv*x**4+16*gv*hv*x**3-12*gv*x*x-3;roots=q.roots(multiplicities=False)
 assert len(roots)==4 and gv*(3*hv*hv+2*gv)!=0
 maps=[];rows=[]
 for i in pair:
  r=roots[i];b=QQ(4)*r/3;d=(4*(r+hv/gv)).sqrt()
  e=(b**3).sqrt()if d==0 else(3*b*b+QQ(8)/(3*gv))/(2*d)
  A=x+b;B=d*x+e;omega=c3*(-d*x+2*d*b-3*e)/6
  assert A**3-B**2==k*f and 3*f-A*f.derivative()==6*B*omega
  assert gcd(A,f).degree()==0 and gcd(B,f).degree()==0
  ri=r.interval(ComplexIntervalField(192))
  assert sum(ri.overlaps(v.interval(ComplexIntervalField(192)))for v in roots)==1
  if d!=0:assert not d.interval(ComplexIntervalField(192)).overlaps((-d).interval(ComplexIntervalField(192)))
  if d==0:assert not e.interval(ComplexIntervalField(192)).overlaps((-e).interval(ComplexIntervalField(192)))
  maps.append(dict(index=i,r_isolating_rectangle=box(r),d_isolating_rectangle=box(d),e_isolating_rectangle=box(e),
   exact_coefficient_relations=['4g²r⁴+16ghr³−12gr²−3=0','b=4r/3','d²=4(r+h/g)','2de=3b²+8/(3g)','e²=b³'],
   root_uniqueness_checked=True,constant_B_chart=bool(d==0),X='(lambda+b)/xi²',Y='(d*lambda+e)/xi³',degree=3,
   differential='(9g/4)*(-d*lambda+2*d*b-3*e)/6 * dlambda/xi^5'))
  rows.append([omega[0],omega[1]])
 assert matrix(QQbar,rows).rank()==2
 return dict(schema='Theory431DGRFlexOutput-v1',status='PASS',receiver=RECEIVER,profile=req['profile'],h=str(hv),g=str(gv),map_pair=pair,
  source='xi^6=(9g/4)lambda^3−9h lambda²−6lambda',target='E_k:Y²=X³−k',k=str(k),maps=maps,
  differential_span_rank=2,coefficient_encoding='Exact rational isolating rectangles plus displayed polynomial relations; approximation strings are not coefficient authority.',
  source_equations_checked=True,degree_argument='Three finite branchpoints contribute double poles to X, none at infinity; target X has degree2.',
  original_marking_supplied=False,native_composable=False,automatic_promotions=0,
  guards=['Actual curve maps at four retained fibers only.','No literal originalH1, surface-coordinate or arbitraryclass comparison.','Prym polarization and Gamma periods require the separate actual cross-trace checker.'])
if __name__=='__main__':
 try:
  p=Path(sys.argv[1]);assert p.stat().st_size<=4096;result=execute(json.loads(p.read_text(),object_pairs_hook=unique_pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError('Nonfinite value.'))))
 except (ValueError,KeyError,TypeError,AssertionError,IndexError)as e:result=fail('Malformed request or failed exact construction: '+str(e))
 print(json.dumps(result,indent=2))
