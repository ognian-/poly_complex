from pathlib import Path
import json,subprocess,copy
D=Path(__file__).resolve().parent
cases={
'positive':dict(schema='FiniteRationalExteriorResolutionInput-v1',variables=2,target_rank=1,columns=[[0,1,0,0],[0,0,1,0]],steps=3),
'changed':dict(schema='FiniteRationalExteriorResolutionInput-v1',variables=2,target_rank=1,columns=[[0,1,1,0],[0,0,0,1]],steps=2)}
cases['hostile-boolean']=dict(cases['positive'],variables=True);cases['hostile-float']=copy.deepcopy(cases['positive']);cases['hostile-float']['columns'][0][1]=1.0
rows=[]
for name,data in cases.items():
 f=D/f'exterior-{name}-input-v1.json';f.write_text(json.dumps(data,indent=2)+'\n');r=subprocess.run(['./campaign-code/theory361/run-python.sh',str(D/'exterior_resolution_v1.py'),'--input',str(f)],capture_output=True,text=True);out=json.loads(r.stdout);(D/f'exterior-{name}-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');rows.append(dict(name=name,returncode=r.returncode,status=out['status'],free_ranks=out.get('free_ranks')))
 assert (r.returncode==0)==('hostile'not in name)
assert rows[0]['free_ranks']==[1,2,3,4,5],rows
(D/'exterior-tests-v1.json').write_text(json.dumps(dict(rows=rows,automatic_promotions=0),indent=2)+'\n');print(rows)
