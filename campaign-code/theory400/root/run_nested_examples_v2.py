from pathlib import Path
import json,subprocess,hashlib
D=Path(__file__).parent;E=D/'nested-examples-v2';E.mkdir(exist_ok=True)
base=dict(schema='Theory400NestedPartitionRequest-v1',operation='nested',fine_clusters=[[0,1]],coarse_clusters=[[0,1,2]],resolvent_parameters=[2,7])
changed=dict(base,fine_clusters=[[0,1,2]],coarse_clusters=[[0,1,2,3,4]],resolvent_parameters=[3])
dpp=dict(schema=base['schema'],operation='dpp-join',merged_clusters=[[0,1,2],[4,5]],selected_sites=[0])
cases=[('initial-cancellation-control',dict(base,fine_clusters=[[0,10]],coarse_clusters=[[0,10,11]]),0),('base',base,0),('changed',changed,0),('dpp-base',dpp,0),('dpp-changed',dict(dpp,selected_sites=[0,4]),0),('hostile-nonnested',dict(base,coarse_clusters=[[0,2,3]]),2),('hostile-bool',dict(base,resolvent_parameters=[True]),2),('hostile-singular',dict(dpp,selected_sites=[0,1]),2),('hostile-unknown',dict(base,clock='native'),2),('hostile-budget',dict(base,coarse_clusters=[list(range(8))]),2)]
records=[]
for name,obj,code in cases:
 p=E/(name+'-input-v1.json');p.write_text(json.dumps(obj,sort_keys=True)+'\n')
 cmd=['./campaign-code/theory361/run-python.sh',str(D/'nested_partition_service_v2.py'),'--input',str(p)]
 r=subprocess.run(cmd,capture_output=True,text=True);(E/(name+'-output-v1.json')).write_text(r.stdout)
 assert r.returncode==code,(name,r.returncode,r.stdout,r.stderr)
 records.append(dict(name=name,command=cmd,exit_code=r.returncode,status=json.loads(r.stdout)['status']))
(E/'receipt-v1.json').write_text(json.dumps(dict(schema='Theory400NestedServiceExamples-v1',automatic_promotions=0,cases=records),indent=2)+'\n');print('PASS',len(records),'actual service invocations')
