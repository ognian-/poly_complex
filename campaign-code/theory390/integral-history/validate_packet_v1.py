from pathlib import Path
from hashlib import sha256
import json,gzip,runpy,py_compile
D=Path(__file__).parent
def read(p):
 p=Path(p);b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
packet=read(D/'advisory-packet-v1.json');pins={};visited=set()
def walk(x):
 if isinstance(x,dict):
  assert x.get('automatic_promotions',0)==0
  if all(k in x for k in('path','bytes','sha256')):
   key=(x['path'],x['sha256']);pins[key]=x
  for v in x.values():walk(v)
 elif isinstance(x,list):
  for v in x:walk(v)
for p in D.glob('*.json'):walk(read(p))
for p in D.glob('*.json.gz'):walk(read(p))
for (path,digest),r in pins.items():
 b=Path(path).read_bytes();assert len(b)==r['bytes']and sha256(b).hexdigest()==digest,(path,'pinchanged')
owned=[1,2,3,4,5,6,7,16,25,28,36,37,38,39,40,42,44,46,48,53,54,55,58,67]
t=read(D/'per-test-results-v1.json');assert sorted(r['ordinal']for r in t['rows'])==owned and len(t['rows'])==24
h=read(D/'complete-binding-handoff-v1.json');a=read('campaign-code/theory390/prep/assignment-integral-history-v1.json');assert sorted(r['row_index']for r in h['rows'])==a['binding_row_indices'];assert sum(len(g['binding_indices'])for g in h['groups'].values())==750
for r in h['rows']:assert r['row_index']in h['groups'][r['exact_missing_guard_group']]['binding_indices']and not r['whole_binding_closed']
src=read(D/'literal-source-coverage-v1.json');assert sorted(r['ordinal']for r in src['rows'])==a['literal_source_action_ordinals']and all(not r['literal_source_action_closed']for r in src['rows'])
fresh=read(D/'fresh-source-pins-v1.json')
for r in fresh['reads']:
 lo,hi=r['lines'];span='\n'.join(Path(r['source']['path']).read_text().splitlines()[lo-1:hi]);assert sha256(span.encode()).hexdigest()==r['span_sha256']
service=runpy.run_path(str(D/'native_tag_service_v1.py'));bad=[{},dict(schema='wrong',word='00101'),dict(schema='Theory390TagRecorderInput-v1',word='1'),dict(schema='Theory390TagRecorderInput-v1',word='0'*13),dict(schema='Theory390TagRecorderInput-v1',word='01x'),dict(schema='Theory390TagRecorderInput-v1',word='00101',physical_force=True)]
for z in bad:
 try:service['execute'](z)
 except(ValueError,TypeError,KeyError):pass
 else:raise AssertionError('hostile input accepted')
assert read(D/'tag-public-hostile-output-v1.json')['status']=='guard-rejected'
for name in['positive','changed']:
 r=read(D/f'tag-public-{name}-output-v1.json');q=read(D/f'tag-{name}-output-v1.json.gz');assert r==q
for p in D.glob('*.py'):py_compile.compile(str(p),doraise=True)
out=dict(schema='Theory390IntegralPacketValidation-v1',unique_pins_checked=len(pins),owned_tests=24,literal_source_actions=22,bindings=750,exact_residual_groups=len(h['groups']),fresh_span_digests_checked=len(fresh['reads']),hostile_service_inputs_rejected=len(bad),public_results_match_direct_results=True,all_scripts_compile=True,authority='Integrity and typed guard validation; mathematical exact assertions live in the producer scripts and fresh root review.',automatic_promotions=0)
(D/'validation-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n');print(out)
