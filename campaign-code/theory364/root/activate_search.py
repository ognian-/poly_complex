"""Root sole digest activation after independent current4 preflight."""
import json,hashlib,shutil
from pathlib import Path
from copy import deepcopy
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
assert (R/'search-current.json').read_bytes()==(R/'theory363-search-current-v2.json').read_bytes()
stage='campaign-code/theory364/search-prep/theory364-search-revision-dependencies.staged.json';digest=pin(stage)['sha256'];assert digest=='7f09197e9512dadcb95b6a849826f4ffe1c16a315e5689f7e7509d9f74d1308c'
reviewpath='campaign-code/theory364/review/runtime/preactivation-review-v1.json';review=read(reviewpath);assert review['status']=='ACCEPTED_PENDING_ROOT_SOLE_ACTIVATION',review['status']
backend=R/'apoly/theory364_live_search_current.py';s=backend.read_text();assert s.count("EXTENSION_SHA='PENDING'")==1
assert hashlib.sha256(s.encode()).hexdigest()==read(stage)['reviewed_unactivated_backend']['sha256']
shutil.copyfile(R/stage,R/'theory364-search-revision-dependencies.json');backend.write_text(s.replace("EXTENSION_SHA='PENDING'",f"EXTENSION_SHA='{digest}'"))
cfg=deepcopy(read('theory363-search-current-v2.json'));cfg.update(schema='Theory364CurrentSearch-v1',backend='theory364_live_search_current',entrypoint='apoly/theory364_search.py',documentation_revision='theory364-v1',manual='theory364-search-manual-v1.md',data=read('theory364-publication.json')['current'],current_context_publication='theory364-publication.json',current_root_adjudication='theory364-commitment-adjudication-v1.json',retained_question_context='theory364-question-context-v1.json',source_context_manifest='theory364-source-context-manifest-v1.json',status='Root reviewed new current4 pin closure activated; actual watches/CLI checks pending at activation')
cfg['runtime_revision'].update(path='theory364-search-revision-dependencies.json',sha256=digest,operational_contract='campaign-code/theory364/search-prep/operational-contract-v1.json')
cfg['reviewed_external_source_branch'].update(manifest='theory364-external-sourcecards-v1.json',cards=9,sources=sorted({c['paper_id']for c in read('theory364-external-sourcecards-v1.json')['cards']}))
cfg['historical_serialization_repair']=cfg.pop('serialization_repair')
cfg['recurrent_lanes'].update(blind='campaign-code/theory364/blind/freeze-manifest.json',conditioned='halo-deltas/theory364/manifest.json',corpus=['campaign-code/theory364/geometry/manifest-v2.json','campaign-code/theory364/rdic-density/manifest-v2.json','campaign-code/theory364/work2-fold/manifest-v1.json'],orthogonal='campaign-code/theory364/rdic-density/global-orientation-Nambu-proof-v1.md',trajectory='theory364-policy-lane.json')
write('theory364-search-current-v1.json',cfg);shutil.copyfile(R/'campaign-code/theory364/root/manual-draft.md',R/'theory364-search-manual-v1.md')
for target,source in [('search-current.json','theory364-search-current-v1.json'),('search-manual.md','theory364-search-manual-v1.md')]:shutil.copyfile(R/source,R/target)
write('theory364-search-activation-v1.json',dict(schema='Theory364RootSearchActivation-v1',adjudicated_by='root',created_utc=datetime.now(timezone.utc).isoformat(),previous=pin('theory363-search-activation-v2.json'),backend=pin('apoly/theory364_live_search_current.py'),configuration=pin('theory364-search-current-v1.json'),manual=pin('theory364-search-manual-v1.md'),dependencies=pin('theory364-search-revision-dependencies.json'),independent_review=pin(reviewpath),accepted_local_guards=['Trusted local non-restorable Linux metadata and process/kernel; no adversarial concurrent writer or arbitrary-memory tamper claim','Complete original Parent362 and all retained3/current4 SHA/eager closure before metadata use','Changed signatures stable expected SHA; mismatch poisons; no autoheal/reseal or automatic native promotion'],eager_source_runtime_tests_pending=True,new_native_rules=0,new_native_interfaces=0,automatic_promotions=0))
ledger=R/'discovery-frontier/commitments-v1.jsonl';events=[json.loads(s)for s in ledger.read_bytes().splitlines()];assert events[-1]['sequence']==571
scope=read('campaign-code/theory364/execution-scope-v1.json');e=dict(schema='ResearchCommitmentEvent-v1',sequence=572,event='change',scope_id=scope['scope_id'],reason='Root activates reviewed actual current4 eager data/context/cards and full source closure; all63 full original and every current facet/action/candidate must run fresh watched branches.',changes=dict(commitment_ids=[q['commitment_id']for q in scope['questions']],lines=['Current4 source/typed atlas'],inputs=['theory364-search-current-v1.json','theory364-publication.json','theory364-external-sourcecards-v1.json']),evidence=[pin('theory364-search-activation-v1.json')],automatic_promotions=0)
with ledger.open('a')as f:f.write(json.dumps(e,sort_keys=True)+'\n')
print('ACTIVATED current4 sole digest; latest all63 change572; actual afterchange watches required')
