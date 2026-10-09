"""Root additive activation after actual three-card index serialization failure."""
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
assert (R/'search-current.json').read_bytes()==(R/'theory363-search-current-v1.json').read_bytes()
stage='campaign-code/theory363/search-prep/theory363-search-revision-dependencies.staged-v2.json'
digest=pin(stage)['sha256'];assert digest=='43f026c8be924a7d088cc11e73c65cbbadc8cb6d2757a37b72b2e49ee37af31c'
review=read('campaign-code/theory363/review/runtime/correction-review-v2.json');assert review['status']=='PASS_PREACTIVATION_ACTUAL_CARD_INDEX'
backend=R/'apoly/theory363_live_search_current_v2.py';s=backend.read_text();assert hashlib.sha256(s.encode()).hexdigest()=='492f01b48b7d3e2b1d79b36badf14b6143f7ee78bee5993ddb02103611d74140';assert s.count("EXTENSION_SHA='PENDING'")==1
shutil.copyfile(R/stage,R/'theory363-search-revision-dependencies-v2.json');backend.write_text(s.replace("EXTENSION_SHA='PENDING'",f"EXTENSION_SHA='{digest}'"))
cfg=deepcopy(read('theory363-search-current-v1.json'));cfg.update(backend='theory363_live_search_current_v2',entrypoint='apoly/theory363_search_v2.py',documentation_revision='theory363-v2',manual='theory363-search-manual-v2.md',schema='Theory363CurrentSearch-v2',status='Root-reviewed additive actual SourceCard text serialization repair; actual full runtime check prospective at activation')
cfg['runtime_revision'].update(path='theory363-search-revision-dependencies-v2.json',sha256=digest)
cfg['reviewed_external_source_branch']['manifest']='theory363-external-sourcecards-v2.json';cfg['serialization_repair']=dict(prior_activation=pin('theory363-search-activation-v1.json'),failed_runtime=pin('campaign-code/theory363/review/runtime/failed-attempt-packet-v1.json'),repair_review=pin('campaign-code/theory363/review/runtime/correction-review-v2.json'),no_automatic_fallback=True)
write('theory363-search-current-v2.json',cfg)
manual=(R/'theory363-search-manual-v1.md').read_text().replace('apoly/theory363_search.py','apoly/theory363_search_v2.py').replace('theory363-search-current-v1.json','theory363-search-current-v2.json').replace('theory363-external-sourcecards-v1.json','theory363-external-sourcecards-v2.json')
manual+='\nThe actual first Theory363 Source initialization failed because three new advisory cards lacked index text. The corrected v2 inventory derives those strings from the existing guarded descriptions; failed v1 evidence and activation remain versioned. Current routing uses the independently reviewed v2 backend and its explicit dependency closure.\n'
assert not (R/'theory363-search-manual-v2.md').exists();(R/'theory363-search-manual-v2.md').write_text(manual)
for target,source in [('search-current.json','theory363-search-current-v2.json'),('search-manual.md','theory363-search-manual-v2.md')]:shutil.copyfile(R/source,R/target)
write('theory363-search-activation-v2.json',dict(schema='Theory363RootSearchActivation-v2',adjudicated_by='root',created_utc=datetime.now(timezone.utc).isoformat(),previous=pin('theory363-search-activation-v1.json'),backend=pin('apoly/theory363_live_search_current_v2.py'),configuration=pin('theory363-search-current-v2.json'),manual=pin('theory363-search-manual-v2.md'),dependencies=pin('theory363-search-revision-dependencies-v2.json'),independent_review=pin('campaign-code/theory363/review/runtime/correction-review-v2.json'),accepted_local_guards=read('theory363-search-activation-v1.json')['accepted_local_guards'],eager_source_runtime_tests_pending=True,new_native_rules=0,new_native_interfaces=0,automatic_promotions=0))
ledger=R/'discovery-frontier/commitments-v1.jsonl';events=[json.loads(s)for s in ledger.read_bytes().splitlines()];assert events[-1]['sequence']==497
scope=read('campaign-code/theory363/execution-scope-v1.json');event=dict(schema='ResearchCommitmentEvent-v1',sequence=len(events)+1,event='change',scope_id=scope['scope_id'],reason='Root explicitly activates corrected actual index serialization after failed first Source; all complete current watches rerun against final v2.',changes=dict(commitment_ids=[q['commitment_id']for q in scope['questions']],lines=['Theory363 advisory source index'],inputs=['theory363-search-current-v2.json','theory363-external-sourcecards-v2.json']),evidence=[pin('theory363-search-activation-v2.json')],automatic_promotions=0)
with ledger.open('ab')as f:f.write((json.dumps(event,sort_keys=True)+'\n').encode())
print('ACTIVATED corrected Theory363 v2; actual runtime prospective; latest change498')
