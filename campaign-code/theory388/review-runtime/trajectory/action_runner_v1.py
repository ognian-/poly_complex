"""One explicit typed construction action, no hidden comparison evaluation."""
from pathlib import Path
import argparse,json,runpy,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[4];A=R/'campaign-code/theory388/analytic';sys.path.insert(0,str(A));sys.path.insert(0,str(R/'apoly'))
from checked_source_service_qualified import strict_input

def run(action,x):
 if action.startswith('euler-'):
  mod=runpy.run_path(str(A/'interval_lowering_v1.py'))
  expected={'euler-factors':'Theory388EulerRequest-v1','euler-beta':'SharedEulerFactors388','euler-reciprocal':'BetaInterval388'}[action]
  if x.get('schema',x.get('sort'))!=expected:raise ValueError('literal action input sort')
  fn={'euler-factors':'prepare','euler-beta':'beta','euler-reciprocal':'reciprocal'}[action];return mod[fn]([x])['value']
 if action.startswith('half-'):
  mod=runpy.run_path(str(A/'stein_half_source_v1.py'));expected='Theory388HalfSource-v1'if action=='half-polar'else'IndependentHalfGGCPair388'
  if x.get('schema',x.get('sort'))!=expected:raise ValueError('literal action input sort')
  return mod['source'if action=='half-polar'else'observe']([x])['value']
 if action=='chain-optimum':return runpy.run_path(str(R/'campaign-code/theory388/root/chain_optimum_service_v1.py'))['optimize'](x)
 if action=='nilmanifold-metric':return runpy.run_path(str(R/'campaign-code/theory388/root/nilmanifold_metric_v1.py'))['model'](x)
 if action=='cm11-pairing':return runpy.run_path(str(R/'campaign-code/theory388/geometry/cm11_guarded_service_v1.py'))['execute'](x)
 raise ValueError('unknown frozen action')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--action',required=True);p.add_argument('--input',required=True);a=p.parse_args()
 try:o=dict(schema='Theory388TypedActionResult-v1',status='checked',result=run(a.action,strict_input(Path(a.input).read_bytes())),automatic_promotions=0);code=0
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError,OverflowError)as e:o=dict(schema='Theory388TypedActionResult-v1',status='guard-rejected',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(o,sort_keys=True,default=str));raise SystemExit(code)
