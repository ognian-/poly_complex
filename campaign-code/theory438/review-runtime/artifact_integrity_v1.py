"""Read-only installed artifact audit, after root closure and alias activation.

No mathematical/runtime tests, admissions, aliases, or ledger writes occur.
Historical tables are compared to their baseline, not interpreted as live pins.
"""
from pathlib import Path
from hashlib import sha256
import json, os, subprocess, sys

ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
P='campaign-code/theory438/';BASE='509623ec07e4bd5775a7d947eafb429886b69513'
checked={};historical=[];tests=[]
def read(path):return json.loads((ROOT/path).read_bytes())
def pin(path):
    raw=(ROOT/path).read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def verify(ref):
    assert type(ref['bytes']) is int and ref['bytes']>=0
    actual=pin(ref['path']);assert actual=={k:ref[k] for k in actual},ref['path']
    checked[ref['path']]=actual
def walk(value,route=''):
    if type(value) is dict:
        if {'path','bytes','sha256'}<=value.keys():verify(value)
        else:
            for key,child in value.items():
                if key.startswith('historical_'):historical.append(route+'/'+key)
                else:walk(child,route+'/'+key)
    elif type(value) is list:
        for i,child in enumerate(value):walk(child,route+'/'+str(i))
def zero(value):
    if type(value) is dict:
        for key,child in value.items():
            if key in ('automatic_promotions','deferred_execution_credit'):
                assert type(child) is int and child==0,(key,child)
            if not key.startswith('historical_'):zero(child)
    elif type(value) is list:
        for child in value:zero(child)
def passed(name,**details):
    tests.append(dict(check=name,status='PASS',**details));print(name,'PASS',flush=True)

config=read('theory438-search-current-v2.json');old=read('theory438-search-current-v1.json')
frontier=read('research-frontier-current.json');backlog=read('theory438-discovery-backlog-v1.json')
close=read(P+'root/campaign-close-v1.json');installed=read(P+'root/closure-installation-v1.json')
assert close['status']=='COMPLETE-SCOPED-CAMPAIGN' and close['adjudicated_by']=='root'
assert installed['status']=='INSTALLED' and installed['event_count']==6065
assert frontier['active_campaign'] is None and frontier['last_published_campaign']==438
assert frontier['campaign_scope_achieved'] is True and frontier['complete_successor_freeze_pending'] is False
assert frontier['next_campaign']==439 and frontier['next_campaign_opened'] is False and frontier['next_campaign_authorized'] is False
assert close['full_frontier_executed'] is False and close['user_paper_acceptance'] is False
roots=['theory438-search-current-v2.json','research-frontier-current.json','theory438-discovery-backlog-v1.json',P+'root/campaign-close-v1.json',P+'root/closure-installation-v1.json','theory438-synthesis-v2.md','planning/after-theory438/README.md','theory438-benchmark-receipts-v1.json']
roots_before={name:pin(name) for name in roots}
for document in (config,frontier,backlog,close,installed,read('theory438-benchmark-receipts-v1.json')):
    walk(document);zero(document)
passed('direct current artifact pins and exact integer-zero authority',distinct_pins=len(checked))

publication=read(P+'root/publication-installation-v1.json');stage=read(publication['stage']['path'])
walk(publication)
assert len(publication['outputs'])==len(stage['outputs'])==27
for item in stage['outputs']:
    assert item['mutable'] is False
    verify(item['expected']);verify(item['staged'])
    assert (ROOT/item['destination']).read_bytes()==(ROOT/item['staged']['path']).read_bytes()
passed('all 27 immutable stage3 outputs exactly installed',stage=publication['stage'],configuration=pin('theory438-search-current-v1.json'))

expected_changed=set(read(P+'root/current-addendum-artifacts-v2.json')['changed_top_level_keys'])
assert {k for k in old.keys()|config.keys() if old.get(k)!=config.get(k)}==expected_changed
for key in old.keys()-expected_changed:assert old[key]==config[key]
native=dict(old['policy_bound_native_search']);native['prepare']=native['prepare'].replace('theory438-search-current-v1.json','theory438-search-current-v2.json')
assert native==config['policy_bound_native_search']
assert config['current_runtime_validation']==pin(P+'review-runtime/public-review-v1.json')
assert config['known_runtime_limitations']==[]
assert config['theory438_policy_migration']['public_final_verification_pending'] is False
assert config['theory438_policy_migration']['final_mathematical_configuration_verification_pending'] is False
assert 'native_runtime_limitation' not in frontier['current_completion_qualification']
assert close['native_runtime']['status']=='reviewed-versioned-live-policy-migration-resolved'
assert close['native_runtime']['archived_policy_substitution'] is False
passed('final v2 preserves all mathematical native and service bindings and clears resolved runtime flags')

oldconfig=read('theory437-search-current-v2.json');oldfrontier=read(P+'root/baseline-snapshots/research-frontier-current.json')
retained=[];new_archives=[]
def compare_history(before,after,route=''):
    if type(after) is dict:
        for key,value in after.items():
            previous=before.get(key) if type(before) is dict else None
            if key.startswith('historical_'):
                if type(before) is dict and key in before:
                    assert value==previous,route+'/'+key;retained.append(route+'/'+key)
                else:new_archives.append(route+'/'+key)
            else:compare_history(previous,value,route+'/'+key)
    elif type(after) is list:
        for i,value in enumerate(after):compare_history(before[i] if type(before) is list and i<len(before) else None,value,route+'/'+str(i))
compare_history(oldconfig,config,'configuration');compare_history(oldfrontier,frontier,'frontier')
assert config['resolved_runtime_limitations'][0]['historical_limitation']==old['known_runtime_limitations'][0]
passed('inherited historical tables preserved against baseline',retained=len(retained),new_archival_fields=new_archives,historical_tables_not_interpreted_as_live_current_pins=True)

assert (ROOT/'search-current.json').read_bytes()==(ROOT/'theory438-search-current-v2.json').read_bytes()
assert (ROOT/'search-manual.md').read_bytes()==(ROOT/'theory438-search-manual-v2.md').read_bytes()
assert frontier['operational_search']==pin('theory438-search-current-v2.json')
assert frontier['current_manual']==pin('theory438-search-manual-v2.md')
assert frontier['frontier_manifest']==pin('theory438-discovery-backlog-v1.json')
alias_pins={name:pin(name) for name in ('search-current.json','search-manual.md')}
passed('exact final-v2 search aliases and final frontier pointers',aliases=alias_pins)

sys.path.insert(0,str(ROOT/'campaign-code/theory424/ledger-engineering'))
from segmented_ledger_v1 import LedgerSnapshot
from research_commitments_segmented_v1 import load_canonical
canonical,_,_=load_canonical()
pointer=read('discovery-frontier/commitments-current-v1.json')
assert pointer['manifest']==installed['installation']['manifest']==frontier['current_logical_commitment_manifest']
snapshot=LedgerSnapshot(ROOT,pointer['manifest']);events=list(snapshot.iter_events());snapshot.finish();projection=canonical.project(events)
counts=dict(events=len(events),total=len(projection),closed=sum(v['status']=='closed' for v in projection.values()),unfinished=sum(v['status']!='closed' for v in projection.values()))
assert counts==dict(events=6065,total=492,closed=214,unfinished=278)
assert all(frontier['canonical_commitment_counts'][key]==value for key,value in counts.items())
assert projection['search-native-policy-migration-437']['status']=='closed'
conservation=read(close['continuity']['successor_conservation_scope']['path']);successor=read(close['continuity']['successor_execution_scope']['path'])
assert len(successor['active_commitment_ids'])==3 and len(successor['deferred_commitment_ids'])==275
assert set(conservation['carried_commitment_ids'])=={k for k,v in projection.items() if v['status']!='closed'}
assert set(conservation['carried_commitment_ids'])==set(successor['active_commitment_ids'])|set(successor['deferred_commitment_ids'])
assert {row['commitment_id'] for row in backlog['active']}==set(successor['active_commitment_ids'])
assert set(backlog['original_deferred_ids'])==set(successor['deferred_commitment_ids']) and backlog['total_deferred']==275
assert {row['commitment_id'] for row in backlog['closed_exact_questions']}=={'search-native-policy-migration-437'}
passed('installed canonical ledger and final backlog/successor counts',counts=counts,active=3,deferred=275,manifest=pointer['manifest'])

env=dict(os.environ,GIT_OPTIONAL_LOCKS='0')
def git(*arguments):return subprocess.check_output(['git',*arguments],cwd=ROOT,env=env)
head=git('rev-parse','HEAD').decode().strip()
committed=set(x.decode() for x in git('diff','--name-only','-z',BASE,head,'--diff-filter=ACMRT').split(b'\0') if x)
paths=set(committed)
for root in (ROOT/P,ROOT/'atlas-deltas/theory438',ROOT/'planning/after-theory438',ROOT/'discovery-frontier/commitment-segments'):
    paths.update(str(f.relative_to(ROOT)) for f in root.rglob('*') if f.is_file())
for pattern in ('theory438-*','work-438*','evidence/Theory438-*'):
    paths.update(str(f.relative_to(ROOT)) for f in ROOT.glob(pattern) if f.is_file())
paths.update(roots+list(alias_pins)+['discovery-frontier/commitments-current-v1.json','global-relation-complex-roadmap.md'])
sizes=[(int((ROOT/name).stat().st_size),name) for name in paths if (ROOT/name).is_file()]
assert all(size<100_000_000 for size,name in sizes)
objects=git('rev-list','--objects',BASE+'..'+head)
batch=subprocess.check_output(['git','cat-file','--batch-check=%(objectname) %(objecttype) %(objectsize) %(rest)'],cwd=ROOT,input=objects,env=env)
blobs=[]
for line in batch.decode().splitlines():
    parts=line.split(' ',3)
    if len(parts)>=3 and parts[1]=='blob':blobs.append((int(parts[2]),parts[3] if len(parts)>3 else parts[0]))
assert all(size<100_000_000 for size,name in blobs)
caches=['literature/september-2026/search.sqlite','literature/october-2026-high-value/search.sqlite']
assert not git('ls-files','--',*caches).strip()
assert set(git('check-ignore','--',*caches).decode().splitlines())==set(caches)
assert not [name for size,name in blobs if name in caches]
passed('bounded changed files and new Git blobs below 100MB; SQLite caches ignored and untracked',git_head_observed=head,baseline_commit=BASE,checked_files=len(sizes),checked_new_blobs=len(blobs),largest_files=sorted(sizes,reverse=True)[:5],largest_new_blobs=sorted(blobs,reverse=True)[:5],scan_scope='Object-only baseline-to-HEAD paths plus bounded438, current aliases, final frontier and ledger paths; no whole-working-tree stat scan.')

assert {name:pin(name) for name in roots}==roots_before
assert {name:pin(name) for name in alias_pins}==alias_pins
for ref in list(checked.values()):verify(ref)
report=dict(schema='Theory438FinalArtifactIntegrityReview-v1',status='PASS-ADVISORY',root_adjudicated=False,automatic_promotions=0,root_artifacts=roots_before,tests=tests,verified_direct_pins=sorted(checked.values(),key=lambda ref:ref['path']),runtime_review=pin(P+'review-runtime/public-review-v2.json'),closure_review=close['continuity']['independent_review'],validation_script=pin(str(Path(__file__).relative_to(ROOT))),runtime_or_mathematics_reexecuted=False,aliases_or_admissions_mutated=False,remote_or_goal_completion_claimed=False,authority='Read-only installed-artifact integrity, canonical counts and file-size review after root closure; root owns commit sealing, final clean/upstream/live-remote checks and goal completion.')
output=HERE/'artifact-integrity-review-v1.json';output.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status=report['status'],receipt=pin(str(output.relative_to(ROOT))))),flush=True)
