"""Install only the exact root-admitted and canonical-checked Theory434 closure plan."""
import argparse,hashlib,json,sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
sys.path.insert(0,str(ROOT/'campaign-code/theory424/ledger-engineering'))
import segmented_ledger_v1 as L

def pin(path):
 p=ROOT/path;b=p.read_bytes();return dict(path=path,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def verified(ref):
 assert pin(ref['path'])==ref,ref['path']
 return ref
def checked(ref):
 verified(ref)
 return json.loads((ROOT/ref['path']).read_text())
def verify_embedded(value,seen=None):
 seen=set() if seen is None else seen
 if isinstance(value,dict):
  if {'path','sha256','bytes'}<=value.keys():
   ref={k:value[k] for k in ['path','sha256','bytes']};key=(ref['path'],ref['sha256'],ref['bytes'])
   if key not in seen:verified(ref);seen.add(key)
  for child in value.values():verify_embedded(child,seen)
 elif isinstance(value,list):
  for child in value:verify_embedded(child,seen)
 return seen
def main(admission):
 a=json.loads((ROOT/admission).read_text())
 assert a['schema']=='Theory434RootClosureInstallationAdmission-v1' and a['root_adjudicated'] is True and a['adjudicated_by']=='root' and a['automatic_promotions']==0
 assert a['implementation']==pin('campaign-code/theory434/root/install_closure_v1.py')
 report=checked(a['reviewed_plan']);assert report['status']=='PREPARED-NOT-INSTALLED'
 inp=checked(report['root_admission']);checked(inp['executed_scope']);succ=checked(inp['successor_scope'])
 assert succ['campaign']=='Theory435' and succ['campaign_opened'] is False and succ['successor_requires_new_authorization'] is True
 assert succ['canonical_commitment_counts']['total']==485 and succ['canonical_commitment_counts']['pending']==275
 checked(inp['root_continuity_admission']);suffixref=inp['event_suffix'];assert pin(suffixref['path'])==suffixref
 oldlegacy=pin(L.LEGACY)
 assert oldlegacy==report['legacy_immutable']
 with L.root_lock(ROOT) as lock:
  verified_inputs=verify_embedded(a)
  verify_embedded(inp,verified_inputs)
  verify_embedded(checked(inp['root_continuity_admission']),verified_inputs)
  executed=checked(inp['executed_scope']);verify_embedded(executed['closure_evidence'],verified_inputs)
  snap=L.LedgerSnapshot(ROOT)
  assert snap.manifest_ref==report['base_manifest']
  plan=L.prepare_append(snap,(ROOT/suffixref['path']).read_bytes())
  assert plan.manifest_ref==report['closing_manifest'] and plan.alias.decode()==report['new_alias']
  assert hashlib.sha256(plan.expected_alias).hexdigest()==report['expected_alias_sha256']
  expected={}
  for row in report['outputs']:
   ref=row['staged'];assert pin(ref['path'])==ref
   expected[row['destination']]=(ROOT/ref['path']).read_bytes()
  assert plan.outputs==expected
  result=L.install(plan,lock)
 assert pin(L.LEGACY)==oldlegacy==report['legacy_immutable']
 result.update(schema='Theory434RootClosureInstallation-v1',root_adjudicated=True,adjudicated_by='root',admission=pin(admission),reviewed_plan=a['reviewed_plan'],legacy_immutable=oldlegacy,successor_scope=inp['successor_scope'],executed_scope=inp['executed_scope'],canonical_commitment_counts=succ['canonical_commitment_counts'],installed_canonical_validation_still_required=True)
 dest=ROOT/'campaign-code/theory434/root/canonical-closure-install-v1.json';assert not dest.exists();dest.write_text(json.dumps(result,sort_keys=True,separators=(',',':'))+'\n');print(json.dumps(result,indent=2))
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--admission',required=True);main(p.parse_args().admission)
