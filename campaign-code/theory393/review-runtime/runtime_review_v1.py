"""Actual qualified candidate transport; candidate config must stay unadmitted."""
from common_v1 import *
import sys,os,copy,subprocess
os.environ['OPENBLAS_NUM_THREADS']='1';os.environ['OMP_NUM_THREADS']='1';sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified
regpath='campaign-code/theory393/root/proposed-service-registry-v2.json';reg=read(regpath);old=read(reg['previous_registry']['path']);rows=reg['services'][186:];assert len(rows)==2
# previous_registry always points to authoritative predecessor; previous candidate is separate provenance.
assert reg['services'][:186]==old['services'];cfg=read(str((D/'search-current-frozen-v1.json').relative_to(R)));public,_,_,quals=qualified.load(D/'search-current-frozen-v1.json');assert len(public)==186
cfg['checked_source_services']['manifest']=pin(regpath);freeze('unadmitted-candidate-config-v1.json',cfg)
try:qualified.load(D/'unadmitted-candidate-config-v1.json');raise AssertionError('candidate admitted')
except ValueError as e:admission=str(e)
assert 'Explicit root V2' in admission
cases=[]
for row in rows:
 for k in ['positive','changed','hostile']:cases.append(dict(service=row['id'],id=k,input=read(row[k+'_example']['path']),expected='guard-rejected'if k=='hostile'else'checked'))
 d=read(row['positive_example']['path'])
 if 'dpp' in row['id']:
  edits=[('bool',dict(selected_cells=[True])),('float',dict(selected_cells=[1.0])),('duplicate-cell',dict(selected_cells=[1,1])),('negative',dict(selected_cells=[-1])),('native-cast',dict(native_composable=True)),('written-cast',dict(semantic_executable=True))]
 else:edits=[('bool',dict(branching=[True,3,2,2])),('period-bool',dict(cycle_length=True)),('out-of-domain',dict(branching=[2,3,2,5])),('leaf-budget',dict(branching=[4,4,4,4])),('global-cast',dict(conditioning='global-source')),('physical-cast',dict(operator='original-physical-law')),('native-cast',dict(native_composable=True)),('written-cast',dict(semantic_executable=True))]
 for k,e in edits:cases.append(dict(service=row['id'],id=k,input=dict(d,**e),expected='guard-rejected'))
freeze('prospective-services-v1.json',dict(schema='Theory393FrozenRuntimeCases-v1',candidate_registry=pin(regpath),frozen_before_execute=True,cases=cases,automatic_promotions=0))
results=[];strict=[]
for row in rows:
 for ref in [row['implementation'],*row['dependencies'],*row['evidence'],*[row[k+'_example']for k in ['positive','changed','hostile']]]:verify(ref)
 for c in [x for x in cases if x['service']==row['id']]:
  prior=D/(row['id']+'-'+c['id']+'-output-v1.json.gz')
  if prior.exists():
   import gzip
   saved=json.loads(gzip.decompress(prior.read_bytes()));out=saved['result'];code=saved['returncode']
  else:
   out,code=core.execute(row,qualified.strict_input(canonical(c['input'])));out=qualified.qualify_result(out,None)
  assert out['status']==c['expected'],(c,out)
  assert out['automatic_promotions']==0 and out['native_source_port']is False and out['atlas_mutated']is False
  p=zipped(row['id']+'-'+c['id']+'-output-v1.json.gz',dict(input=c['input'],result=out,returncode=code,candidate_registry=pin(regpath),authority='actual qualified strict parser, core subprocess transport and qualification; public unadmitted registry intentionally rejected'))
  results.append(dict(service=row['id'],case=c['id'],status=out['status'],checker_calls=1,output=p));print(row['id'],c['id'],out['status'],flush=True)
 for name,raw in [('duplicate-key','{"schema":"x","schema":"y"}'),('NaN','{"value":NaN}')]:
  try:qualified.strict_input(raw);raise AssertionError('accepted '+name)
  except ValueError as e:strict.append(dict(service=row['id'],case=name,result='rejected',reason=str(e)))
 for name,data in [('wrong-schema',dict(schema='NativeProof')),('written-record',dict(schema='ReviewedFrontierRecord',semantic_executable=False,native_ports=0))]:
  try:core.execute(row,data);raise AssertionError('wrong schema admitted')
  except ValueError as e:strict.append(dict(service=row['id'],case=name,result='rejected',reason=str(e)))
 # Pin mutation probe changes the candidate argument only, never an authoritative file.
 changed=copy.deepcopy(row);changed['implementation']['sha256']='0'*64
 try:core.read_pin(changed['implementation']);raise AssertionError('mutated pin admitted')
 except ValueError as e:strict.append(dict(service=row['id'],case='changed-implementation-digest',result='rejected',reason=str(e)))
 if row['dependencies']:
  changed=copy.deepcopy(row);changed['dependencies'][0]['bytes']+=1
  try:core.read_pin(changed['dependencies'][0]);raise AssertionError('mutated dependency admitted')
  except ValueError as e:strict.append(dict(service=row['id'],case='changed-dependency-bytes',result='rejected',reason=str(e)))
 for ref in [row['implementation'],*row['dependencies'],*row['evidence']]:verify(ref)
freeze('service-audit-v1.json',dict(schema='Theory393RuntimeServiceAudit-v1',status='PASS',candidate_registry=pin(regpath),inherited_prefix_exact=True,inherited_services=186,new_services=2,total_services=188,retained_current_qualifications=len(quals),actual_transports=results,strict_rejections=strict,public_candidate_admission_rejection=admission,new_native_rules=0,new_native_interfaces=0,automatic_promotions=0,root_adjudicated=False))
print('PASS',len(results),len(strict),flush=True)
