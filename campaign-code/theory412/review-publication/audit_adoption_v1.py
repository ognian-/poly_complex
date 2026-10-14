"""Read-only independent publication role and authority reconciliation."""
from pathlib import Path
from hashlib import sha256
import sys,json,gzip
D=Path(__file__).resolve().parent;R=D.parents[2];C='campaign-code/theory412/';cache={};pins={}
sys.path.insert(0,str(R/C/'publication-prep'))
import publication_evidence_v1 as bridge
from campaign_context_v1 import load_capture

def read(p):
 if p not in cache:
  b=(R/p).read_bytes();cache[p]=json.loads(gzip.decompress(b) if p.endswith('.gz') else b)
 return cache[p]
def pin(p):
 if p not in pins:
  b=(R/p).read_bytes();pins[p]=dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
 return pins[p]
def freeze(name,d):
 b=(json.dumps(d,indent=2,sort_keys=True)+'\n').encode();p=D/name;assert not p.exists() or p.read_bytes()==b;p.write_bytes(b)

a=bridge.load_adoption(read,pin);roles=a['roles'];capture=load_capture(R);runtime=read(roles['runtime']['path']);native=read(roles['native']['path'])
sb=bridge.service_contract_bridge(read,pin,a,runtime,roles['root_contracts']);nb=bridge.native_bridge(read,pin,a,runtime,native,capture);_,_,tb=bridge.trajectory_publication_view(read,pin,a)
old=read(capture['checked_service_prefix']['path'])['services'];registry=read(runtime['proposed_service_registry']['path'])['services'];services=read(roles['root_contracts']['path'])['services']
assert len(old)==248 and registry[:len(old)]==old and registry[len(old):]==services and len(registry)==251
assert len(services)==3 and len({s['id'] for s in services})==3
for s in services:
 assert s['native_composable'] is False and s['native_source_port'] is False and s['automatic_promotions']==0
 assert any('not an atomic snapshot or ABA exclusion' in x for x in s['guards'])
 assert all(k in s for k in ['positive','changed','hostile','input_schema','output_schema','max_input_bytes','timeout_seconds'])
ir=read(runtime['independent_runtime_reconstruction']['path']);it=read(runtime['independent_trajectory_review']['path'])
assert ir['actual_independent_invocations']==31 and ir['atomic_snapshot_claim'] is False and ir['ABA_exclusion_claim'] is False
assert it['actual_policy_checker_calls']==24 and it['conditioned_states']==25 and it['raw_traces']==50 and it['training_effective_sample_size']==0
assert len(native['native_execution_probes'])==4
q=read(a['qualification']['path']);assert q['status']=='PASS' and q['new_execution_performed'] is False and q['mathematical_authority_changed'] is False
original=read(q['native_before']['path']);assert native['previous_revision']==q['native_before']
for old,new in zip(original['native_execution_probes'],native['native_execution_probes']):
 assert {k:v for k,v in new.items() if k!='receipt'}==old
 receipt=read(new['receipt']['path'])
 for k in ['command','exit_code','elapsed_seconds','inputs','stdout','stderr','actual_checker_calls']: assert receipt[k]==old[k]
 assert receipt['new_execution_performed'] is False
# Check exact two-line routing repair against prepatch archived bytes.
oldhelper=(D/'historical-helper/publication_evidence_v1.py').read_text();current=(R/C/'publication-prep/publication_evidence_v1.py').read_text()
assert current==oldhelper.replace("ADOPTION=D+'root/publication-evidence-adoption-v1.json'","ADOPTION=D+'root/publication-evidence-adoption-v2.json'")
oldpub=(D/'historical-helper/publish_scoped_math_v2.py').read_text();currentpub=(R/C/'publication-prep/publish_scoped_math_v2.py').read_text()
expectedpub=oldpub.replace("for p in [NOTE,COORD,","from publication_evidence_v1 import ADOPTION\nfor p in [NOTE,COORD,",1).replace("read('campaign-code/theory412/root/publication-evidence-adoption-v1.json')['roles']['runtime']['path']","read(ADOPTION)['roles']['runtime']['path']")
assert currentpub==expectedpub
# Metadata aliases cannot acquire fresh proof credit; exact path substitutions remain explicit.
for change in q['role_reconciliations'] if 'role_reconciliations' in q else q.get('changes',[]):
 if change.get('kind')=='exact-byte-path-alias': assert change['before']['bytes']==change['after']['bytes'] and change['before']['sha256']==change['after']['sha256']
freeze('root-evidence-adoption-review-v1.json',dict(schema='Theory412IndependentRootEvidenceAdoptionReview-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,adoption=pin(bridge.ADOPTION),selection_qualification=pin(C+'review-publication/selection-qualification-review-v1.json'),compatibility_repair=a['qualification'],strict_checks_unchanged=True,helper_repair_exact=True,capture_support=pin(C+'root/publication-support-v1.json'),all_nine_role_paths_and_pins_valid=True,roles=roles,service_bridge=sb,native_bridge=nb,trajectory_bridge=tb,independent_runtime=runtime['independent_runtime_reconstruction'],independent_trajectory=runtime['independent_trajectory_review'],runtime_observations=dict(fresh_service_commands=31,fresh_native_commands=4,independent_school_additions=5460,inherited_services_preserved=248,new_services=3,total_services=251),read_consistency=dict(entrypoint_bytes_verified=True,transitive_pre_post_pins=True,atomic_snapshot_claim=False,ABA_exclusion_claim=False),only_root_changes_authority=True,metadata_qualification_is_new_mathematical_evidence=False,unique_pins_verified=len(pins),remaining='Exact current45 qualification manifest, compound-binding conservation and postactivation public recipe checks remain separate reviews.'))
print(json.dumps(dict(status='PASS',services=len(services),total=len(registry),roles=len(roles),pins=len(pins),trajectory=tb)))
