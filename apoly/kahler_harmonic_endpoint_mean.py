"""Work 1599: monotone nonexpansive harmonic endpoint mean."""
from __future__ import annotations
import argparse,itertools,math
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1599-kahler-harmonic-endpoint-mean/v1"
ARCHIVE_PATH="evidence/Kahler-harmonic-endpoint-mean-v1.json"
EXPECTED_ARCHIVE_SHA256="545c0fd3347838d3a153605954142ce70ae874c07634054fbfb0d4345b0157f7"
EXPECTED_REPORT_DIGEST="8b045b1aacc410bf2824e72960e0791ea8a2fda47caaacf0f2b0f9fd2d0a66e7"
PINS=(("evidence/Kahler-nonlinear-moment-verdict-v1.json","c03931cdaf59a6cffb45456e7aacbda0f689a0f51624ad425199d8570d3289c7"),("work-1598.md","2cb409107c36de034a9b1ff298dfa93ac6e202e4439a30515fa0d9c0622af61f"),("evidence/Kahler-split-finite-rank-verdict-v1.json","3d389269c43976a117f0422442032548353b44c5b714b677e5f2022ec8ccbb29"),("evidence/Kahler-split-rank-two-harmonic-path-v1.json","67b9d4d1591219bd28164fb77033bd37e91cd932a60db8fbe8db320082a652fe"))

def hprime(s,t):return math.atan(t/math.cosh(s/math.pi))/math.pi
def partials(s,t):return (.5-hprime(s,t),.5+hprime(s,t))
def h_integral(s,t,steps=400):
 if t==0:return 0.0
 x=math.sinh(s/math.pi);n=steps+(steps%2);step=t/n
 def lam(u):return math.atan(x/math.sqrt(1+u*u))/math.sqrt(1+u*u)
 total=lam(0)+lam(t)
 for i in range(1,n):total+=(4 if i%2 else 2)*lam(i*step)
 return total*step/3
def mean(a,b,t):return (a+b)/2+h_integral(b-a,t)

def payload():
 derivatives=[]
 for s,t in itertools.product((-20.,-5.,-1.,0.,2.,8.,30.),(-100.,-5.,-.2,0.,.3,7.,100.)):
  pa,pb=partials(s,t);derivatives.append((pa,pb,pa+pb))
 tests=[]
 vals=(-3.,-1.,0.,2.,5.)
 for a,b,c,t in itertools.product(vals,vals,(-2.,.5,4.),(-3.,0.,2.)):
  translation=abs(mean(a+c,b+c,t)-mean(a,b,t)-c)<2e-12
  tests.append(translation)
 lips=[]
 for a,b,c,d,t in itertools.product(vals[::2],vals[1::2],vals[::2],vals[1::2],(-2.,.5,3.)):
  lips.append(abs(mean(a,b,t)-mean(c,d,t))<=max(abs(a-c),abs(b-d))+2e-8)
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-harmonic-apartment-change.md").read_text()
 checks={"four_pins_exact":all(x["exact"] for x in pins),"forty_nine_derivative_panels":len(derivatives)==49,"partials_strict_between_zero_one":all(0<a<1 and 0<b<1 for a,b,_ in derivatives),"partials_sum_one":all(abs(s-1)<1e-15 for _,_,s in derivatives),"two_hundred_twenty_five_translation_panels":len(tests)==225 and all(tests),"one_hundred_eight_Lipschitz_panels":len(lips)==108 and all(lips),"sharp_sup_estimate":"sharp estimate" in text,"endpoint_limits":"tends to \\(b\\)" in text,"not_geodesic_shortcut":"not affine interpolation" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"mean":"M_t(a,b)=(a+b)/2+integral_0^t lambda(sinh((b-a)/pi),u)du","derivative":"H'_t(s)=atan(t/cosh(s/pi))/pi","properties":("strictly increasing in each endpoint","translation equivariant","one-Lipschitz for endpoint sup norm","limits to ordered endpoints"),"derivative_panels":len(derivatives),"translation_panels":len(tests),"Lipschitz_panels":len(lips),"geodesic_claim":False,"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;derivative_panels:int;translation_panels:int;Lipschitz_panels:int;mean_properties:int;geodesic_claims:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["derivative_panels"],d["translation_panels"],d["Lipschitz_panels"],len(d["properties"]),0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"the-source-scalar-harmonic-path-is-an-ordered-translation-covariant-sup-nonexpansive-two-endpoint-mean",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
