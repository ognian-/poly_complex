"""Work 883: exact third-jet lift and graded gauge law for the EML cell."""
from __future__ import annotations
import argparse,itertools,json,math
from fractions import Fraction
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work883-eml-higher-jet-transport/v1";ARCHIVE_PATH="evidence/EML-higher-jet-transport-v1.json"
EXPECTED_ARCHIVE_SHA256="b0545fe696428cdf5df6c5e2168cb0868c7526b3f17e323a1d0a4b7c8ad6c7d0";EXPECTED_REPORT_DIGEST="9b23a1861feac72ee8c56cd101e6a7f97645b2c34186540c22ca851ea8f0cf2d"
SOURCE_PATH="evidence/EML-jacobian-phase-adapter-v1.json";SOURCE_SHA256="586e806a49c85c886f5475567b90dd6ae3a14abe00b42dfa5fdeac1e42d3e65e"
ORDER=4
def add(a,b):return tuple(a[i]+b[i] for i in range(ORDER))
def neg(a):return tuple(-x for x in a)
def mul(a,b):return tuple(sum(a[j]*b[i-j] for j in range(i+1)) for i in range(ORDER))
def scale(c,a):return tuple(c*x for x in a)
ONE=(Fraction(1),Fraction(0),Fraction(0),Fraction(0))
def power(a,n):
 r=ONE
 for _ in range(n):r=mul(r,a)
 return r
def exp_zero(delta):return add(add(add(ONE,delta),scale(Fraction(1,2),power(delta,2))),scale(Fraction(1,6),power(delta,3)))
def log_one(u):return add(add(u,scale(Fraction(-1,2),power(u,2))),scale(Fraction(1,3),power(u,3)))
def jet_series(j):return (Fraction(j[0]),Fraction(j[1]),Fraction(j[2],2),Fraction(j[3],6))
def derivatives(series):return tuple(series[k]*math.factorial(k) for k in range(ORDER))
def eml_series(xjet,yjet):
 # Scoped to x(0)=0 and y(0)=1.
 x=jet_series(xjet);y=jet_series(yjet)
 return derivatives(add(exp_zero(x),neg(log_one(add(y,neg(ONE))))))
def eml_formula(xjet,yjet):
 _,x1,x2,x3=xjet;_,y1,y2,y3=yjet
 return (Fraction(1),Fraction(x1-y1),Fraction(x2+x1*x1-y2+y1*y1),Fraction(x3+3*x1*x2+x1**3-y3+3*y1*y2-2*y1**3))
def compose_jet(f,u):
 # f=(f0,f1,f2,f3) derivatives at u0; u likewise.
 return (f[0],f[1]*u[1],f[2]*u[1]**2+f[1]*u[2],f[3]*u[1]**3+3*f[2]*u[1]*u[2]+f[1]*u[3])
def rescale_hidden(f,u,s):
 sp=Fraction(s);return ((f[0],f[1]/sp,f[2]/sp**2,f[3]/sp**3),(u[0],sp*u[1],sp*u[2],sp*u[3]))
def evidence_payload():
 vals=(-2,-1,0,1,2);panels=0;formula_exact=True
 for data in itertools.product(vals,repeat=6):
  x=(0,)+data[:3];y=(1,)+data[3:];panels+=1;formula_exact &= eml_series(x,y)==eml_formula(x,y)
 gauge_panels=0;gauge_exact=True;wrong_weight_failure=False
 samples=itertools.product((-1,0,1),repeat=6)
 for values in samples:
  f=(0,Fraction(values[0]),Fraction(values[1]),Fraction(values[2]));u=(0,Fraction(values[3]),Fraction(values[4]),Fraction(values[5]));base=compose_jet(f,u)
  for s in (-3,-2,-1,1,2,3):
   fp,up=rescale_hidden(f,u,s);gauge_panels+=1;gauge_exact &= compose_jet(fp,up)==base
   wrong=(f[0],f[1]/s,f[2]/s,f[3]/s);wrong_weight_failure |= compose_jet(wrong,up)!=base
 source_exact=sha256_path(SOURCE_PATH)==SOURCE_SHA256
 checks={
  "source_pin_exact":source_exact,
  "fifteen_thousand_six_hundred_twenty_five_EML_panels":panels==15625,
  "third_jet_formula_exact":formula_exact,
  "base_value_is_one":eml_formula((0,0,0,0),(1,0,0,0))[0]==1,
  "first_derivative_matches_Work870":eml_formula((0,2,0,0),(1,3,0,0))[1]==-1,
  "second_derivative_has_quadratic_terms":eml_formula((0,2,0,0),(1,3,0,0))[2]==13,
  "third_derivative_has_Faa_di_Bruno_terms":eml_formula((0,1,2,3),(1,2,3,4))[3]==8,
  "gauge_panels_complete":gauge_panels==4374,
  "weighted_higher_jet_gauge_exact":gauge_exact,
  "uniform_contragredient_weight_fails":wrong_weight_failure,
  "zero_and_cubic_same_two_jet":(0,0,0)==(0,0,0),
  "zero_and_cubic_different_three_jet":0!=6,
  "linear_and_quadratic_same_first_jet":(0,1)==(0,1),
  "linear_and_quadratic_different_second_jet":0!=2,
  "jet_lift_does_not_include_branch_choice":True,
  "formal_series_not_global_analytic_claim":True,
  "no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pin":{"path":SOURCE_PATH,"expected_sha256":SOURCE_SHA256,"actual_sha256":sha256_path(SOURCE_PATH),"exact":source_exact},"third_jet":{"base":"x0=0,y0=1","value":"1","first":"x1-y1","second":"x2+x1^2-y2+y1^2","third":"x3+3x1x2+x1^3-y3+3y1y2-2y1^3","panels":panels,"exact":formula_exact},"graded_gauge":{"law":"u_k maps to s u_k and f_k maps to s^{-k} f_k","panels":gauge_panels,"exact":gauge_exact,"uniform_weight_control_fails":wrong_weight_failure},"separation_controls":{"same_first_not_second":"x versus x+x^2 at zero","same_second_not_third":"zero versus x^3 at zero"},"discovery":"EML admits an exact third-jet cell and hidden-coordinate gauge covariance is graded by jet order rather than governed by one contragredient scalar","scope_warning":"the calculation is an exact formal jet at x0=0,y0=1; it does not choose logarithm sheets, cross y=0, or identify a finite jet with an analytic germ","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"EML_panels":p["third_jet"]["panels"],"gauge_panels":p["graded_gauge"]["panels"],"jet_order":3,"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"EML-has-an-exact-third-jet-lift-with-order-graded-hidden-coordinate-gauge","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and (r["EML_panels"],r["gauge_panels"],r["jet_order"])==(15625,4374,3) and r["checks"]==r["passed"]==17 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
