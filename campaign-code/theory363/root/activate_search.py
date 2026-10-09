"""Root sole activation of independently reviewed Theory363 local backend."""
import json,hashlib,shutil
from pathlib import Path
from datetime import datetime,timezone
from copy import deepcopy
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
assert (R/'search-current.json').read_bytes()==(R/'theory362-search-current-v1.json').read_bytes()
stage='campaign-code/theory363/search-prep/theory363-search-revision-dependencies.staged.json'
digest=pin(stage)['sha256'];assert digest=='539b0720f6b44d4195c08dee243319b571bab05b501d580a5b1d78175438149f'
backend=R/'apoly/theory363_live_search_current.py';old=backend.read_text();assert old.count("EXTENSION_SHA='PENDING'")==1
assert hashlib.sha256(old.encode()).hexdigest()=='580503cea8d9e5afa5f6291ee3dd719681d6cb029217c0d4436ae6520717601e'
review=read('campaign-code/theory363/review/runtime/preactivation-packet-v1.json');assert review['status']=='CONDITIONAL_LOCAL_CODE_ACCEPTED_ACTUAL_RUNTIME_PROSPECTIVE'
shutil.copyfile(R/stage,R/'theory363-search-revision-dependencies.json')
backend.write_text(old.replace("EXTENSION_SHA='PENDING'",f"EXTENSION_SHA='{digest}'"))
cfg=deepcopy(read('theory362-search-current-v1.json'))
for key,value in dict(schema='Theory363CurrentSearch-v1',backend='theory363_live_search_current',entrypoint='apoly/theory363_search.py',documentation_revision='theory363-v1',manual='theory363-search-manual-v1.md',current_context_publication='theory363-publication.json',current_root_adjudication='theory363-commitment-adjudication-v1.json',retained_question_context='theory363-question-context-v1.json',source_context_manifest='theory363-source-context-manifest-v1.json',status='Root-reviewed Theory363 typed delta with guarded local pin snapshot; actual eager runtime tests prospective at activation').items():cfg[key]=value
cfg['data']=read('theory363-publication.json')['current']
cfg['runtime_revision']=dict(path='theory363-search-revision-dependencies.json',sha256=digest,authority='Complete initial SHA authorization; conditional trusted local Linux metadata reuse; fail-stop; optional strict full-SHA',inherited_rules_unchanged=True,new_native_rules=0,operational_contract='campaign-code/theory363/search-prep/operational-contract-v1.json',root_profile='Truthful non-restorable local Linux metadata, trusted process/kernel, no adversarial concurrent writer; no arbitrary-filesystem equivalence or OS lease claim')
cfg['reviewed_external_source_branch']=dict(authority='selected source research recipes; no native inputs',cards=7,manifest='theory363-external-sourcecards-v1.json',mirrored_corpus_counts_changed=False,sources=['0806.1507v2','Andre-Bourbaki929-2005','1010.3922v1'])
cfg['recurrent_lanes']=dict(automatic_promotions=0,blind='campaign-code/theory363/blind/freeze-manifest.json',closure_required=True,conditioned='halo-deltas/theory363/manifest.json',corpus=['campaign-code/theory363/geometry/manifest-v1.json','campaign-code/theory363/rdic-density/manifest-v2.json','campaign-code/theory363/work2-fold/manifest-v1.json'],orthogonal='campaign-code/theory363/rdic-density/nambu-jet-proof-v1.md',trajectory='theory363-policy-lane.json')
write('theory363-search-current-v1.json',cfg)
shutil.copyfile(R/'campaign-code/theory363/root/manual-draft.md',R/'theory363-search-manual-v1.md')
shutil.copyfile(R/'theory363-search-current-v1.json',R/'search-current.json');shutil.copyfile(R/'theory363-search-manual-v1.md',R/'search-manual.md')
write('theory363-search-activation-v1.json',dict(schema='Theory363RootSearchActivation-v1',adjudicated_by='root',created_utc=datetime.now(timezone.utc).isoformat(),backend=pin('apoly/theory363_live_search_current.py'),configuration=pin('theory363-search-current-v1.json'),manual=pin('theory363-search-manual-v1.md'),dependencies=pin('theory363-search-revision-dependencies.json'),independent_review=pin('campaign-code/theory363/review/runtime/preactivation-packet-v1.json'),accepted_local_guards=review['guards'],nonclaims=review['nonclaims'],eager_source_runtime_tests_pending=True,new_native_rules=0,new_native_interfaces=0,automatic_promotions=0))
ledger=R/'discovery-frontier/commitments-v1.jsonl';events=[json.loads(s)for s in ledger.read_bytes().splitlines()];assert events[-1]['sequence']==496
scope=read('campaign-code/theory363/execution-scope-v1.json')
event=dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+1,event='change',scope_id=scope['scope_id'],reason='Root alone activates the reviewed Theory363 current data and conditional local software adapter; every complete original question and old/new facet requires actual watched current-backend pass.',changes=dict(commitment_ids=[q['commitment_id']for q in scope['questions']],lines=['Theory363 current atlas and search receiver'],inputs=['theory363-search-current-v1.json','theory363-publication.json','theory363-source-context-manifest-v1.json']),evidence=[pin('theory363-search-activation-v1.json'),pin('theory363-publication.json')],automatic_promotions=0)
with ledger.open('ab')as f:f.write((json.dumps(event,sort_keys=True)+'\n').encode())
print('ACTIVATED Theory363; actual runtime checks pending; ledger497')
