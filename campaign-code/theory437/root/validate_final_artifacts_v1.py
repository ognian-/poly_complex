"""Check installed bytes and current pointers; reuse actual reviewed math/runtime."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
R=Path(__file__).resolve().parents[3]
P='campaign-code/theory437/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_text())
seen={}
def refs(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=set(x):
   p=x['path'];actual=seen.setdefault(p,pin(p));assert all(actual[k]==x[k] for k in ['bytes','sha256']),(p,x,actual)
  for y in x.values():refs(y)
 elif isinstance(x,list):
  for y in x:refs(y)
for p in ['research-frontier-current.json','theory437-discovery-backlog-v1.json',
 P+'root/campaign-close-v1.json',P+'root/closure-plan-v1.json',P+'root/receiver-overlay-v2.json',
 P+'review-math/synthesis-review-v1.json',P+'review-math/closure-predicates-review-v1.json',
 P+'review-math/final-root-selection-review-v1.json',P+'review-runtime/public-review-v2.json']:
 value=read(p)
 if p==P+'review-runtime/public-review-v2.json':
  # The review deliberately preceded alias activation. Its before/after pins
  # identify the immutable436 snapshots, not the subsequently activated aliases.
  for alias,ref in value['alias_pins_before_and_after'].items():
   old=pin({'search-current.json':'theory436-search-current-v1.json','search-manual.md':'theory436-search-manual-v1.md'}[alias])
   assert all(ref[k]==old[k] for k in ['bytes','sha256'])
  refs({k:v for k,v in value.items() if k!='alias_pins_before_and_after'})
 else:refs(value)
# Historical dependency tables are dated provenance, not live contracts.
# Validate that they remain exactly the inherited snapshot rather than testing
# their historical hashes against today's unrelated file contents.
config=read('theory437-search-current-v2.json')
baseline=read('theory436-search-current-v1.json')
historical=[]
for key,value in config.items():
 if key.startswith('historical_'):
  assert value==baseline[key],key
  historical.append(key)
 elif key=='policy_bound_native_search':
  policy=value['current_policy']
  assert policy==baseline[key]['current_policy']
  failure=read(P+'review-runtime/native-routing-failure-v1.json')
  assert policy['path']=='AGENTS.md'
  assert {k:policy[k] for k in ['bytes','sha256']}==failure['expected_AGENTS']
  assert {k:pin('AGENTS.md')[k] for k in ['bytes','sha256']}==failure['actual_AGENTS']
  assert config['known_runtime_limitations'][0]['obligation']=='search-native-policy-migration-437'
  refs({k:v for k,v in value.items() if k!='current_policy'})
 else:refs(value)
stage=read(P+'publication/publication-stage-v1.json')
for row in stage['outputs']:
 assert pin(row['destination'])==row['expected']
 assert (R/row['destination']).read_bytes()==(R/row['staged']['path']).read_bytes()
for alias,target in [('search-current.json','theory437-search-current-v2.json'),('search-manual.md','theory437-search-manual-v2.md')]:
 assert (R/alias).read_bytes()==(R/target).read_bytes()
ledger=read(P+'continuity/staged-v1/staging-manifest.json')
assert read('discovery-frontier/commitments-current-v1.json')['manifest']==ledger['proposed_manifest']
refs(ledger['proposed_manifest'])
assert read('search-current.json')['known_runtime_limitations'][0]['obligation']=='search-native-policy-migration-437'
files=subprocess.check_output(['git','ls-files','-mo','--exclude-standard','-z'],cwd=R).split(b'\0')
files+=subprocess.check_output(['git','diff','--cached','--name-only','-z'],cwd=R).split(b'\0')
files=sorted(set(x.decode() for x in files if x))
sizes=[(p,(R/p).stat().st_size)for p in files if(R/p).is_file()]
assert sizes and max(n for p,n in sizes)<100_000_000
subprocess.run(['git','diff','--check'],cwd=R,check=True)
staged_check=subprocess.run(['git','diff','--cached','--check'],cwd=R,text=True,capture_output=True)
warnings=[line for line in staged_check.stdout.splitlines() if line and not line.startswith('+')]
allowed={P+'publication/services/requests/oversized-v1.json'}|{
 P+'review-runtime/requests-v1/'+ident+'-oversized.json' for ident in
 ['t437-curved-marked-cycle-checked-v1','t437-k3-integral-quotient-checked-v1','t437-octic-pham-descent-checked-v1']}
assert staged_check.returncode in (0,2) and not staged_check.stderr
for line in warnings:
 path,line_number,message=line.split(':',2)
 assert path in allowed and line_number=='1' and message.strip() in ['trailing whitespace.','new blank line at EOF.'],line
 raw=(R/path).read_bytes();assert len(raw)>65536 and not raw.strip(),path
result=dict(schema='Theory437FinalArtifactValidation-v1',status='PASS',direct_current_pins_verified=len(seen),
 installed_publication_outputs_verified=len(stage['outputs']),current_search_aliases_exact=True,
 current_ledger_manifest=ledger['proposed_manifest'],mathematical_review=pin(P+'review-math/final-root-selection-review-v1.json'),
 historical_tables_preserved_exactly=historical,documented_blocked_live_pin='policy_bound_native_search.current_policy: AGENTS.md',
 runtime_review=pin(P+'review-runtime/public-review-v2.json'),closure_review=pin(P+'continuity/closure-review-v1.json'),
 native_execution='Explicit inherited failure retained; current policy gate not bypassed.',
 changed_files_checked=len(sizes),maximum_changed_file=dict(zip(['path','bytes'],max(sizes,key=lambda x:x[1]))),
 every_changed_file_under_100MB=True,git_diff_check='PASS except four deliberately oversized whitespace-only hostile fixtures',
 deliberate_staged_whitespace_controls=[pin(p) for p in sorted(allowed)] if warnings else [],automatic_promotions=0,
 scope='Exact installed/current artifacts; no unnecessary historical mathematics replay. Raw source HTML and hostile JSON bytes are preserved.')
(R/P/'root/final-artifact-validation-v1.json').write_text(json.dumps(result,indent=2)+'\n')
print(json.dumps({k:result[k] for k in ['status','direct_current_pins_verified','installed_publication_outputs_verified','current_search_aliases_exact','every_changed_file_under_100MB','git_diff_check']},indent=2))
