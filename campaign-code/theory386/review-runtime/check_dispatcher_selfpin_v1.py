"""Test actual wrapper dependency rejection in an isolated hardlink shadow root."""
from runtime_common_v1 import *
import tempfile

def main():
 config='campaign-code/theory386/root/checked-service-test-config-v1.json';cfg=read(config);spec=cfg['checked_source_services'];reg=read(spec['manifest']);qdoc=read(reg['receiver_qualifications'])
 refs=[spec['manifest'],spec['admission'],reg['receiver_qualifications']]
 for r in reg['services']:refs += [r['implementation'],*r['dependencies'],*r['evidence']]
 for q in qdoc['qualifications']:refs += q['evidence']
 refs={p['path']:p for p in refs};assert DISPATCHER in refs
 carrier=[r['id'] for r in reg['services'] if any(p['path']==DISPATCHER for p in r['dependencies'])]
 sys.path.insert(0,str(ROOT/'apoly'));import checked_source_service_qualified as owner
 oldroot=owner.core.ROOT
 with tempfile.TemporaryDirectory(prefix='dispatcher-shadow-',dir=HERE) as temp:
  shadow=Path(temp);altered=(ROOT/DISPATCHER).read_bytes()+b'\n# isolated hostile changed wrapper bytes\n'
  for name,ref in refs.items():
   source=ROOT/name;target=shadow/name;target.parent.mkdir(parents=True,exist_ok=True)
   if name==DISPATCHER:target.write_bytes(altered)
   else:os.link(source,target)
  # Hardlinked originals are only read. The changed wrapper is a separate copy.
  owner.core.ROOT=shadow
  try:
   try:owner.load(ROOT/config)
   except ValueError as e:reason=str(e);assert reason=='Changed checked-service evidence: '+DISPATCHER,reason
   else:raise AssertionError('changed actual wrapper dependency accepted')
  finally:owner.core.ROOT=oldroot
 assert pin(DISPATCHER)==refs[DISPATCHER]
 write('dispatcher-selfpin-v1.json',dict(schema='Theory386QualifiedDispatcherSelfPinReview-v1',status='PASS',configuration=pin(config),dispatcher=refs[DISPATCHER],actual_registry_dependency_carriers=carrier,isolated_altered_sha256=hashlib.sha256(altered).hexdigest(),reason=reason,read_only_original_files=True,shared_evidence_mutated=False,temporary_hardlinks_removed=True,scope='load does not independently inspect spec.dispatcher; the actual admitted registry pins this exact wrapper among checked dependencies, so current wrapper changes fail existing dependency validation. This is an actual-policy isolated load test, not a claim about hypothetical registries without that dependency.',automatic_promotions=0))
 print(json.dumps(dict(status='PASS',carriers=carrier)))
if __name__=='__main__':main()
