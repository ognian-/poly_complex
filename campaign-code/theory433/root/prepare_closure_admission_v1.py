"""Root closure decision after installed public validation and actual effort."""
from prepare_adjudication_v1 import D,ROOT,read,pin,put,auth
import sys,copy,json

def main():
    assert len(sys.argv)==4
    public=pin(sys.argv[1]);extra_effort=read(sys.argv[2])
    pr=read(public['path']);assert pr['status'] in ['PASS','PASS-WITH-EXPLICIT-GUARDS']
    assert pr['current_configuration']==pin('theory433-search-current-v1.json')and pr['current_manual']==pin('theory433-search-manual-v1.md')
    e=read(D/'root/effort-publication-v1.json')
    supplement=read(sys.argv[3]);assert supplement['root_adjudicated']and supplement['status']=='ADMITTED-AS-SOURCE-EXECUTION-CANDIDATE'
    se=read(supplement['effort']['path'])
    assert 0<=se['protected_minutes']<=se['substantive_minutes']
    e['rows'].append(dict(role='New bounded source-to-C49/CM donor implementation after public validation',substantive_units=se['substantive_minutes'],protected_implementation_units=se['protected_minutes'],active_attention_units=se['substantive_minutes']+se.get('administrative_minutes',0),nonresearch_administration_units=se.get('administrative_minutes',0),evidence=supplement['effort'],qualification='New source-to-receiver candidate execution, not repetition ofCM15, not promoted into the frozen public atlas. Exact residuals carried in mandatory successor addendum.'))
    e['rows'].append(dict(role='Root source-followup scope/adjudication review',substantive_units=supplement['root_substantive_minutes'],protected_implementation_units=0,active_attention_units=supplement['root_substantive_minutes']+supplement['root_administrative_minutes'],nonresearch_administration_units=supplement['root_administrative_minutes'],evidence=pin(sys.argv[3])))
    e['protected_implementation_units']=sum(r['protected_implementation_units']for r in e['rows'])
    assert extra_effort['protected_minutes']==0
    e['rows'].append(dict(role='Installed public runtime/manual/native integration and continuity review',
      substantive_units=extra_effort['substantive_minutes'],protected_implementation_units=0,
      active_attention_units=extra_effort['substantive_minutes']+extra_effort.get('administrative_minutes',0),
      nonresearch_administration_units=extra_effort.get('administrative_minutes',0),evidence=pin(sys.argv[2])))
    e['rows'].append(dict(role='Root exact publication review, alias handling and closure preparation',
      substantive_units=1.5,protected_implementation_units=0,active_attention_units=6,nonresearch_administration_units=4.5,
      evidence=public,qualification='Retrospective estimate:1.5 correctness review,4.5 exact byte/pointer/doc/commit handling; future closure review/finalization excluded.'))
    e.update(previous_estimate=pin(D/'root/effort-publication-v1.json'),total_substantive_units=sum(r['substantive_units']for r in e['rows']),
      total_active_attention_units=sum(r['active_attention_units']for r in e['rows']),actual_effort_reconciled=True,
      final_reconciliation_pending=True,includes='Actual433effort through installed public validation and closure preparation; final closure review/finalization remains separately reconcilable.')
    e['fraction']=e['protected_implementation_units']/e['total_substantive_units']
    e['all_active_attention_fraction']=e['protected_implementation_units']/e['total_active_attention_units']
    assert e['fraction']>=.25,(e['fraction'],e['total_substantive_units'])
    effort=put('effort-final-v1.json',e)
    continuity=read(D/'root/continuity-admission-v1.json')
    continuity.update(previous_admission=pin(D/'root/continuity-admission-v1.json'),all_2272_receiver_passes_substantive=True,
      public_execution_review=public,decision='Admit all2272 literal receiver passes with their full original questions, completion tests, changed producer/guard comparisons and missing interfaces. All89 test owners and every source/discovery/discussion consumer are preserved; repeated consumer transport is not an independent mathematical experiment. One exact operational question closes; all63 parents stay pending.')
    cp=put('continuity-admission-v2.json',continuity)
    P=D/'publication-engineering';a=read(P/'closure-admission-template-v3.json')
    scope=read(D/'opening-engineering/scope-v1.json')
    a.update(root_adjudicated=True,adjudicated_by='root',continuity_assembly=pin(P/'assembled-v1/assembly-report.json'),
      selected_records=pin(P/'root-inputs-v1/selected-records-input.json'),publication=pin('theory433-scoped-math-publication-v1.json'),
      public_execution_review=public,effort=effort,actual_effort_reconciled=True,new_configuration=pin('theory433-search-current-v1.json'),new_manual=pin('theory433-search-manual-v1.md'),
      root_publication_admission=pin(D/'root/publication-admission-v1.json'),root_continuity_admission=cp,
      current_completed_scoped_operands=pin(P/'root-inputs-v1/completed-scoped-operands.json'),
      change_reason='Theory433 publishes actual C49 canonical graph projectors and CM15H1 boundary, two distinct section bases, K3 conic/pencil equations, octic excess geometry, Work2 secondary continuation, integral Gysin A-infinity and other original-line constructions. All broader predicates and comparisons remain guarded; one bounded public exact-ID question is completed.',
      successor_primary_frontier=(D/'root/successor-input-v1.md').read_text(),
      successor_headers=dict(
       paper_to_execution_allocation=dict(minimum_substantive_fraction=.25,target_fraction=[.50,.65],unit='Substantive research and implementation effort; source reading/association/consumer copying earns no implementation credit.',requires_new_authorization=True),
       campaign_success_criteria=['After new authorization, execute the complete89test frontier with all exact original bindings and consumer questions.','Obtain receiver-local new constructions or exact falsifiers, preserving completed operands and missing original comparisons.','Publish root-adjudicated written/checked/native distinctions with full continuity and actual operational tests.'],
       campaign_hostile_controls=['Keep centralQ(i)theta distinct from DGRQsqrt(-3)sections.','Do not infer a nonzero octic coefficient from common-locus geometry or a local trace numerator from global semiregularity.','Do not identify one Nielsen tuple with original98; preserve fullCM15H1 exclusion and higher-cycle reopening.','Retain integral/rational, domain, variance, branch, degree, multiplicity and source hypotheses; reject wrong receiver and false existence.'],
       campaign_nonclaims=['No general Hodge algebraicity or external novelty certification.','No automatic promotion, unprovided geometric marking, native Source composition or formal proof.','Theory434 is unopened and not authorized by the completed428–433batch.'],
       goal_continuation=dict(authorized_campaigns=list(range(428,434)),completed_campaigns=list(range(428,434)),remaining_authorized_campaigns=[],successor=434,successor_opened=False,successor_requires_new_authorization=True,aggregate_review_and_clean_remote_still_required=True)),
      prospective_search=[pin(D/p)for p in ['root/prospective-questions-v1.json','root/branch-question-before-probe-v1.json','root/octic-question-before-probe-v1.json','integral-history/search-freeze-v1.json']],
      source_mechanisms=[pin(D/p)for p in ['root/source-execution-v1.json','analytic/source-read-receipts-v1.json','integral-history/source-to-execution-v1.json','geometry/source-execution-manifest-v1.json']])
    a['successor_addenda'].append(supplement['successor_addendum'])
    a['source_mechanisms'].append(pin(sys.argv[3]))
    adm=put('closure-admission-v1.json',a)
    print(json.dumps(dict(admission=adm,effort=effort,fraction=e['fraction']),indent=2))

if __name__=='__main__':main()
