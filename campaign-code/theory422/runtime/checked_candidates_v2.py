"""Strict repaired separately callable422 candidate envelope; v2 exact moment signs. No native Source cast.

Pinned local dependencies are checked before and after execution. This does
not assert an atomic repository/package snapshot or permanent mutation history.
"""
from common422_v1 import *
from fractions import Fraction
import re,sys
SPECS={
 'ns-differential':('campaign-code/theory422/root/ns_differential_recipe_v1.py','construct'),
 'octic-family':('campaign-code/theory422/root/octic_family_recipe_v2.py','construct'),
 'moment-arity4':('campaign-code/theory422/review-geometry/moment_arity4_service_v2.py','compute'),
 'fractional-reciprocal':('campaign-code/theory422/analytic/fractional_reciprocal_v1.py','evaluate'),
 'gem-interval':('campaign-code/theory422/analytic/gem_interval_stop_v1.py','evaluate')}
def rat(q):
 if type(q)is not str or not re.fullmatch(r'-?(0|[1-9][0-9]*)(/[1-9][0-9]*)?',q):raise ValueError('canonical rational string required')
 z=Fraction(q)
 if str(z)!=q or abs(z.numerator)>10**8 or z.denominator>10**9:raise ValueError('bounded reduced rational required')
 return z
def unique(pairs):
 out={}
 for k,v in pairs:
  if k in out:raise ValueError('duplicate JSON key')
  out[k]=v
 return out
def reject_constant(x):raise ValueError('nonfinite JSON constant')
def compute(service,req):
 if type(req)is not dict or set(req)!={'schema','service','parameters'} or req['schema']!='Theory422CheckedServiceRequest-v1' or req['service']!=service or service not in SPECS:raise ValueError('exact candidate service envelope required')
 q=req['parameters']
 if type(q)is not dict:raise ValueError('parameters object required')
 if service=='moment-arity4':
  if set(q)!={'receiver','coefficient_ring','g','arity'} or type(q['arity'])is not int:raise ValueError('exact moment keys and integer arity required')
  rat(q['g'])
 if service=='gem-interval':rat(q.get('global_error'))
 if service=='ns-differential':
  if type(q.get('coefficients'))is not list:raise ValueError('coefficient vector required')
  for v in q['coefficients']:rat(v)
 if service=='octic-family':
  for k in ['r','s']:rat(q.get(k))
 deps=read(D/'candidate-dependencies-v2.json')['services'][service]
 for p in deps:checked(p)
 mod=module(SPECS[service][0],'candidate_'+service.replace('-','_'))
 result=getattr(mod,SPECS[service][1])(q)
 for p in deps:checked(p)
 return dict(schema='Theory422CheckedCandidateResponse-v2',service=service,status='CHECKED-INSTANCE' if result.get('status','PASS')=='PASS' else result.get('status'),output=result,request_sha256=sha256(canonical(req)).hexdigest(),local_dependency_pins=deps,native_composable=False,automatic_promotions=0,authority='Candidate checked instance; root mathematical and public registry admission are separate',snapshot_boundary='Known local files checked before and after; external package atomicity and permanent A-B-A history are not certified')
if __name__=='__main__':
 try:
  if len(sys.argv)!=3:raise ValueError('service and input path required')
  raw=Path(sys.argv[2]).read_bytes()
  if len(raw)>100000:raise ValueError('input byte budget exceeded')
  req=json.loads(raw,object_pairs_hook=unique,parse_constant=reject_constant)
  print(json.dumps(compute(sys.argv[1],req),sort_keys=True,indent=2))
 except (ValueError,TypeError,KeyError,ZeroDivisionError) as e:
  print(json.dumps(dict(status='REJECTED',reason=str(e),automatic_promotions=0,native_composable=False)));raise SystemExit(2)
