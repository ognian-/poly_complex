#!/usr/bin/env python3
"""Review actual final424 proposal before installation, then installed transport.
Only creates immutable review-publication receipts and byte snapshots. Root exclusively installs.
Version1 is unexecuted forensic history; version2 separates mutable observed paths from immutable pins.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,sys
R=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'campaign-code/theory424/ledger-engineering'))
import segmented_ledger_v1 as L
import research_commitments_segmented_v1 as C
from independent_ledger_review_v1 import actual_audit
ROUTES=['search-current.json','search-manual.md','research-frontier-current.json']
CANONICAL=['apoly/research_commitments.py',C.CACHE_PATH]
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def save(name,x):
 p=H/name;assert not p.exists(),'Immutable receipt exists';p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(str(p.relative_to(R)))
def freeze_observation(observed_path, name):
 raw=(R/observed_path).read_bytes()
 target=H/'route-snapshots-v2'/name
 target.parent.mkdir(exist_ok=True)
 assert not target.exists(),'Immutable observation already exists'
 target.write_bytes(raw)
 return dict(observed_path=observed_path,snapshot=pin(str(target.relative_to(R))))
def verify_observation(observation):
 ref=observation['snapshot']
 assert pin(ref['path'])==ref,'Frozen observation changed'
 assert (R/observation['observed_path']).read_bytes()==(R/ref['path']).read_bytes(),'Rollover changed observed route bytes'
p=argparse.ArgumentParser();p.add_argument('command',choices=['prepare','installed']);p.add_argument('--proposal',required=True);p.add_argument('--admission');a=p.parse_args()
proposal=read(a.proposal)
assert proposal['schema']=='Theory424LedgerRolloverProposal-v1' and proposal['automatic_promotions']==0
assert all(pin(r['path'])==r for r in proposal['implementations'])
if a.command=='prepare':
 frontier=read('research-frontier-current.json')
 assert frontier['active_campaign']=='Theory424' and frontier['active_execution_scope']==pin('campaign-code/theory424/root/execution-scope-v1.json'),'Must observe actual424 frontier, never old423 baseline'
 audit=actual_audit()
 assert proposal['legacy']==audit['legacy'] and proposal['manifest_ref']==audit['staged_manifest']
 plan=L.prepare_rollover(R)
 assert plan.snapshot.manifest==proposal['manifest'] and plan.manifest_ref==proposal['manifest_ref'];plan.snapshot.finish()
 assert audit['legacy']['bytes']<L.CAP and audit['legacy']['events']>4511,'Actual final424 append required'
 output=dict(schema='Theory424IndependentActualRolloverReview-v2',status='PASS-ADVISORY',proposal=pin(a.proposal),implementations=proposal['implementations'],actual=audit,
   preinstall_route_observations=[freeze_observation(x,x)for x in ROUTES],canonical_source_pins=[pin(x)for x in CANONICAL],observation_semantics='Literal immutable snapshots of mutable aliases; observed_path is metadata. Equality is checked immediately after rollover, not after later publication/closure activation.',source_research_novelty_credit=0,automatic_promotions=0,installation_pending=True,
   scope='Actual final424 legacy prefix, historical physical-prefix preservation, proposal equality, implementation pins and unchanged route baseline. Root canonical closure separately required.',
   frozen_packet_hazard='Do not rerun author validate_migration_v1.py against its sealed packet; it rewrites two old artifacts.')
 ref=save('actual-post424-rollover-review-v2.json',output)
else:
 assert a.admission,'Root admission path required'
 before=read('campaign-code/theory424/review-publication/actual-post424-rollover-review-v2.json')
 assert before['proposal']==pin(a.proposal) and before['implementations']==proposal['implementations']
 admission=read(a.admission);assert admission['schema']=='Theory424SegmentedLedgerRootAdmission-v1' and admission['root_adjudicated']is True and admission['adjudicated_by']=='root' and admission['automatic_promotions']==0
 assert admission['proposal']==pin(a.proposal) and admission['implementations']==proposal['implementations'] and admission['reviews']
 assert all(pin(r['path'])==r for r in admission['reviews'])
 assert all(pin(r['path'])==r for r in before['canonical_source_pins']),'Rollover changed canonical sources'
 for observation in before['preinstall_route_observations']:verify_observation(observation)
 snapshot=L.LedgerSnapshot(R);assert snapshot.manifest_ref==proposal['manifest_ref'] and snapshot.manifest==proposal['manifest']
 assert snapshot.manifest['segments']==[before['actual']['legacy']] and pin(L.LEGACY)=={k:before['actual']['legacy'][k]for k in ('path','bytes','sha256')}
 snapshot.finish()
 output=dict(schema='Theory424IndependentInstalledRolloverReview-v2',status='PASS-ADVISORY',actual_preinstall_review=pin('campaign-code/theory424/review-publication/actual-post424-rollover-review-v2.json'),proposal=pin(a.proposal),root_admission=pin(a.admission),installed_alias_observation=freeze_observation(L.ALIAS,'installed-ledger-alias.json'),manifest=proposal['manifest_ref'],legacy=snapshot.manifest['segments'][0],legacy_literal_path_and_bytes_unchanged=True,current_routes_and_canonical_sources_unchanged=True,installed_snapshot_full_stream_validated=True,all_physical_files_below_decimal100MB=True,source_research_novelty_credit=0,automatic_promotions=0,remaining_425_work='New copied425 opening/context/publication/finalize adapters and actual-flow tests, then new current routes. Existing424 checker covers legacy only.')
 ref=save('actual-installed-rollover-review-v2.json',output)
print(json.dumps(dict(status=output['status'],receipt=ref)))
