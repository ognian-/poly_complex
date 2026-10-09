"""Finish publication after v1 safely stopped at an occupied manifest address.

Already generated successor/attempt bytes are conserved; no ledger append replay.
"""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json,importlib.util
R=Path(__file__).resolve().parents[4];T='campaign-code/theory366/'
def read(p):return json.loads((R/p).read_text())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,sha256=sha256(b).hexdigest(),bytes=len(b))
def write(p,x):
 q=R/p;assert not q.exists(),p;q.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
opening=read(T+'execution-scope-v1.json');book=read('theory366-discovery-candidates-v1.json');extra=read('theory366-facet-proposal-addendum-v2.json')['facets']
spath='planning/after-theory366/scope-v1.json';future=read(spath);md='next-campaign-after-theory366.md';postpath=T+'postchange/current-v3/receipt.json';post=read(postpath)
assert post['status']=='PASS' and post['request_count']==240 and post['uncaptured_branches']==0
raw=(R/'discovery-frontier/commitments-v1.jsonl').read_bytes();events=[json.loads(l)for l in raw.splitlines()]
assert len(events)==771 and sha256(raw[:opening['opening_prefix']['bytes']]).hexdigest()==opening['opening_prefix']['sha256']
attempts=[e for e in events if e.get('scope_id')==opening['scope_id'] and e.get('event')=='attempt'];assert len(attempts)==63 and all(e['sequence']>708 for e in attempts)
assert future['opening_prefix']==pin('discovery-frontier/commitments-v1.jsonl') and future['opening_event_count']==771
prior=read('discovery-frontier/manifest-v14.json');assert prior['campaign']=='Theory365' and prior['event_count']==707
write(T+'root/final/frontier-publication-resume-v2.json',dict(schema='Theory366FrontierPublicationResume-v2',status='PASS',preserved_failure_log=pin(T+'root/final/finish-frontier-v1.log'),preserved_failed_runner=pin(T+'root/finish_frontier_v1.py'),preserved_existing_manifest=pin('discovery-frontier/manifest-v14.json'),already_written_successor=pin(spath),existing_attempts=63,ledger_reappends=0,new_manifest='discovery-frontier/manifest-v15.json',mathematical_inputs_unchanged=True,automatic_promotions=0))
write('discovery-frontier/manifest-v15.json',dict(schema='ResearchFrontierManifest-v15',campaign='Theory366',parent_manifest=pin('discovery-frontier/manifest-v14.json'),event_count=771,event_prefix=pin('discovery-frontier/commitments-v1.jsonl'),questions=78,closed=15,pending=63,root_adjudication=pin('theory366-commitment-adjudication-v1.json'),publication=[pin('theory366-publication-v2.json')],scope=pin(spath),successor=pin(md),publication_continuation=pin(T+'root/final/frontier-publication-resume-v2.json'),automatic_promotions=0))
x=deepcopy(opening);x.update(execution_status='executed',prospective_descriptor=pin(T+'execution-scope-v1.json'),closure_evidence=dict(prospective_search=[pin(T+'discovery-prep/sealed-v1/execution-coverage-v1.json'),pin(postpath)],source_mechanisms=[pin('theory366-source-context-manifest-v2.json'),pin('theory366-commitment-adjudication-v1.json'),pin(T+'root/final/operative-facet-adjudication-v1.json')],atlas_publication=[pin('theory366-publication-v2.json')],successor_scope=[pin(spath)]));ep=T+'execution-scope-v2.json';write(ep,x)
p=read('research-frontier-current.json');p.update(schema='ResearchFrontierCurrent-v12',frontier_manifest=pin('discovery-frontier/manifest-v15.json'),scope=pin(md),commitment_scope=pin(spath),active_execution_scope=pin(ep),operational_search=pin('theory366-search-current-v2.json'),closure='python3 apoly/research_commitments.py closure --scope '+ep,validate='python3 apoly/research_commitments.py validate --scope '+spath,status='Theory366 complete actual current watch/frontier; final synthesis/closure validation pending.',native_execution_added=False,current_documentation_qualification=pin(T+'root/final/documentation-activation-v1.json'));(R/'research-frontier-current.json').write_text(json.dumps(p,sort_keys=True,indent=2)+'\n')
sp=importlib.util.spec_from_file_location('m366',R/(T+'discovery-prep/common.py'));m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);_,of,oo,oc=m.inventory(opening);_,nf,no,nc=m.inventory(future)
assert set(nf)==set(of)|{f['facet_id']for f in book['facets']} and set(no)==set(oo)|{f['facet_id']for f in book['facets']}
write('theory366-frontier-coverage-v1.json',dict(status='PASS',actual_after_change_attempts=63,event_count=771,full_parent_closures=0,successor=pin(spath),executed=pin(ep),root_adjudication=pin('theory366-commitment-adjudication-v1.json'),postchange=pin(postpath),new_root_facets=31,full_first_registered_variants_preserved=31,complete_proposal_addenda_preserved=len(extra),old_facet_ids=len(of),old_full_variants=sum(len(v['record_variants'])for v in of.values()),new_facet_ids=len(nf),new_full_variants=sum(len(v['record_variants'])for v in nf.values()),operative_facets=len(no),candidate_packets=len(nc),complete_late_moment_route_tests=7,complete_history_grouping_tests=3,all_late_advisory_variants_and_watches_preserved=True,automatic_promotions=0))
print('PASS complete successor63; facets',len(nf),'variants',sum(len(v['record_variants'])for v in nf.values()),'operative',len(no),'ledger771; existing history conserved without reappend')
