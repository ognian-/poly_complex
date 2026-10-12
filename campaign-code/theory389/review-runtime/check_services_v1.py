"""Actual core.execute contracts, changed receivers and hostile transports."""
from pathlib import Path
import sys,json,gzip,copy,subprocess,os,time
R=Path(__file__).resolve().parents[3];sys.path.insert(0,str(R/'apoly'))
sys.path.insert(0,str(Path(__file__).parent))
from prepare_review_v1 import read,pin,freeze,D
import checked_source_service as core
import checked_source_service_qualified as qualified
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1'
def save(name,value):
 p=R/D/'service-traces'/f'{name}.json.gz';p.parent.mkdir(exist_ok=True)
 b=gzip.compress(json.dumps(value,sort_keys=True,allow_nan=False).encode(),mtime=0)
 assert not p.exists();p.write_bytes(b);return pin(p)
def main():
 registry=read(D/'proposed-registry-v1.json');rows=registry['services'][155:];results=[]
 for row in rows:
  sid=row['id'];base=read(row['positive_example']['path']);cases=[('positive',base,0)]
  if 'changed_example'in row:changed=read(row['changed_example']['path'])
  else:
   changed=copy.deepcopy(base)
   mode=sid.split('-')[-1]
   if mode=='cantor':changed.update(depth=3,p='2/7',phase_modes=12)
   if mode=='weighted':changed.update(trials=37,requested_bits=17,shape='5/1009')
   if mode=='heisenberg':changed.update(degree_parameter=3,modes=[[0,0],[3,6],[4,6],[-6,3]])
   if mode=='thorin':changed.update(clock='3/2',c_values=['2/3','5/4'],cut='12',low='1/65536',subdivisions=512)
  cases.append(('changed',changed,0))
  if 'hostile_example'in row:hostile=read(row['hostile_example']['path'])
  else:
   hostile=copy.deepcopy(base)
   if mode=='cantor':hostile['p']='0'
   if mode=='weighted':hostile['probability']='1/2'
   if mode=='heisenberg':hostile['modes']=[[True,0]]
   if mode=='thorin':hostile['low']='1/36893488147419103232'
  cases.extend([('hostile',hostile,2),('extra-field',dict(base,unreviewed=True),2)])
  if sid.startswith('t389-analytic-'):
   malformed=copy.deepcopy(base)
   f={'cantor':'p','weighted':'shape','heisenberg':'modes','thorin':'clock'}[mode]
   malformed[f]=None;cases.append(('malformed-null',malformed,2))
   if mode!='heisenberg':
    malformed=copy.deepcopy(base);malformed[f]=True;cases.append(('malformed-bool',malformed,2))
    malformed=copy.deepcopy(base);malformed[f]=0.25;cases.append(('malformed-float',malformed,2))
    malformed=copy.deepcopy(base);malformed[f]='1/0';cases.append(('malformed-zero-denominator',malformed,2))
  for name,data,expected in cases:
   start=time.monotonic();out,code=core.execute(row,data);elapsed=time.monotonic()-start
   trace=save(sid+'-'+name,dict(input=data,result=out,exit_status=code,elapsed_seconds=elapsed))
   passed=code==expected and out['status']==('checked'if expected==0 else'guard-rejected')
   if expected==0:passed=passed and out['output']['schema']==row['output_schema'] and out['output']['automatic_promotions']==0
   results.append(dict(service=sid,case=name,exit_status=code,status=out['status'],pass_=passed,trace=trace))
   print(json.dumps(results[-1]),flush=True)
  for wrong in [None,[],{},dict(base,schema='forged')]:
   try:core.execute(row,wrong)
   except ValueError:pass
   else:raise AssertionError('wrong supplied receiver accepted')
 # Preserve the complete inherited prefix and receiver qualifications. Loading
 # verifies pins/admissions but does not replay old mathematical services.
 inherited,_,_,quals=qualified.load(R/'search-current.json')
 assert registry['services'][:155]==inherited
 assert registry['required_qualification_service_ids']==sorted(quals)
 strict=[]
 for name,raw in [('duplicate',b'{"schema":"one","schema":"two"}'),('nonfinite',b'{"schema":NaN}')]:
  try:qualified.strict_input(raw)
  except ValueError:strict.append(name)
  else:raise AssertionError('invalid public JSON accepted')
 checks=dict(schema='Theory389ActualServiceTransportReview-v1',status='PASS'if all(r['pass_']for r in results)else'FAIL',results=results,new_services=10,proposed_total=165,inherited_prefix_exact=True,inherited_services_reexecuted=0,inherited_pin_and_admission_validation=True,receiver_qualification_ids=sorted(quals),public_strict_JSON_rejections=strict,automatic_promotions=0,root_adjudicated=False)
 freeze('service-validation-v1.json',checks);print(json.dumps(dict(status=checks['status'],cases=len(results))))
if __name__=='__main__':main()
