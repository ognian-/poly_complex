"""Root chain synthesis after all four actual clean campaign closures."""
from pathlib import Path
import copy, hashlib, json, subprocess
R=Path(__file__).resolve().parents[3]
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
    b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def freeze(p,x):
    f=R/p;assert not f.exists();b=(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n').encode();assert len(b)<100_000_000;f.write_bytes(b);return pin(p)
review_path='campaign-code/theory375/review-chain/finaladvisory-v1.json'
review=read(review_path);assert review['status'].startswith('PASS') and not review['blocking_issues']
progress=read('theory372-375-progress-v12.json');assert progress['actual_completed_campaigns']==4
rows=[];new_scoped=new_pending=0
for n in range(372,376):
    c=next(c for c in progress['campaigns'] if c['theory']==n)
    assert c['closed'] and c['clean_tree'] and c['complete_successor'] and c['coverage_pass'] and c['search_validation']
    clean=read(f'campaign-code/theory{n}/actual-clean-closure-v1.json')
    status_fields=[clean[k] for k in ['status_porcelain','observed_git_status'] if k in clean]
    assert status_fields and all(s=='' for s in status_fields)
    if 'clean_tree' in clean:assert clean['clean_tree'] is True
    assert clean['synthesis_commit']==c['synthesis_commit']
    val=read(f'theory{n}-validation-v1.json'); phases=val['semantic_phase_commits']
    for h in phases+[clean['synthesis_commit']]:subprocess.run(['git','merge-base','--is-ancestor',h,'HEAD'],cwd=R,check=True)
    bp=f'theory{n}-baseline.json';baseline=read(bp)
    publications=val['publication'] if isinstance(val['publication'],list) else [val['publication']]
    pubs=[read(p['path']) for p in publications];pub=pubs[-1]
    ns=sum(p['scoped_mathematical_records'] for p in pubs);np=sum(p['pending_new_questions'] for p in pubs)
    assert ns==val['scoped_records'] and np==val['pending_new']
    new_scoped+=ns;new_pending+=np
    documentary=subprocess.check_output(['git','log','-1','--format=%H','--',f'campaign-code/theory{n}/actual-clean-closure-v1.json'],cwd=R).decode().strip()
    subprocess.run(['git','merge-base','--is-ancestor',clean['synthesis_commit'],documentary],cwd=R,check=True)
    if n<375:
        nxt=read(f'theory{n+1}-baseline.json');assert nxt['repository_commit']==documentary
    paths=[bp,f'theory{n}-synthesis-v1.md',f'theory{n}-validation-v1.json',f'theory{n}-closure-v1.json',f'campaign-code/theory{n}/actual-clean-closure-v1.json',f'theory{n}-source-context-manifest-v1.json',f'halo-deltas/theory{n}/manifest.json',f'campaign-code/theory{n}/trajectory/manifest-v1.json']+[p['path'] for p in publications]+[val['publication_review']['path'],val['search']['path'],val['manual']['path']]
    successor=read(f'theory{n}-closure-v1.json')['full_successor'];assert pin(successor['path'])==successor
    rows.append(dict(campaign=n,repository_baseline=baseline['repository_commit'],semantic_phase_commits=phases,synthesis_commit=clean['synthesis_commit'],actual_clean_documentary_checkpoint=documentary,artifacts=[pin(p) for p in paths],complete_successor=successor,scoped=ns,pending=np,cumulative_records=pub['cumulative_reviewed_records'],all_original_broad_parents_pending=True))
assert new_scoped==123 and new_pending==161
finalpub=read('theory375-scoped-math-publication-v1.json');assert finalpub['cumulative_reviewed_records']==458
counts=read('campaign-code/theory375/root/continuity-conservation-v1.json')
assert counts['successor_facets']==554 and counts['successor_bindings']==2259 and counts['successor_contexts']==5218 and counts['completed_local_bindings']==36
assert (R/'search-current.json').read_bytes()==(R/'theory375-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory375-search-manual-v1.md').read_bytes()
validation=freeze('theory372-375-chain-validation-v1.json',dict(schema='FourConsecutiveCampaignValidation-v1',status='PASS-FOUR-ACTUAL-CLEAN-CAMPAIGNS; FINAL-ENCLOSING-COMMIT-AND-CLEAN-OBSERVATION-REQUIRED',actual_completed_campaigns=4,independent_goal_audit=pin(review_path),campaigns=rows,successor_baselines_equal_actual_predecessor_clean_checkpoint_commits=True,synthesis_to_clean_to_next_opening_ancestry=True,all_original63parents_and46actions_conserved=True,full_successor=pin('planning/after-theory375/scope-v1.json'),complete_final_conservation=pin('campaign-code/theory375/root/continuity-conservation-v1.json'),current_runtime=pin('campaign-code/theory375/review-publication/manual-runtime-receipt-v1.json'),current_registry=pin('campaign-code/theory375/review-publication/registry-audit-v1.json'),search=pin('theory375-search-current-v1.json'),manual=pin('theory375-search-manual-v1.md'),new_scoped=123,new_pending=161,cumulative_scoped=237,cumulative_pending=221,cumulative_records=458,completed_local_bindings=36,all15hard_gates_open=True,native_rules=427,native_interfaces=439,new_native_ports=0,training_ESS=0,prototype_ESS=1,readiness=False,automatic_promotions=0,final_commit_and_clean_check_pending=True))
manifest=freeze('theory372-375-chain-manifest-v1.json',dict(schema='FourConsecutiveCampaignChainManifest-v1',campaigns=rows,validation=validation,synthesis=pin('theory372-375-chain-synthesis-v1.md'),independent_goal_audit=pin(review_path),complete_successor=pin('planning/after-theory375/scope-v1.json'),successor_instructions=pin('next-campaign-after-theory375.md'),all_four_actual_clean_closed=True,complete_by_enclosing_chain_synthesis_commit=True,final_clean_observation_required=True,automatic_promotions=0))
pr=copy.deepcopy(progress);pr.update(schema='FourConsecutiveCampaignProgress-v13',previous_progress=pin('theory372-375-progress-v12.json'),status='All four campaigns actual-clean-closed; chain synthesis complete by enclosing commit. Root must observe final clean tree before closing goal.',chain_manifest=manifest,chain_validation=validation,chain_synthesis=pin('theory372-375-chain-synthesis-v1.md'),goal_scope_achieved=True,goal_complete=False,final_commit_and_clean_check_pending=True)
pref=freeze('theory372-375-progress-v13.json',pr)
pointer=read('research-frontier-current.json')
pointer.update(schema='ResearchFrontierCurrent-v29',active_campaign_status='actual-clean-closed',four_campaign_progress=pref,four_campaign_chain_manifest=manifest,four_campaign_chain_synthesis=pin('theory372-375-chain-synthesis-v1.md'),four_campaign_chain_validation=validation,status='Four consecutive campaigns complete; enclosing chain synthesis commit and final root clean observation required before goal completion. Complete successor retained;376 unopened.',goal_scope_achieved=True,goal_complete=False,next_campaign_opened=False)
(R/'research-frontier-current.json').write_text(json.dumps(pointer,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(status='FOUR-CAMPAIGN-CHAIN-FROZEN',validation=validation,manifest=manifest,actual_completed=4)))
