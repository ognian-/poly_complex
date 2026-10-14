from pathlib import Path
from hashlib import sha256
import json,sys,importlib.util,copy,gzip
D=Path(__file__).resolve().parent;ROOT=D.parents[2];sys.path.insert(0,str(ROOT/'apoly'));import checked_source_service_qualified as q;import checked_source_service as core

def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_text())
def dump(n,x):(D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
proposal=read(str((D/'candidate-service-contract-proposals-v1.json').relative_to(ROOT)));rows=proposal['services'];tests=[]
for row in rows:
 for kind,refs in [('implementation',[row['implementation']]),('dependency',row['dependencies']),('evidence',row['evidence'])]:
  for i,ref in enumerate(refs):
   core.read_pin(ref);bad=dict(ref,sha256='0'*64)
   try:core.read_pin(bad);raise AssertionError('changed pin accepted')
   except ValueError as e:tests.append(dict(service=row['id'],kind=kind,index=i,path=ref['path'],status='rejected',reason=str(e)))
# Current exact dispatcher parser and executor, without a false root admission.
invocations=[];examples={'t409-full-integral-hodge40-cycle-equations':'integral40-positive','t409-original-complex-Mellin':'mellin-positive','t409-allpair-literal-seven-rule':'allpair-hostile','t409-conditional-kernel-literal-seven-rule':'conditional-positive'}
for row in rows:
 case=examples[row['id']];raw=(D/'inputs'/(case+'.json')).read_bytes();obj=q.strict_input(raw);out,code=core.execute(row,obj);expect=2 if 'hostile'in case else 0;assert code==expect and out['status']==('guard-rejected'if code else'checked')
 p=D/'outputs'/('dispatcher-'+case+'.json.gz');p.write_bytes(gzip.compress((json.dumps(out,sort_keys=True)+'\n').encode(),mtime=0));invocations.append(dict(service=row['id'],case=case,exit_code=code,status=out['status'],receipt=pin(p)))
# Preimport rejection: each adapter's pinned dependency tuple is checked before candidate code is exec'ed.
from strict_adapter_v1 import verified
pre=[]
for family in ['mellin','allpair','conditional']:
 refs=read(str((D/(family+'-dependencies-v1.json')).relative_to(ROOT)))['dependencies']
 for ref in refs:
  bad=dict(ref,sha256='f'*64)
  try:verified(bad);raise AssertionError('changed source accepted')
  except ValueError as e:pre.append(dict(family=family,path=ref['path'],status='rejected-before-entrypoint-exec',reason=str(e)))
out=dict(schema='Theory409AdditionalRuntimeAudit-v1',status='PASS',automatic_promotions=0,dispatcher_implementation=pin('apoly/checked_source_service_qualified.py'),core_executor=pin('apoly/checked_source_service.py'),changed_pin_checks=tests,preimport_dependency_checks=pre,actual_core_executor_invocations=invocations,public_admission_performed=False,registry_mutated=False,qualification='Changed expected digest tests exercise the exact content-pin validator against real current bytes without mutating live evidence. These are finite guard controls, not a general atomic snapshot or cache theorem.')
dump('additional-runtime-audit-v1.json',out);print('PASS',len(tests),'pinhostiles',len(pre),'preimport controls',len(invocations),'core executorcalls')
