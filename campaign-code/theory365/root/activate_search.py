"""Root sole installation/digest activation after final independent staged review."""
import json,hashlib,shutil,argparse,re
from pathlib import Path
from copy import deepcopy
from datetime import datetime,timezone
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
p=argparse.ArgumentParser();p.add_argument('--review',required=True);p.add_argument('--stage-version',default='v1');a=p.parse_args()
assert(R/'search-current.json').read_bytes()==(R/'theory364-search-current-v1.json').read_bytes()
review=read(a.review);assert review.get('status')=='ACCEPTED_PENDING_ROOT_SOLE_ACTIVATION',review.get('status')
prep='campaign-code/theory365/runtime-prep/'
runtime=prep+'theory365-runtime-dependencies.staged-'+a.stage_version+'.json';extension=prep+'theory365-search-revision-dependencies.staged-'+a.stage_version+'.json'
rt=read(runtime);ex=read(extension);assert rt['root_review_accepted']is True and ex['root_review_accepted']is True
assert rt['native_rules']==ex['native_rules']==423 and rt['native_interfaces']==ex['native_interfaces']==435
packet=read(prep+'prepared-packet-v1.json')
reviewed={ref['path']:ref for ref in review['staged_manifest_refs']}
for path in (runtime,extension):assert path in reviewed and pin(path)['sha256']==reviewed[path]['sha256']
assert review['prepared_packet_ref']['path']==prep+'prepared-packet-v1.json' and pin(prep+'prepared-packet-v1.json')['sha256']==review['prepared_packet_ref']['sha256']
for c in packet['code']:
 assert pin(c['draft_path'])['sha256']==c['sha256'] and not(R/c['target_path']).exists()
for name,constant in [('theory365_services.py','DEPENDENCY_SHA'),('theory365_live_search_current.py','EXTENSION_SHA')]:
 assert len(re.findall('^'+constant+"='PENDING'$",(R/(prep+'apoly/'+name)).read_text(),re.M))==1
for c in packet['code']:
 src=c['draft_path'];target=c['target_path'];assert pin(src)['sha256']==c['sha256'];assert not(R/target).exists();shutil.copyfile(R/src,R/target)
service=R/'apoly/theory365_services.py';backend=R/'apoly/theory365_live_search_current.py';ss=service.read_text();bs=backend.read_text()
assert len(re.findall("^DEPENDENCY_SHA='PENDING'$",ss,re.M))==1 and len(re.findall("^EXTENSION_SHA='PENDING'$",bs,re.M))==1
assert hashlib.sha256(ss.encode()).hexdigest()==rt['reviewed_unactivated_service']['sha256'];assert hashlib.sha256(bs.encode()).hexdigest()==ex['reviewed_unactivated_backend']['sha256']
shutil.copyfile(R/runtime,R/'theory365-runtime-dependencies.json');service.write_text(re.sub("^DEPENDENCY_SHA='PENDING'$","DEPENDENCY_SHA='"+pin(runtime)['sha256']+"'",ss,count=1,flags=re.M))
assert pin('apoly/theory365_services.py')['sha256']==next(q['sha256']for q in ex['pins']if q['path']=='apoly/theory365_services.py')
shutil.copyfile(R/extension,R/'theory365-search-revision-dependencies.json');backend.write_text(re.sub("^EXTENSION_SHA='PENDING'$","EXTENSION_SHA='"+pin(extension)['sha256']+"'",bs,count=1,flags=re.M))
cfg=deepcopy(read('theory364-search-current-v1.json'));cfg.update(schema='Theory365CurrentSearch-v1',backend='theory365_live_search_current',entrypoint='apoly/theory365_search.py',documentation_revision='theory365-v1',manual='theory365-search-manual-v1.md',data=read('theory365-publication.json')['current'],current_context_publication='theory365-publication.json',current_root_adjudication='theory365-commitment-adjudication-v1.json',retained_question_context='theory365-question-context-v1.json',source_context_manifest='theory365-source-context-manifest-v1.json',status='Root reviewed current5 installed; actual current watches and CLI receipts are final gates')
cfg['runtime_revision'].update(path='theory365-search-revision-dependencies.json',sha256=pin(extension)['sha256'],operational_contract=prep+'operational-contract-v1.json')
cfg['reviewed_external_source_branch'].update(manifest='theory365-external-sourcecards-v1.json',cards=11,sources=sorted({c['paper_id']for c in read('theory365-external-sourcecards-v1.json')['cards']}))
cfg['recurrent_lanes'].update(blind='campaign-code/theory365/blind/freeze-manifest.json',conditioned='halo-deltas/theory365/manifest.json',corpus=['campaign-code/theory365/geometry/manifest-v1.json','campaign-code/theory365/clock-object/manifest-v1.json','campaign-code/theory365/higher-history/manifest-v1.json'],orthogonal='campaign-code/theory365/root/orthogonal/closed-moment-correspondence-proof-v1.md',trajectory='theory365-policy-lane.json')
cfg['explicit_literal_arithmetic_ports']=dict(new_native_rules=3,new_native_interfaces=3,rules=423,interfaces=435,finite_arithmetic_only=True,contract=prep+'operational-contract-v1.json',input_sort_inferred=False,SourceCard_cast=False,automatic_promotions=0)
write('theory365-search-current-v1.json',cfg);shutil.copyfile(R/'campaign-code/theory365/root/manual-draft.md',R/'theory365-search-manual-v1.md')
for target,src in [('search-current.json','theory365-search-current-v1.json'),('search-manual.md','theory365-search-manual-v1.md')]:shutil.copyfile(R/src,R/target)
write('theory365-search-activation-v1.json',dict(schema='Theory365RootSearchActivation-v1',adjudicated_by='root',created_utc=datetime.now(timezone.utc).isoformat(),previous=pin('theory364-search-activation-v1.json'),backend=pin('apoly/theory365_live_search_current.py'),service=pin('apoly/theory365_services.py'),configuration=pin('theory365-search-current-v1.json'),manual=pin('theory365-search-manual-v1.md'),dependencies=pin('theory365-search-revision-dependencies.json'),runtime_dependencies=pin('theory365-runtime-dependencies.json'),independent_review=pin(a.review),accepted_local_guards=['Trusted nonrestorable Linux metadata/process/kernel and no adversarial concurrent writer','Entire inherited SHA/source closure before first capture with423/435 engine alreadyinstalled','Changedsignature stableexpectedSHA; mismatch poisons; noautoheal/reseal','Exact supplied envelope/expectedgoal, finite rational arithmetic only; automatic_promotions0'],eager_source_runtime_tests_pending=True,new_native_rules=3,new_native_interfaces=3,automatic_promotions=0))
ledger=R/'discovery-frontier/commitments-v1.jsonl';events=[json.loads(s)for s in ledger.read_text().splitlines()];assert events[-1]['sequence']==643
scope=read('campaign-code/theory365/execution-scope-v1.json');e=dict(schema='ResearchCommitmentEvent-v1',sequence=644,event='change',scope_id=scope['scope_id'],reason='Root activates current5 typed atlas/source and three finite rational arithmetic ports; all63 original questions and all retained/new facets require actual later current watches.',changes=dict(commitment_ids=[q['commitment_id']for q in scope['questions']],lines=['search','Current5','poly','object-per-dimension','gamma','rdic'],inputs=['theory365-search-current-v1.json','theory365-publication.json','theory365-external-sourcecards-v1.json']),evidence=[pin('theory365-search-activation-v1.json')],automatic_promotions=0)
with ledger.open('a')as f:f.write(json.dumps(e,sort_keys=True)+'\n')
print('Rootactivated current5 exact423/435, ledger644; fresh allbranch watches pending')
