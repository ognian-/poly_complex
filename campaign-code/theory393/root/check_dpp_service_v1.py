from pathlib import Path
from itertools import combinations
from copy import deepcopy
import json
from conditional_dpp_service_v1 import execute,unique
D=Path(__file__).parent
rows=[];bad=[]
for k in range(7):
 for S in combinations(range(6),k):
  z=dict(schema='Theory393ConditionalDPPInput-v1',selected_cells=list(S))
  try:
   r=execute(z);assert r['rank']==5-len(S);rows.append(dict(selected=list(S),rank=r['rank'],chain_compatible=r['chain_compatible']))
  except ValueError as e:bad.append(dict(selected=list(S),reason=str(e)))
assert len(rows)+len(bad)==64 and len(rows)>0 and len(bad)>0
hostiles=[{'schema':'wrong','selected_cells':[]},{'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[True]},{'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[0.0]},{'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[6]},{'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[1,0]},{'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[0,0]},{'schema':'Theory393ConditionalDPPInput-v1','selected_cells':[],'native':True}]
for z in hostiles:
 try:execute(z)
 except ValueError:pass
 else:raise AssertionError(z)
try:unique([('schema','a'),('schema','b')])
except ValueError:pass
else:raise AssertionError('duplicate')
out=dict(schema='Theory393ConditionalDPPServiceValidation-v1',status='PASS',automatic_promotions=0,all64_subsets=True,accepted=rows,source_rank_rejections=bad,strict_schema_rejections=8,scope='Exhaustive finite actual-cell coordinate subsets, not arbitrary receivers or native chain construction.')
(D/'conditional-dpp-service-validation-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(len(rows),len(bad),8)
