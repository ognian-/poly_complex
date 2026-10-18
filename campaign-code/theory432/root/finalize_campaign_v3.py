"""Finalize432 after exact canonical closure and bounded installed-state review."""
from pathlib import Path
from hashlib import sha256
import json
import subprocess

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent

def pin(p):
    p = Path(p)
    p = p if p.is_absolute() else R/p
    b = p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())

def read(p):
    return json.loads((R/p).read_text())

def put(p,value):
    p = Path(p)
    assert not p.exists(), p
    p.write_text(json.dumps(value,ensure_ascii=False,indent=2)+'\n')
    return pin(p)

def main():
    cp = D/'canonical-closure-install-v1.json'
    c = json.loads(cp.read_text())
    assert c['status']=='INSTALLED-CANONICAL-CLOSURE-PASS' and c['canonical_closure']['status']=='PASS'
    review = D.parent/'review-publication/closure-installed-review-v1.json'
    rv = json.loads(review.read_text())
    assert rv['status']=='PASS' and rv['installed'] is True
    for alias,target in [('search-current.json','theory432-search-current-v2.json'),('search-manual.md','theory432-search-manual-v2.md')]:
        assert (R/alias).read_bytes()==(R/target).read_bytes()
    e = read('campaign-code/theory432/root/effort-final-v1.json')
    review_effort = read('campaign-code/theory432/publication-engineering/effort-closure-delta-review-v1.json')['additional_substantive_units']
    assert review_effort>=0
    for role,units,evidence in [
        ('Bounded staged/installed closure review',review_effort,pin(review)),
        ('Root exact closure installation and finalization',3,pin(cp))]:
        e['rows'].append(dict(role=role,substantive_units=units if role.startswith('Bounded') else 0,active_attention_units=units,nonresearch_administration_units=0 if role.startswith('Bounded') else units,protected_implementation_units=0,evidence=evidence,denominator_classification='Reviewer software/validation remains substantive; root canonical ledger/pointer installation is administrative.'))
    e.update(previous_estimate=pin(D/'effort-final-v1.json'),
             total_substantive_units=sum(r['substantive_units']for r in e['rows']),
             total_active_attention_units=sum(r['active_attention_units']for r in e['rows']),
             actual_effort_reconciled=True,final_reconciliation_pending=False,
             includes='Actual432 effort through installed closure review;433 preparation and aggregate batch review are separately charged.')
    e['fraction']=e['protected_implementation_units']/e['total_substantive_units']
    e['all_active_attention_fraction']=e['protected_implementation_units']/e['total_active_attention_units']
    assert e['fraction']>=.25
    effort=put(D/'effort-final-v2.json',e)
    paths=set(subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=R).decode().split('\0'))
    paths.update(subprocess.check_output(['git','diff','--name-only','-z'],cwd=R).decode().split('\0'))
    sizes=sorted([(R/p).stat().st_size,p]for p in paths if p and (R/p).is_file())
    assert all(n<100000000 for n,p in sizes)
    scope=pin('planning/after-theory432/scope-v1.json')
    close=put(D/'campaign-close-v1.json',dict(
        schema='Theory432CampaignClosure-v1',status='CAMPAIGN-CLOSED-SIX-CAMPAIGN-GOAL-STILL-ACTIVE',
        root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,
        canonical_closure=pin(cp),installed_closure_review=pin(review),
        public_execution=pin(D/'public-execution-complete-v1.json'),protected_effort=effort,
        complete_unopened_successor=scope,legacy_immutable=pin('discovery-frontier/commitments-v1.jsonl'),
        current_scope_index=5,completed_campaigns=[428,429,430,431,432],authorized_campaigns=list(range(428,434)),
        remaining_authorized_campaigns=[433],goal_complete=False,
        remaining=['Commit/push432closure; execute433 with complete frontier continuity.','Independent aggregate428–433review, complete unopened434 and final clean synchronized remote state.'],
        recurrent_lanes=dict(blind_four_clients='ran before source exposure',conditioned_four_clients='ran;0/15broad hard gates closed',
            corpus='26source application rows;21execution-associated and5comparison-only; shared constructions/consumers earn no duplicate credit',
            trajectory='Actual Pham-to-pairing composition, useful partials, hostile controls and equal2-checker baseline; one family, zero independent training samples; no training/native port',
            selective_Lean='evaluated; no new kernel-checked theorem claimed'),
        artifact_size_audit=dict(changed_files_checked=len(sizes),all_below_decimal100MB=True,largest=sorted(sizes,reverse=True)[:5])))
    target=R/'research-frontier-current.json'
    previous=D/'preclosure-frontier-pointer-v1.json'
    assert not previous.exists()
    previous.write_bytes(target.read_bytes())
    f=json.loads(target.read_text())
    f.update(status='Theory432 closed and published; complete Theory433 successor frozen unopened. Enclosing six-campaign goal remains active.',
        last_published_campaign=432,active_campaign=None,active_campaign_status='unopened-successor',
        active_publication=pin('theory432-scoped-math-publication-v2.json'),last_published_closure=close,
        current_execution_scope=None,commitment_scope=scope,complete_successor_scope=scope,
        scope=pin('next-campaign-after-theory432-v2.md'),current_manual=pin('theory432-search-manual-v2.md'),
        operational_search=pin('theory432-search-current-v2.json'),completed_campaigns_in_batch=[428,429,430,431,432],
        remaining_authorized_campaigns=[433],campaign_index=5,next_campaign=433,next_campaign_opened=False,
        frontier_manifest=pin('theory432-discovery-backlog-v2.json'),
        current_logical_commitment_manifest=read('discovery-frontier/commitments-current-v1.json')['manifest'],
        goal_complete=False,goal_scope_achieved=False,campaign_scope_achieved=True,enclosing_goal_still_active=True,
        protected_effort=effort,historical_prior_pointer=pin(previous),
        validate='python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate --scope planning/after-theory432/scope-v1.json',
        complete_successor_freeze_pending=False)
    f['current_goal'].update(completed_campaigns=[428,429,430,431,432],campaign=None,campaign_index=5,goal_complete=False,
        scope='Same active authorized six-campaign goal.428–432closed;433andaggregate review remain.')
    target.write_text(json.dumps(f,indent=2)+'\n')
    print(json.dumps(dict(close=close,effort=effort,fraction=e['fraction'],successor=scope),indent=2))

if __name__=='__main__':
    main()
