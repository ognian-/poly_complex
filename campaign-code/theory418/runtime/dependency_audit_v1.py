from common418_v1 import *
from strict_adapter_v1 import run
import copy

def main():
 cfg=read(D/'search-current-snapshot-v1.json');old=read(cfg['checked_source_services']['manifest']['path']);reg=read(D/'proposed-service-registry-v1.json');assert len(old['services'])==281 and reg['services'][:281]==old['services'] and len(reg['services'])==283
 assert len({s['id']for s in reg['services']})==283
 guards=[]
 for s in read(D/'candidate-service-contract-proposals-v1.json')['services']:
  for r in [s['implementation'],*s['dependencies'],*s['evidence']]:checked(r)
  spec=read(s['dependency_manifest']['path']);orig=next(r for r in spec['dependencies']if r['path']==spec['entrypoint']);fixture=D/'dependency-fixtures'/(s['family']+'-changed.py');fixture.parent.mkdir(exist_ok=True);fixture.write_bytes(checked(orig)+b'\n# changed dependency hostile\n');badref=dict(orig,path=str(fixture.relative_to(ROOT)));bad=copy.deepcopy(spec);bad['entrypoint']=badref['path'];bad['dependencies']=[badref if r==orig else r for r in bad['dependencies']];m=put('dependency-fixtures/'+s['family']+'-stale-source.json',bad)
  for case,h in [('copied-source',m['sha256']),('changed-manifest','0'*64)]:
   try:run(m['path'],h,s['changed']['path'])
   except ValueError as e:guards.append(dict(family=s['family'],case=case,rejected=True,reason=str(e)))
   else:raise AssertionError('changed dependency accepted')
 fixture=D/'dependency-fixtures/aba.txt';fixture.write_text('A\n');p=pin(fixture);checked(p);fixture.write_text('B\n')
 try:checked(p)
 except ValueError:rejected=True
 else:raise AssertionError('mutation accepted')
 fixture.write_text('A\n');restored=checked(p)==b'A\n';assert restored
 put('dependency-audit-v1.json',dict(schema='Theory418DependencyAudit-v1',status='PASS',cases=guards,exact_inherited_prefix=True,inherited_services=281,total_services=283,original_files_mutated=False,aba=dict(copied_fixture=pin(fixture),intervening_change_rejected=True,restored_snapshot_accepted=True,permanent_mutation_history_certified=False),dependency_boundary='Selected repository dependencies checked before and after execution; external Sage packages and dynamically nested imports are not hermetic snapshots.',atomic_snapshot=False,ABA_history_monitor=False,automatic_promotions=0))
 print('PASS4dependencyguards,281unchangedservices,ABArestorationlimitation')
if __name__=='__main__':main()
