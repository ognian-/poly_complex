"""Strict stdout/schema transport for reviewed Theory388 checkers.

No mathematical admission or new native rule occurs here. Root pins this
adapter and the exact reachable implementation/data closure per service.
"""
from pathlib import Path
import argparse,json,runpy,sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3]
ANALYTIC=ROOT/'campaign-code/theory388/analytic'
REVIEW=ROOT/'campaign-code/theory388/review-analytic'
MODULES={
 'interval':('qualified_service_v1.py','qualified'),
 'correlated':('qualified_service_v1.py','qualified'),
 'moving':('moving_reviewed_v2.py','review'),
 'entropy':('entropy_integrated_v1.py','analytic'),
 'doeblin':('doeblin_time_v1.py','analytic'),
 'cir':('cir_kernel_v1.py','analytic'),
 'angular':('angular_analytic_v1.py','analytic'),
 'contact':('qualified_service_v1.py','qualified'),
 'pinching':('pinching_fiber_v1.py','analytic'),
 'gamma':('gamma_uniform_v1.py','analytic'),
 'clifford':('clifford_module_v1.py','analytic'),
 'foxh':('thorin_fitted_v1.py','analytic'),
 'halfstein':('stein_half_source_v1.py','analytic'),
 'convolution':('thorin_convolution_v1.py','analytic'),
 'ruled':('ruled_correlated_v1.py','analytic'),
 'sector':('sector_pinching_v1.py','analytic'),
 'primitive':('interval_primitive_v1.py','analytic')}
SCHEMA='Theory388ReviewedCheckedServiceResult-v1'
def parse(raw):
 if type(raw)is not bytes or len(raw)>4000000:raise ValueError('input byte budget')
 def pairs(xs):
  out={}
  for k,v in xs:
   if k in out:raise ValueError('duplicate JSON key: '+k)
   out[k]=v
  return out
 def forbidden(x):raise ValueError('floating or nonfinite JSON forbidden; use exact strings')
 return json.loads(raw,object_pairs_hook=pairs,parse_float=forbidden,parse_constant=forbidden)
def run(service,raw):
 d=parse(raw)
 if service.startswith('t388-analytic-'):
  key=service.removeprefix('t388-analytic-')
  if key not in MODULES:raise ValueError('unknown reviewed analytic service')
  def walk(x):
   if type(x)is bool:raise ValueError('boolean is not a typed numeric input')
   if type(x)is dict:
    for v in x.values():walk(v)
   elif type(x)is list:
    for v in x:walk(v)
   elif type(x)is str and len(x)>1000:raise ValueError('bounded input string')
  walk(d);sys.path.insert(0,str(ANALYTIC));name,kind=MODULES[key]
  mod=runpy.run_path(str((ANALYTIC if kind=='analytic'else REVIEW)/name))
  o=mod['run'](key,d)if kind=='qualified'else mod['run'](d)
 elif service=='t388-checked-schreyer':
  mod=runpy.run_path(str(ROOT/'campaign-code/theory388/review-integral/checked_schreyer_wrapper_v1.py'))
  o=mod['strict_run'](raw)
 elif service=='t388-cm11-integral-pairing':
  mod=runpy.run_path(str(ROOT/'campaign-code/theory388/geometry/cm11_guarded_service_v1.py'))
  o=mod['execute'](d)
 else:raise ValueError('unknown reviewed service')
 if type(o)is not dict:raise ValueError('checker object output required')
 original=o.get('status','checked')
 if original=='checked-fixed-Q-rank-collision-bounded-stop':
  o=dict(o,status='budget-stop-useful-partial',original_checker_status=original)
 if 'schema'in o:o['underlying_output_schema']=o['schema']
 o.update(schema=SCHEMA,automatic_promotions=0,native_ports=0,reviewed_transport='Theory388StrictOutputAdapter-v1')
 return o

def main():
 p=argparse.ArgumentParser();p.add_argument('--service',required=True);p.add_argument('--input',required=True);a=p.parse_args()
 try:o=run(a.service,Path(a.input).read_bytes());code=0
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError,OverflowError,OSError,RecursionError)as e:
  o=dict(schema=SCHEMA,status='guard-rejected',reason=str(e),automatic_promotions=0,native_ports=0);code=2
 print(json.dumps(o,sort_keys=True,default=str));return code
if __name__=='__main__':raise SystemExit(main())
