from pathlib import Path
import json,subprocess
D=Path(__file__).resolve().parent;ROOT=D.parents[2];Q=D/'requests';Q.mkdir(exist_ok=True)
base=dict(schema='Theory432CMGraphInput-v1',receiver='principal-order-minus60-donor-embedding-c=-sqrt5-i*sqrt15',sign=1)
cases=[('plus',{},'PASS'),('minus',{'sign':-1},'PASS'),('bool',{'sign':True},'REJECT'),('zero',{'sign':0},'REJECT'),('maximal-order',{'receiver':'maximal-order-minus15'},'REJECT'),('extra',{'native':True},'REJECT')]
rows=[]
for name,delta,want in cases:
 o=dict(base,**delta);p=Q/('cm-graph-'+name+'-v1.json');p.write_text(json.dumps(o)+'\n')
 cp=subprocess.run(['bash','campaign-code/theory361/run-python.sh',str(D/'cm15_graph_service_v1.py'),str(p)],cwd=ROOT,capture_output=True,text=True,timeout=90)
 assert cp.returncode==(0 if want=='PASS'else 2),(name,cp.stdout,cp.stderr)
 out=json.loads(cp.stdout);assert out['status']==want;(D/('cm-graph-'+name+'-output-v1.json')).write_text(cp.stdout)
 rows.append(dict(name=name,status=want,exit_code=cp.returncode,reason=out.get('reason')))
(D/'cm-graph-service-validation-v1.json').write_text(json.dumps(dict(schema='Theory432CMGraphServiceValidation-v1',status='PASS',rows=rows,automatic_promotions=0),indent=2)+'\n');print('PASS',len(rows))
