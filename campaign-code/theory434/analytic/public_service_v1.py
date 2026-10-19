"""Separately callable recomputing checker; no native atlas mutation or proof promotion."""
import os;os.chdir('/home/ogi-agent/github/poly_complex')
from pathlib import Path
import json,sys,runpy,contextlib,io
D=Path('campaign-code/theory434/analytic')
SERVICES={
'actual324-cable-P1-resolvent-rate':('cable_rate_v1.py','cable-rate-output-v1.json','rows',12),
'actual-selected-Gamma-to-original-PF81-stochastic-observer':('source_execution_v1.py','observer-output-v1.json','rows',2),
'actual-M27-plus-M27-bipartite-coherence':('source_execution_v1.py','npt-output-v1.json','rows',2),
'actual-selected-scalar-period-Mellin':('period_mellin_v1.py','period-mellin-output-v1.json','rows',2),
'actual-DGR-CM3-degree2-multiplication':('theta_multiplication_v1.py','theta-multiplication-output-v1.json','coefficients',24)}
def strict(raw):
 def pairs(kv):
  d={}
  for k,v in kv:
   if k in d:raise ValueError('duplicate key')
   d[k]=v
  return d
 return json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda _:(_ for _ in()).throw(ValueError('nonfinite')))
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','case'}or z['schema']!='Theory434AnalyticCheckedRequest-v1':raise ValueError('exact request schema required')
 if type(z['receiver'])is not str or z['receiver']not in SERVICES:raise ValueError('actual named receiver required')
 script,output,key,bound=SERVICES[z['receiver']]
 if type(z['case'])is not int or not 0<=z['case']<bound:raise ValueError('bounded literal case required')
 with contextlib.redirect_stdout(io.StringIO()):runpy.run_path(str(D/script),run_name='__main__')
 data=json.loads((D/output).read_text());assert data['status']=='PASS' and data['automatic_promotions']==0
 return dict(schema='Theory434AnalyticCheckedOutput-v1',status='PASS',request=z,selected_actual_case=data[key][z['case']],full_receiver_result=data,automatic_promotions=0,native_composable=False)
if __name__=='__main__':
 try:print(json.dumps(evaluate(strict(Path(sys.argv[1]).read_text())),indent=2))
 except (ValueError,KeyError,TypeError,IndexError)as e:print(json.dumps(dict(status='REJECT',reason=str(e),automatic_promotions=0)));sys.exit(2)
