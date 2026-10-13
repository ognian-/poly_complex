from common_v1 import *
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core, checked_source_service_qualified as qualified
from concurrent.futures import ThreadPoolExecutor
import time,subprocess,os
os.environ['OPENBLAS_NUM_THREADS']='1'
reg=read('campaign-code/theory394/root/proposed-service-registry-v1.json');old=read('atlas-deltas/theory393/checked-source-services-v1.json')
assert reg['services'][:188]==old['services'] and len(reg['services'])==190
assert reg['receiver_qualifications']==old['receiver_qualifications'] and reg['required_qualification_service_ids']==old['required_qualification_service_ids']
for row in reg['services']:
 for ref in [row['implementation'],*row['dependencies'],*row['evidence']]:core.read_pin(ref)
rows={x['id']:x for x in reg['services']};suite=read(str((D/'trajectory/frozen-suite-v1.json').relative_to(R)))
def run(case):
 row=rows[case['service']];data=qualified.strict_input((R/case['input']['path']).read_bytes());start=time.monotonic();out,code=core.execute(row,data)
 assert out['status']==case['expected'],(case['case'],out)
 assert out['automatic_promotions']==0 and not out['atlas_mutated'] and not out['native_source_port']
 ref=save('outputs/'+case['case']+'-v1.json',out)
 return dict(case=case['case'],service=row['id'],input=case['input'],output=ref,status=out['status'],code=code,seconds=time.monotonic()-start)
with ThreadPoolExecutor(max_workers=2)as pool:result=list(pool.map(run,suite['cases']))
raw=[]
for case in suite['raw_cases']:
 data=(R/case['input']['path']).read_bytes()
 try:qualified.strict_input(data)
 except ValueError as e:raw.append(dict(case=case['case'],status='strict-parser-rejected',reason=str(e)))
 else:raise AssertionError(case)
# Exercise file wrappers as well as the common frontend parser on duplicate input.
for case in [c for c in suite['raw_cases']if c['case'].endswith('duplicate')]:
 row=rows[case['service']];p=subprocess.run(['./campaign-code/theory361/run-python.sh',row['implementation']['path'],'--input',case['input']['path']],cwd=R,capture_output=True,text=True,timeout=60)
 z=json.loads(p.stdout);assert p.returncode==2 and z['status']=='guard-rejected'and 'duplicate'in z['reason'].lower()
 raw.append(dict(case=case['case']+'-actual-file-wrapper',status=z['status'],reason=z['reason'],code=p.returncode))
# Common dispatcher refuses schema and size before child launch.
pre=[]
for sid in list(rows)[-2:]:
 for name,data in [('wrong-schema',{'schema':'wrong'}),('oversize',{'schema':rows[sid]['input_schema'],'pad':'a'*4001})]:
  try:core.execute(rows[sid],data)
  except ValueError as e:pre.append(dict(service=sid,case=name,reason=str(e)))
  else:raise AssertionError(name)
save('service-audit-v1.json',dict(schema='Theory394IndependentServiceAudit-v1',status='PASS',registry=pin('campaign-code/theory394/root/proposed-service-registry-v1.json'),inherited_prefix_exact=True,inherited_services=188,new_services=2,total_services=190,all_dependency_pins_verified=True,actual_common_dispatch_calls=len(result),actual_direct_file_wrapper_calls=2,rows=result,strict_raw_input_controls=raw,pre_child_guards=pre,current_public_admission_pending=True,automatic_promotions=0))
print('PASS',len(result),'common dispatch calls,',len(raw),'raw controls,',len(pre),'schema/size controls')
