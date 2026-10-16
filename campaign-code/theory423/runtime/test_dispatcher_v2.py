from common_v1 import *
import sys,concurrent.futures
sys.path.insert(0,str(ROOT/'apoly'));from checked_source_service import execute
base=read(D/'base-requests-v1.json');base['ns-period']=read(D/'requests/ns-period-changed-valid-v1.json')
jobs=[(f,k,dict(schema='Theory423CheckedServiceRequest-v1',service=f if k=='valid'else'wrong',parameters=r))for f,r in base.items()for k in ['valid','wrong-service']]
def run(j):
 f,k,data=j;row=dict(id='t423-'+f+'-checked-v1',input_schema='Theory423CheckedServiceRequest-v1',output_schema='Theory423PublishedCandidateResponse-v4',max_input_bytes=100000,timeout_seconds=180,environment='python',arguments=[f,'{input}'],implementation=pin(D/'published_candidates_v4.py'))
 p=D/'requests'/('dispatcher-'+f+'-'+k+'-v2.json');put(p,data);result=execute(row,data);rp=D/'responses'/p.name;put(rp,result);o=result[0]if isinstance(result,tuple)else result
 assert o['status']==('checked'if k=='valid'else'guard-rejected'),(f,k,o)
 return dict(service=f,case=k,request=pin(p),response=pin(rp),outer_status=o['status'],command='actual apoly.checked_source_service.execute(row,data), including frozen /tmp input',row=row)
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:rows=list(pool.map(run,jobs))
put('dispatcher-tests-v2.json',dict(schema='Theory423ActualDispatcherTests-v1',tests=rows,total=len(rows),wrapper=pin(D/'published_candidates_v4.py'),actual_dispatcher=pin('apoly/checked_source_service.py'),all_expected=True,automatic_promotions=0));print('PASS actual dispatcher',len(rows))
