from pathlib import Path
import runpy,json,time
D=Path(__file__).resolve().parent;run=runpy.run_path(str(D/'integral_exterior_power_v1.py'))['execute'];rows=[]
for name,n,L,m in [('positive',2,4,2),('changed',3,3,3),('zero-power',2,2,0),('negative-power',3,2,-2)]:
 d=dict(schema='IntegralExteriorPowerInput-v1',variables=n,through_degree=L,power=m);t=time.monotonic();r=run(d);(D/f'integral-exterior-{name}-input-v1.json').write_text(json.dumps(d,indent=2)+'\n');(D/f'integral-exterior-{name}-output-v1.json').write_text(json.dumps(r,indent=2)+'\n');rows.append(dict(name=name,seconds=time.monotonic()-t,variables=n,through_degree=L,power=m,ranks=[q['free_module_rank']for q in r['rows']]))
base=json.loads((D/'integral-exterior-positive-input-v1.json').read_text());hs=[]
for name,edit in [('Boolean',{'variables':True}),('float',{'power':1.2}),('degree',{'through_degree':6})]:
 d=base|edit;(D/f'integral-exterior-hostile-{name}-input-v1.json').write_text(json.dumps(d,indent=2)+'\n')
 try:run(d);raise AssertionError(name)
 except ValueError as e:hs.append(dict(name=name,reason=str(e)))
(D/'integral-exterior-tests-v1.json').write_text(json.dumps(dict(rows=rows,hostiles=hs,automatic_promotions=0),indent=2)+'\n');print(rows)
