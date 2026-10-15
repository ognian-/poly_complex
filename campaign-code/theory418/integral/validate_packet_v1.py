"""Integrity/coverage validation; no substitute for independent math review."""
from pathlib import Path
import json,gzip,hashlib,sys
sys.path.insert(0,str(Path(__file__).parent))
from family_specs_v1 import FAMILIES,MAP
D=Path(__file__).parent
def load(p):
 b=Path(p).read_bytes();return json.loads(gzip.decompress(b)if str(p).endswith('.gz')else b)
op=load('campaign-code/theory418/root/opening/integral-history-portfolio-v1.json')
rs=load(D/'proposed-records-v1.json')['records'];assert sorted(r['ordinal']for r in rs)==op['ordinal_list']==sorted(MAP)
for r in rs:
 assert r['remaining_operand'] and r['next_exact_test'] and r['evidence']
 assert r['automatic_promotions']==0 and not r['full_parent_closed'] and not r['native_composable']
for k,f in FAMILIES.items():
 if f.get('peer_input'):assert f['effort']==f['source_effort']==0
 else:assert f['effort']>0 and f['source_effort']<=f['effort']
checked={}
def inspect(z):
 if isinstance(z,dict):
  if all(k in z for k in ['path','sha256','bytes']):
   p=z['path'];key=(p,z['sha256'],z['bytes'])
   if key not in checked:
    b=Path(p).read_bytes();assert len(b)==z['bytes']and hashlib.sha256(b).hexdigest()==z['sha256'],p;checked[key]=len(b)
  for v in z.values():inspect(v)
 elif isinstance(z,list):
  for v in z:inspect(v)
for fn in ['proposed-records-v1.json','root-producer-consumer-inputs-v1.json','source-to-execution-v1.json','new-discovery-candidates-v1.json','successor-tests-v1.json','effort-v1.json','check-receipts-v1.json','current-producer-comparisons-v1.json','literal-facet-handoff-v1.json.gz','literal-variant-passes-v1.json.gz','source-consumer-passes-v1.json','discovery-consumer-probes-v1.json.gz']:
 inspect(load(D/fn))
lit=load(D/'literal-facet-handoff-v1.json.gz')['rows'];assert sorted(r['current_array_index']for r in lit)==sorted(op['literal_binding_obligations']['mandatory_literal_binding_indices'])
for r in lit:assert not r['new_literal_closure'] and r['receiver_local_comparisons']
disc=load(D/'discovery-consumer-probes-v1.json.gz')['rows'];pairs={(r['discovery_id'],r['consumer_test_ordinal'])for r in disc};expected={(r['discovery_id'],r['consumer_test_ordinal'])for r in op['complete_current_discovery_consumers']};assert expected<=pairs
cov=load(D/'coverage-validation-v1.json');assert cov['record_count']==32
out=dict(schema='Theory418IntegralPacketValidation-v1',status='PASS-INTEGRITY-AND-COVERAGE',record_count=32,verified_external_and_local_pin_count=len(checked),literal_rows=len(lit),discovery_pairs=len(pairs),source_consumer_rows=len(load(D/'source-consumer-passes-v1.json')['rows']),all_own_files_below_100MB=all(p.stat().st_size<100_000_000 for p in D.iterdir()if p.is_file()),mathematical_review_is_separate=True,automatic_promotions=0)
assert out['all_own_files_below_100MB'];(D/'packet-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
