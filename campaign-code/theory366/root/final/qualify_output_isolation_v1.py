"""Append-only operator qualification after all current Source instances close."""
from pathlib import Path
from hashlib import sha256
import json,re
R=Path(__file__).resolve().parents[4]
T='campaign-code/theory366/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(p,x):
 q=R/p;assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
post=read(T+'postchange/current-v3/receipt.json')
assert post['status']=='PASS' and post['request_count']==240 and post['uncaptured_branches']==0
old=read('theory366-search-current-v1.json')
assert (R/'search-current.json').read_bytes()==(R/'theory366-search-current-v1.json').read_bytes()
manual=(R/'theory366-search-manual-v1.md').read_text()
assert (R/'search-manual.md').read_text()==manual
qualified=manual.replace('Immutable snapshots are `theory366-search-current-v1.json` and `theory366-search-manual-v1.md`.','Current immutable snapshots are `theory366-search-current-v2.json` and `theory366-search-manual-v2.md`. The completed mathematical watch and eleven tested recipes remain frozen under v1, with identical backend, data, capabilities and command text.')
qualified+='''

## Outputs during a live metadata-verified search

Pre-create an unpinned child directory for results before constructing the live
search instance. While it is open, write results only inside such a child that
contains no pinned evidence. The route guard checks ancestor-directory metadata:
creating or removing a sibling filename beside pinned evidence can reject the
instance even when every pinned file's bytes are unchanged. Editing pinned
inputs, committing or changing Git metadata also requires closing the instance
first. Complete all output-directory preparation before a fresh instance's full
SHA authorization; a failed instance stays failed and cannot be resealed.

Theory366 preserved the actual directory-route rejection, its fourteen completed
queries and the closed instance. A quiet fresh instance reauthorized the complete
expected pin map, continued those unchanged results without replay. A subsequent 33-term new-result
watch exceeded the inherited source-slot query limit of 32 distinct shlex terms.
That closed failure and all 207 completed receipts were retained; the final fresh
instance used a 22-term semantic watch for the same full mathematical question
and completed the remaining 33 calls without replay. Full question/context and
guard records remain intact. Use at most 32 distinct shlex terms for federated
queries; a rejected lexical watch is not a mathematical no-path result. See [the failure](campaign-code/theory366/postchange/failed-instance-v1.json)
[the lexical failure](campaign-code/theory366/postchange/failed-instance-v2.json),
and [the complete continuation](campaign-code/theory366/postchange/current-v3/receipt.json).
This is an operational qualification of the existing guard, with no changed
mathematical data, registry, backend or authority boundary. The eleven command
recipes above are byte-for-byte identical to the tested frozen v1 recipes.
'''
assert re.findall(r'```bash\n(.*?)```',manual,re.S)==re.findall(r'```bash\n(.*?)```',qualified,re.S)
mp='theory366-search-manual-v2.md';assert not(R/mp).exists();(R/mp).write_text(qualified)
qp=T+'root/final/output-isolation-qualification-v1.json'
write(qp,dict(schema='Theory366SearchOutputIsolationQualification-v1',status='PASS',root_adjudicated=True,operational_documentation_only=True,old_configuration=pin('theory366-search-current-v1.json'),old_manual=pin('theory366-search-manual-v1.md'),current_manual=pin(mp),actual_complete_current_watch=pin(T+'postchange/current-v3/receipt.json'),preserved_rejection=pin(T+'postchange/failed-instance-v1.json'),preserved_query_validation_rejection=pin(T+'postchange/failed-instance-v2.json'),qualified_semantic_watch=pin(T+'postchange/query-qualification-v1.json'),tested_recipes=pin(T+'review/runtime/current-cli-v1/resume-v2/receipt.json'),command_blocks_unchanged=True,backend_and_math_data_unchanged=True,native_registry_unchanged=True,new_Source_instances=0,old_proof_replays=0,automatic_promotions=0))
new=dict(old,documentation_revision='theory366-v2',manual=mp,metadata_output_isolation=pin(qp),frozen_completed_watch_configuration=pin('theory366-search-current-v1.json'))
assert {k:v for k,v in new.items() if k not in ('documentation_revision','manual','metadata_output_isolation','frozen_completed_watch_configuration')}=={k:v for k,v in old.items() if k not in ('documentation_revision','manual')}
cp='theory366-search-current-v2.json';write(cp,new)
(R/'search-current.json').write_bytes((R/cp).read_bytes());(R/'search-manual.md').write_bytes((R/mp).read_bytes())
write(T+'root/final/documentation-activation-v1.json',dict(schema='Theory366RootDocumentationActivation-v1',status='PASS',configuration=pin(cp),manual=pin(mp),qualification=pin(qp),backend_and_math_data_unchanged=True,commands_unchanged=True,sole_root_activation=True,automatic_promotions=0))
print('PASS operational documentation v2; identical backend/math data/eleven recipes; v1 evidence retained')
