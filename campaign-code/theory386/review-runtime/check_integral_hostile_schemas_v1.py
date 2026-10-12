"""Actual dispatcher guards for five typed-hostile proposals abstained by policies."""
from runtime_common_v1 import *

def main():
 config='campaign-code/theory386/root/checked-service-test-config-v1.json';q=read(HERE/'case-freeze-v1.json');rows=[]
 for case in q['cases']:
  if case['service'] and case['role']=='hostile' and type(read(case['input'])['schema']) is not str:
   code,out,proc=invoke('direct-hostile-'+case['service'],[sys.executable,DISPATCHER,'--config',config,'execute',case['service'],'--input',case['input']['path']])
   assert code==2 and out['status']=='rejected' and out['reason']=='Wrong supplied receiver schema'
   rows.append(dict(service=case['service'],input=case['input'],process=proc,policy_behavior='Exact schema abstention before checker; direct dispatcher invocation separately verifies guard'))
 assert len(rows)==5
 write('integral-hostile-schema-review-v1.json',dict(schema='Theory386IntegralHostileDispatcherReview-v1',status='PASS',rows=rows,actual_public_invocations=5,automatic_promotions=0))
 print(json.dumps(dict(status='PASS',checks=len(rows))))
if __name__=='__main__':main()
