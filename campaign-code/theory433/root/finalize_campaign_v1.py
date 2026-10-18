"""Close the sixth campaign; aggregate review and remote equality remain required."""
from prepare_adjudication_v1 import D,ROOT,read,pin,put
import sys,json,subprocess

def main():
    assert len(sys.argv)==3
    review=pin(sys.argv[1]);additional=read(sys.argv[2]);rv=read(review['path'])
    assert rv['status']=='PASS'and rv['installed']is True
    cp=pin(D/'root/canonical-closure-install-v1.json');c=read(cp['path'])
    assert c['status']=='INSTALLED-CANONICAL-CLOSURE-PASS'and c['canonical_closure']['status']=='PASS'and c['canonical_closure']['attempted']==63
    for alias,target in [('search-current.json','theory433-search-current-v1.json'),('search-manual.md','theory433-search-manual-v1.md')]:assert(ROOT/alias).read_bytes()==(ROOT/target).read_bytes()
    scope=pin('planning/after-theory433/scope-v2.json');sc=read(scope['path'])
    assert sc['successor_campaign']==434 and not sc['successor_opened']and sc['successor_requires_new_authorization']
    assert sc['remaining_authorized_campaigns']==[]and sc['completed_campaigns']==list(range(428,434))
    e=read(D/'root/effort-final-v1.json');assert additional['protected_minutes']==0
    newsource=read(D/'root/cm19-prym-adapter-source-admission-v1.json');ns=newsource['effort']
    e['rows'].append(dict(role='Root new source-to-changed-Prym adapter',substantive_units=ns['substantive_minutes'],protected_implementation_units=ns['protected_minutes'],active_attention_units=ns['substantive_minutes']+ns['administrative_minutes'],nonresearch_administration_units=ns['administrative_minutes'],evidence=pin(D/'root/cm19-prym-adapter-source-admission-v1.json')))
    e['protected_implementation_units']=sum(r['protected_implementation_units']for r in e['rows'])
    e['rows'].append(dict(role='Bounded independent staged/installed closure review',substantive_units=additional['substantive_minutes'],protected_implementation_units=0,
      active_attention_units=additional['substantive_minutes']+additional.get('administrative_minutes',0),nonresearch_administration_units=additional.get('administrative_minutes',0),evidence=pin(sys.argv[2])))
    e['rows'].append(dict(role='Root exact canonical closure installation/finalization',substantive_units=0,protected_implementation_units=0,active_attention_units=2,
      nonresearch_administration_units=2,evidence=cp,qualification='Exact ledger/pointer and final receipt transcription; no additional mathematical argument or source execution.'))
    e.update(previous_estimate=pin(D/'root/effort-final-v1.json'),total_substantive_units=sum(r['substantive_units']for r in e['rows']),
      total_active_attention_units=sum(r['active_attention_units']for r in e['rows']),actual_effort_reconciled=True,final_reconciliation_pending=False,
      includes='Actual433effort through installed closure review; final six-campaign aggregate review is separately charged.')
    e['fraction']=e['protected_implementation_units']/e['total_substantive_units'];e['all_active_attention_fraction']=e['protected_implementation_units']/e['total_active_attention_units']
    assert e['fraction']>=.25,(e['total_substantive_units'],e['protected_implementation_units'])
    effort=put('effort-final-v2.json',e)
    changed=set(subprocess.check_output(['git','ls-files','--others','--exclude-standard','-z'],cwd=ROOT).decode().split('\0'))
    changed.update(subprocess.check_output(['git','diff','--name-only','-z'],cwd=ROOT).decode().split('\0'))
    sizes=sorted([(ROOT/p).stat().st_size,p]for p in changed if p and(ROOT/p).is_file());assert all(n<100000000 for n,p in sizes)
    close=put('campaign-close-v1.json',dict(schema='Theory433CampaignClosure-v1',status='CAMPAIGN-CLOSED-ALL-SIX-RESEARCH-CAMPAIGNS-COMPLETE-BATCH-REVIEW-PENDING',
      root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,canonical_closure=cp,installed_closure_review=review,
      public_execution=pin(D/'root/public-execution-complete-v1.json'),source_followup=pin(D/'root/source-followup-admission-v1.json'),changed_Prym_source_qualification=pin(D/'root/cm19-prym-adapter-source-admission-v1.json'),successor_scope_extension=pin(D/'root/successor-scope-extension-v1.json'),protected_effort=effort,complete_unopened_successor=scope,
      legacy_immutable=pin('discovery-frontier/commitments-v1.jsonl'),current_scope_index=6,completed_campaigns=list(range(428,434)),authorized_campaigns=list(range(428,434)),
      remaining_authorized_campaigns=[],successor_campaign=434,successor_authorized=False,successor_requires_new_authorization=True,goal_complete=False,
      remaining=['Independent final aggregate428–433review and root synthesis.','Final commit/push and clean local/upstream/live-remote verification, then goal completion.'],
      recurrent_lanes=dict(blind_four_clients='Ran before source exposure.',conditioned_four_clients='Ran; none of15broad hard gates closed.',
        corpus='22published source application rows;20execution-associated across16receiver families and2comparison-only. Separate late CM-prime/C49 source-execution candidate and three mandatory successor questions preserved. Failed exact adapter and shared-family accounting retained.',
        trajectory='One actual projector action, useful CM15partial, six hostile/temporal/whole-lineage refusals, equal1checker symbolic baseline;0independenttrainingexamples, no training/nativeaddition.',
        selective_Lean='Evaluated; no new kernel-checked theorem claimed.'),
      artifact_size_audit=dict(changed_files_checked=len(sizes),all_below_decimal100MB=True,largest=sorted(sizes,reverse=True)[:5])))
    target=ROOT/'research-frontier-current.json';previous=D/'root/preclosure-frontier-pointer-v1.json';assert not previous.exists();previous.write_bytes(target.read_bytes())
    f=read('research-frontier-current.json');f.update(status='Theory433closed and published; all six authorized research campaigns complete. Complete434successor frozen unopened; aggregate review and clean final push remain.',
      last_published_campaign=433,active_campaign=None,active_campaign_status='unopened-unauthorized-successor',active_publication=pin('theory433-scoped-math-publication-v1.json'),last_published_closure=close,
      current_execution_scope=None,mandatory_successor_addenda=sc['mandatory_successor_addenda'],commitment_scope=scope,complete_successor_scope=scope,scope=pin('next-campaign-after-theory433-v1.md'),current_manual=pin('theory433-search-manual-v1.md'),
      operational_search=pin('theory433-search-current-v1.json'),completed_campaigns_in_batch=list(range(428,434)),remaining_authorized_campaigns=[],campaign_index=6,next_campaign=434,
      next_campaign_opened=False,next_campaign_authorized=False,successor_requires_new_authorization=True,frontier_manifest=pin('theory433-discovery-backlog-v1.json'),
      current_logical_commitment_manifest=read('discovery-frontier/commitments-current-v1.json')['manifest'],goal_complete=False,goal_scope_achieved=False,campaign_scope_achieved=True,
      enclosing_goal_still_active=True,protected_effort=effort,historical_prior_pointer=pin(previous),
      validate='python3 -B campaign-code/theory424/ledger-engineering/research_commitments_segmented_v1.py validate --scope planning/after-theory433/scope-v2.json',complete_successor_freeze_pending=False)
    f['current_goal'].update(completed_campaigns=list(range(428,434)),campaign=None,campaign_index=6,goal_complete=False,scope='All six authorized research campaigns are closed. Aggregate review and verified final clean remote remain.434is not authorized.')
    target.write_text(json.dumps(f,indent=2)+'\n');print(json.dumps(dict(close=close,effort=effort,fraction=e['fraction'],successor=scope),indent=2))

if __name__=='__main__':main()
