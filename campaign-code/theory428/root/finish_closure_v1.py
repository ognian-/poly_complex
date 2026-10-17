"""Root synthesis of actual installed closure and the current frontier pointer."""
from pathlib import Path
from hashlib import sha256
import json, os, subprocess

R=Path(__file__).resolve().parents[3]
D=Path(__file__).resolve().parent

def pin(p):
    p=Path(p)
    if not p.is_absolute(): p=R/p
    b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())

def get(p): return json.loads(Path(p).read_bytes())

def put(p,a):
    p=Path(p)
    assert not p.exists(), str(p)
    p.write_text(json.dumps(a,indent=2)+'\n')
    return pin(p)

def main():
    c=get(D/'canonical-closure-install-v1.json')
    assert c['status']=='INSTALLED-CANONICAL-CLOSURE-PASS'
    assert c['canonical_closure']['status']=='PASS' and c['canonical_closure']['attempted']==63
    successor=R/'planning/after-theory428/scope-v1.json'
    s=get(successor)
    assert s['campaign_opened'] is False and s['campaign_index']==2
    assert s['authorized_campaigns']==list(range(428,434)) and s['completed_campaigns']==[428]
    assert (R/'search-current.json').read_bytes()==(R/'theory428-search-current-v1.json').read_bytes()
    assert (R/'search-manual.md').read_bytes()==(R/'theory428-search-manual-v1.md').read_bytes()
    effort=get(D/'effort-final-v1.json')
    effort['rows'].extend([
        dict(role='Independent exact closure stage and public admission review',substantive_units=3,
             protected_implementation_units=0,evidence=pin(D.parent/'review-publication/closure-stage-review-v1.json')),
        dict(role='Root installed closure adjudication and final synthesis',substantive_units=2,
             protected_implementation_units=0,evidence=pin(D/'canonical-closure-install-v1.json'))])
    effort.update(previous_estimate=pin(D/'effort-final-v1.json'),
        total_substantive_units=sum(x['substantive_units'] for x in effort['rows']),
        final_reconciliation_pending=False,actual_effort_reconciled=True,
        includes='Actual research, implementation, necessary engineering and review through installed closure; CPU waits, git and mechanical packaging excluded. Prospective429 preparation is accounted separately.')
    effort['fraction']=effort['protected_implementation_units']/effort['total_substantive_units']
    assert effort['fraction']>=.25
    ef=put(D/'effort-final-v2.json',effort)
    names=subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=R).split(b'\0')
    names+=subprocess.check_output(['git','diff','--name-only','-z'],cwd=R).split(b'\0')
    sizes=sorted([( (R/x.decode()).stat().st_size,x.decode()) for x in set(names) if x and (R/x.decode()).is_file()],reverse=True)
    assert all(n<100_000_000 for n,_ in sizes)
    close=put(D/'campaign-close-v1.json',dict(schema='Theory428CampaignClosure-v1',
        status='CAMPAIGN-CLOSED-SIX-CAMPAIGN-GOAL-STILL-ACTIVE',root_adjudicated=True,
        adjudicated_by='root',automatic_promotions=0,canonical_closure=pin(D/'canonical-closure-install-v1.json'),
        independent_closure_review=pin(D.parent/'review-publication/closure-stage-review-v1.json'),
        public_execution=pin(D/'public-execution-complete-v1.json'),
        public_receipt_integrity=pin(D/'public-validation/receipt-pin-audit-v2.json'),
        protected_effort=ef,complete_unopened_successor=pin(successor),
        legacy_immutable=pin('discovery-frontier/commitments-v1.jsonl'),
        current_scope_index=1,completed_campaigns=[428],authorized_campaigns=list(range(428,434)),
        goal_complete=False,remaining_authorized_campaigns=list(range(429,434)),
        remaining=['Commit/push this closure, then execute429–433 with full continuity.',
                   'Independent aggregate428–433 review, complete unopened434 and final clean synchronized state.'],
        recurrent_lanes=dict(blind_four_clients='ran',conditioned_four_clients='ran;0/15 broad gates closed',
             corpus='26 source application rows; source reading alone earns zero execution credit',
             trajectory='actual typed geometric maps and equal-checker symbolic comparison; training gate remains off',
             selective_Lean='evaluated; no new kernel-checked theorem claimed'),
        artifact_size_audit=dict(changed_files_checked=len(sizes),all_below_decimal100MB=True,largest=sizes[:5])))
    fp=R/'research-frontier-current.json'
    old=D/'preclosure-frontier-pointer-v1.json'
    assert not old.exists();old.write_bytes(fp.read_bytes())
    current=dict(schema='ResearchFrontierCurrent-v1',automatic_promotions=0,
        status='Theory428 closed; complete429 successor and all accepted questions retained. Clean commit/push observation is the next baseline step; the six-campaign goal remains active.',
        last_published_campaign=428,active_campaign=None,active_campaign_status='between-campaigns',
        active_publication=pin('theory428-scoped-math-publication-v1.json'),
        last_published_closure=close,current_execution_scope=pin(D.parent/'executed-scope-v1.json'),
        commitment_scope=pin(successor),complete_successor_scope=pin(successor),
        scope=pin('next-campaign-after-theory428-v1.md'),current_manual=pin('theory428-search-manual-v1.md'),
        operational_search=pin('theory428-search-current-v1.json'),
        authorized_campaigns=list(range(428,434)),requested_campaign_count=6,
        completed_campaigns_in_batch=[428],remaining_authorized_campaigns=list(range(429,434)),
        campaign_index=1,next_campaign=429,next_campaign_opened=False,
        mandatory_successor_addenda=s['mandatory_successor_addenda'],
        frontier_manifest=pin('theory428-discovery-backlog-v1.json'),
        current_logical_commitment_manifest=c['ledger']['manifest'] if 'manifest' in c['ledger'] else get(D.parent/'publication-engineering/closure-stage-v1.json')['closing_manifest'],
        current_goal=get(D/'goal-v1.json'),goal_tool_is_authoritative=True,goal_complete=False,
        goal_scope_achieved=False,campaign_scope_achieved=True,enclosing_goal_still_active=True,
        protected_effort=ef,historical_prior_pointer=pin(old),
        validate='python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py closure --scope campaign-code/theory428/executed-scope-v1.json')
    tmp=fp.with_suffix('.t428-tmp');assert not tmp.exists()
    tmp.write_text(json.dumps(current,indent=2)+'\n');os.replace(tmp,fp)
    print(json.dumps(dict(status='CLOSED-GOAL-ACTIVE',closure=close,effort_fraction=effort['fraction'])))

if __name__=='__main__': main()
