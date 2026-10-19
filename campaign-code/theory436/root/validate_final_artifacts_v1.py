"""Validate new installed bytes and current pointers, reusing exact runtime reviews."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
ROOT=Path(__file__).resolve().parents[3]
P='campaign-code/theory436/'
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((ROOT/p).read_bytes())
checked={}
def refs(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=set(x):
   p=x['path'];actual=checked.setdefault(p,pin(p));assert all(actual[k]==x[k] for k in ('bytes','sha256')),(p,x,actual)
  for y in x.values():refs(y)
 elif isinstance(x,list):
  for y in x:refs(y)
for p in ['research-frontier-current.json','theory436-discovery-backlog-v1.json',P+'root/campaign-close-v1.json',P+'root/closure-plan-v1.json',P+'review-math/paper-review-v2.json',P+'review-math/synthesis-review-v2.json',P+'review-runtime/final-review-v1.json']:
 refs(read(p))
stage=read(P+'publication/publication-stage-v1.json')
for item in stage['outputs']:
 assert pin(item['destination'])==item['expected']
 assert (ROOT/item['destination']).read_bytes()==(ROOT/item['staged']['path']).read_bytes()
assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory436-search-current-v1.json').read_bytes()
assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory436-search-manual-v1.md').read_bytes()
ledger=read(P+'continuity/staged-v1/staging-manifest.json')
assert read('discovery-frontier/commitments-current-v1.json')['manifest']==ledger['proposed_manifest']
refs(ledger['proposed_manifest'])
files=subprocess.check_output(['git','ls-files','-mo','--exclude-standard','-z'],cwd=ROOT).split(b'\0')
files=sorted(set(x.decode() for x in files if x))
sizes=[(p,(ROOT/p).stat().st_size) for p in files if (ROOT/p).is_file()]
assert sizes and max(n for p,n in sizes)<100_000_000
subprocess.run(['git','diff','--check'],cwd=ROOT,check=True)
receipt=dict(schema='Theory436FinalArtifactValidation-v1',status='PASS',direct_pins_verified=len(checked),installed_publication_outputs_verified=len(stage['outputs']),current_search_aliases_exact=True,current_ledger_manifest=ledger['proposed_manifest'],mathematical_and_public_runtime_checks_reused=pin(P+'review-runtime/final-review-v1.json'),historical_draft_archives=[pin(P+'review-math/preclarification-archives-v1.json'),pin(P+'paper/draft-manifest-v2.json')],changed_files_checked=len(sizes),maximum_changed_file=dict(zip(['path','bytes'],max(sizes,key=lambda x:x[1]))),every_changed_file_under_100MB=True,git_diff_check='PASS',automatic_promotions=0,scope='Installed current artifacts and direct current pointers; no unneeded replay of old mathematical checks.')
(ROOT/P/'root/final-artifact-validation-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt,indent=2))
