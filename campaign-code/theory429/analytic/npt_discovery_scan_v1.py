from pathlib import Path
import json,importlib.util
sp=importlib.util.spec_from_file_location('npt429','campaign-code/theory429/analytic/npt_global_v1.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
rows=[]
for c in ['1/2','3/4','1','5/4','3/2']:
 for w in ['1/4','1/3','2/5','1/2','3/5','2/3','3/4']:
  z=dict(schema='Theory429NPTGlobalRequest-v1',receiver='actual-M27-plus-M27-q2over5-dephase17over10-reset1',coherence=c,corner_weight=w);r=m.evaluate(z);rows.append(dict(request=z,quotient=r['quotient']))
rows.sort(key=lambda x:float(m.R(x['quotient']).center()))
Path('campaign-code/theory429/analytic/npt-scan-output-v1.json').write_text(json.dumps(dict(status='PASS-BOUNDED35CANDIDATE-SCAN',rows=rows,best=rows[0],no_stationarity_or_global_claim=True,automatic_promotions=0),indent=2)+'\n');print(rows[0])
