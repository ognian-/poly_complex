from pathlib import Path
from hashlib import sha256
import json,importlib.util,sys,copy,time
ROOT=Path.cwd(); D=ROOT/'campaign-code/theory422'; OUT=D/'review-runtime'
sys.path.insert(0,str(D/'runtime'))
def pin(p):
 p=Path(p); p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def module(p,n):
 spec=importlib.util.spec_from_file_location(n,p);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m);return m
checks=[]
def check(name,cond,**extra):
 checks.append(dict(name=name,passed=bool(cond),**extra));assert cond,name
pins=[];mismatches=[];pin_cache={}
def scan(x):
 if isinstance(x,dict):
  if set(['path','bytes','sha256'])<=set(x):
   try:
    actual=pin_cache.get(x['path'])
    if actual is None:
     actual=pin(x['path']);actual['path']=x['path'];pin_cache[x['path']]=actual
    ok=all(actual[k]==x[k]for k in ['path','bytes','sha256'])
   except Exception as e:ok=False;actual=str(e)
   pins.append(x)
   if not ok:mismatches.append(dict(record=x,actual=actual))
  for v in x.values():scan(v)
 elif isinstance(x,list):
  for y in x:scan(y)
seal=json.loads((D/'runtime/seal-v1.json').read_text());scan(seal)
for r in seal['files']:
 p=ROOT/r['path']
 if p.suffix=='.json':scan(json.loads(p.read_text()))
(OUT/'pin-audit-v1.json').write_text(json.dumps(dict(pins=len(pins),unique_paths=len(set(r['path']for r in pins)),mismatches=mismatches),indent=2)+'\n')
check('Runtime seal and nested exact refs',not mismatches,count=len(pins),unique_paths=len(set(r['path']for r in pins)),mismatches=mismatches)
rt=module(D/'runtime/checked_candidates_v1.py','independent_runtime');base=json.loads((D/'runtime/base-requests-v1.json').read_text())['changed'];results={}
# New inputs differ from the sealed base and changed examples.
ns=copy.deepcopy(base['ns-differential']);ns['coefficients']=[str((-1 if i%2 else 1)*(i+2))+'/7' if (i+2)%7 else str((-1 if i%2 else 1)*((i+2)//7)) for i in range(len(ns['coefficients']))]
# use fractions to guarantee canonical coefficients
from fractions import Fraction
ns['coefficients']=[str(Fraction((-1 if i%2 else 1)*(i+2),7))for i in range(len(ns['coefficients']))]
octq=dict(base['octic-family'],r='7/11',s='-5/13',sigma=-1,tau=1)
fr=dict(base['fractional-reciprocal'],u='7/3',a='2/5',s_real='0',s_imag='1/3',absolute_error='1/10000')
gem=copy.deepcopy(base['gem-interval']);gem['prefixes'][0][0]+=12345
for service,q in [('ns-differential',ns),('octic-family',octq),('fractional-reciprocal',fr),('gem-interval',gem)]:
 st=time.time();req=dict(schema='Theory422CheckedServiceRequest-v1',service=service,parameters=q);res=rt.compute(service,req);results[service]=dict(request=req,response=res,seconds=time.time()-st);check(service+' changed checked instance',res['status']=='CHECKED-INSTANCE' and res['native_composable'] is False and res['automatic_promotions']==0)
 for mutation,label in [(dict(q,receiver='unprovided-receiver'),'receiver'),(dict(q,unprovided_cast=True),'extra-key')]:
  try:rt.compute(service,dict(req,parameters=mutation));rejected=False
  except (ValueError,TypeError,KeyError):rejected=True
  check(service+' rejects '+label,rejected)
# Check differential by direct sum, independent of constructor coefficients.
import sympy as S
x=S.Symbol('v'); rr=json.loads((D/'root/ns-elliptic-rr-output-v2.json').read_text());b=next(z for z in rr['blocks']if (z['epsilon'],z['s_exponent'],z['p_exponent'])==(ns['epsilon'],ns['j'],ns['k']))
p=lambda y:S.sympify(y.replace('^','**'),locals={'v':x});r=results['ns-differential']['response']['output']
for f in ['a','b']:
 expected=sum(S.Rational(c)*p(z[f])for c,z in zip(ns['coefficients'],b['basis']));check('NS independently sums '+f,S.expand(p(r[f])-expected)==0)
# New octic version binds the repaired proof, keeps exact arithmetic.
oct2=module(D/'root/octic_family_recipe_v2.py','new_octic').construct(octq);results['octic-v2']=dict(request=octq,response=oct2)
check('Octic v2 operative proof bound',oct2['proof']==pin(D/'root/octic-family-derivation-v2.md'))
check('Octic v2 arithmetic unchanged',oct2['bounds']==results['octic-family']['response']['output']['bounds'])
bounds=oct2['bounds'];r,s=map(Fraction,[octq['r'],octq['s']]);check('Octic rational degree',Fraction(bounds['absolute_rational_degree_at_most'])==112*max(abs(r),abs(s)))
check('Octic clearing denominator',bounds['clears_every_displayed_coefficient']==2**19*143)
# Expose old service bug and independently test append-only corrected service.
mo=dict(base['moment-arity4'],g='5/3');oldfailed=False
try:rt.compute('moment-arity4',dict(schema='Theory422CheckedServiceRequest-v1',service='moment-arity4',parameters=mo))
except AssertionError:oldfailed=True
check('Original moment v1 fails legitimate non-dyadic rational',oldfailed)
newmoment=module(D/'review-geometry/moment_arity4_service_v2.py','new_moment')
for g in ['5/3','-7/5','0']:
 res=newmoment.compute(dict(mo,g=g));results['moment-'+g]=res
 check('Repaired moment '+g,res['status']==('REJECTED-SUPPLIED-LOWER-OPERATIONS'if g=='0'else'PASS'))
# Fractional law conjugation on pure imaginary axis, with independently repeated quadrature.
conj=rt.compute('fractional-reciprocal',dict(schema='Theory422CheckedServiceRequest-v1',service='fractional-reciprocal',parameters=dict(fr,s_imag='-1/3')));results['fractional-conjugate']=conj
z=results['fractional-reciprocal']['response']['output'];zz=conj['output']
def overlap(a,b):return max(a[0],b[0])<=min(a[1],b[1])
r1=list(map(Fraction,z['real_interval']));r2=list(map(Fraction,zz['real_interval']));i1=list(map(Fraction,z['imag_interval']));i2=list(map(Fraction,zz['imag_interval']));check('Fractional pure-imaginary conjugation enclosures',overlap(r1,r2)and overlap(i1,[-i2[1],-i2[0]]))
# Independently check GEM decision interval and summable schedule.
z=results['gem-interval']['response']['output'];lo,hi=map(Fraction,z['finite_Z_interval']);ql,qh=map(Fraction,z['Gamma_threshold_interval']);h=Fraction(z['tail_threshold']);j=z['attempt'];delta=Fraction(z['global_error_budget']);check('GEM schedule budget',Fraction(z['attempt_error_budget'])==delta/(j*(j+1)) and Fraction(z['tail_probability_upper'])<=delta/(j*(j+1)))
check('GEM exact displayed decision',z['decision']==('ACCEPT'if lo>qh else'REJECT'if hi+h<ql else'REFINE'))
output=dict(schema='Theory422IndependentRuntimeChecks-v1',status='PASS-WITH-KNOWN-V1-SUPERSESSION-REQUIRED',checks=checks,results=results,input_seal=pin(D/'runtime/seal-v1.json'),automatic_promotions=0)
(OUT/'independent-checks-v1.json').write_text(json.dumps(output,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(checks=len(checks),passed=sum(c['passed']for c in checks),pin_references=len(pins),unique_paths=len(set(r['path']for r in pins))),indent=2))
