"""Inspect the root's unadmitted integration without changing its registration."""
from pathlib import Path
import ast,json,sys,hashlib
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory389_interval_native as new
old=ast.parse((ROOT/'campaign-code/theory388/analytic/interval_lowering_v1.py').read_text())
now=ast.parse((ROOT/'apoly/theory389_interval_native.py').read_text())
functions=['primitive','prepare','beta','reciprocal']
find=lambda tree,name:next(x for x in tree.body if isinstance(x,ast.FunctionDef) and x.name==name)
same={f:ast.dump(find(old,f),include_attributes=False)==ast.dump(find(now,f),include_attributes=False) for f in functions}
assert all(same.values())
request=dict(schema='Theory388EulerRequest-v1',a='3/521',b='5/7',n=192,bits=192,budget=9000)
rows=[]
for label,req,budget in [('positive',request,3),('partial',request,2),('shape_zero',dict(request,a='0'),3),('precision_bool',dict(request,bits=True),3)]:
 eng=new.engine([dict(id='x',type='EulerRequest388',value=req)])
 result=eng.search(eng.bind('Euler-normalization388',['x']),reviewer='independent analytic-scale review',evidence='prototype_review_v1.py',checker_budget=budget,max_steps=3,max_nodes=12,max_candidates=2)
 if label=='positive':assert result['status']=='constructed' and result['checker_calls']==3 and result['result']['arithmetic_nodes']==2334
 elif label=='partial':assert result['status']=='budget-stop' and result['result'] is None and result['checker_calls']==2
 else:assert result['status']=='no-certificate' and result['events'][0]['result']['status']=='rejected'
 rows.append({'label':label,'status':result['status'],'checker_calls':result['checker_calls'],'terminal_exists':result['result'] is not None,'receiver_statuses':[e['result']['status'] for e in result['events']]})
for sort in ('BetaInterval388','SharedEulerFactors388','FilteredMap'):
 try:new.engine([dict(id='x',type=sort,value={})]);raise AssertionError('forged/mixed input accepted')
 except ValueError:pass
pins=[]
for path in ['apoly/current_atlas_search_389.py','apoly/theory389_interval_native.py']:
 raw=(ROOT/path).read_bytes();pins.append(dict(path=path,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()))
result=dict(status='PASS-COMPONENT-NOT-GLOBAL-ADMISSION',unchanged_arithmetic_bodies=same,cases=rows,non_Euler_raw_sorts_rejected=True,inspected_files=pins,remaining='Public router admission-schema and CLI route tests remain the root runtime lane; mandatory fixed implementation pins required.',automatic_promotions=0)
(OUT/'prototype-review-results-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
