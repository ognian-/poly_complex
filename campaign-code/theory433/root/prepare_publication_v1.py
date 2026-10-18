"""Root publication decisions after mathematical, adapter and continuity review."""
from prepare_adjudication_v1 import D,ROOT,read,pin,put,auth
import copy,json

def main():
    P=D/'publication-engineering'; selpin=pin(P/'root-inputs-v1/selected-records-input.json');sel=read(selpin['path'])
    assembly=pin(P/'assembled-v1/assembly-report.json');ass=read(assembly['path'])
    assert ass['status']=='COMPLETE-ADVISORY-ROOT-ADMISSION-REQUIRED' and not ass['blockers']
    assert ass['counts']['completed_scoped_questions']==4 and ass['counts']['active_pending_questions']==1621
    reviews=[pin(D/p)for p in ['review-root-geometry/advisory-v1.json','review-analytic-integral/advisory-packet-v1.json','review-runtime/runtime-review-v1.json','review-root-geometry/runtime-install-validation-v1.json','review-publication/advisory-v1.json']]
    assert read(reviews[-1]['path'])['status']=='PASS-CANDIDATE-ADAPTERS-ADMISSION-READY'
    contracts=read(P/'service-inputs-v1/candidate-service-contracts.json')
    selected_services={sid:r for r in sel['records']for sid in r.get('callable_services',[])}
    assert len(contracts['services'])==len(selected_services)==10
    for row in contracts['services']:
        record=selected_services[row['id']]
        row.update(root_adjudicated=True,adjudicated_by='root',root_adoption_required=False,
          authority='Root-admitted separately callable receiver-local check; written theorem and native composition remain distinct.')
        row['guards']=list(dict.fromkeys(row['guards']+record['guards']))
        row['evidence']=row['evidence']+[pin(D/'root/receiver-qualifications-v1.json'),reviews[-1]]
    contracts.update(schema='Theory433RootAdmittedCheckedContracts-v1',root_adjudicated=True,adjudicated_by='root',root_adoption_required=False)
    con=put('checked-service-contracts-v1.json',contracts)
    sq=copy.deepcopy(read('campaign-code/theory432/root/checked-service-receiver-qualifications-v1.json'))
    sq.update(root_adjudicated=True,adjudicated_by='root',root_adoption_required=False,current_433_root_admission_required=False,
      previous_qualifications=pin('campaign-code/theory432/root/checked-service-receiver-qualifications-v1.json'),
      authority='Exactly the two inherited historical correction rows; all new433 receiver guards are in root-admitted contracts and exposed verbatim by context429.')
    sqpin=put('checked-service-receiver-qualifications-v1.json',sq)
    continuity=put('continuity-admission-v1.json',auth(dict(schema='Theory433RootContinuityAdmission-v1',
      assembly=assembly,selected_records=selpin,mathematical_adjudication=pin(D/'root/mathematical-adjudication-v1.json'),
      discovery_state_admission=pin(D/'root/discovery-state-admission-v1.json'),counts=ass['counts'],
      decision='Admit complete literal/source/discovery/discussion conservation with actual current receiver passes. Shared views confer zero independent experiment credit. Exactly one bounded operational question closes; all63 broader parents and2272 pending bindings remain.',
      all_original_predicates_preserved=True,automatic_reopening=False)))
    root_eff=put('effort-publication-root-v1.json',dict(schema='Theory433RootPublicationAttentionEstimate-v1',
      substantive_minutes=8,protected_minutes=0,administrative_minutes=8,
      components=dict(mathematical_receiver_and_source_adjudication=5,normalization_guard_implementation_review=3,documents_manifest_transport_and_commit_handling=8),
      method='Retrospective active-minute estimate through admitted normalization and these publication inputs, about40percent uncertainty. Excludes CPU/waiting, earlier42research and7opening administration, independent reviews, future public validation and closure. No future effort prepaid.',automatic_promotions=0))
    rows=[]
    def effort(role,sub,protected,evidence,admin=0,note=None):
        rows.append(dict(role=role,substantive_units=sub,protected_implementation_units=protected,
          active_attention_units=sub+admin,nonresearch_administration_units=admin,evidence=pin(D/evidence),qualification=note))
    effort('root research',42,14,'root/effort-research-v1.json',7,'Seven opening administrative minutes are separately included; substantive opening helper review is below.')
    effort('analytic research',31.5,18.5,'analytic/effort-v1.json',8)
    effort('integral/history research and standalone reading',25.1,11.6,'integral-history/effort-v1.json',6,'Of10 separately estimated reading/search/setup/packaging minutes, conservatively include4 reading/search as substantive and6 transport/setup as administration; total active31.1.')
    effort('geometry research and standalone reading',15,8.4,'geometry/effort-absolute-addendum-v1.json',6,'Absolute14research plus1reading/search;6 prospective preparation/packaging minutes. Relative100units are not100minutes.')
    effort('opening and disabled publication preparation',17,0,'publication-engineering/effort-preparation-address-audit-v1.json')
    effort('runtime review and actual calibration',18,0,'publication-engineering/effort-runtime-calibration-v1.json')
    effort('fresh blind four-client pass',3.5,0,'blind-halo/advisory-v1.json')
    effort('root independent opening-helper review',2,0,'root/opening-helper-review-v1.json')
    effort('root/geometry independent reconstruction and installed runtime followup',16,2.5,'review-root-geometry/effort-addendum-v1.json',0,'Only2.5minutes of newly implemented source-to-receiver reconstruction count protected; no independent discovery-family credit, unchanged replay or source reading credit.')
    effort('analytic/integral independent mathematical review',11,0,'review-analytic-integral/advisory-packet-v1.json',1.5)
    effort('publication helper/adapter/continuity independent review',18,0,'review-publication/advisory-v1.json')
    effort('root mathematical/source adjudication and publication input preparation',8,0,'root/effort-publication-root-v1.json',8)
    total=sum(r['substantive_units']for r in rows);protected=sum(r['protected_implementation_units']for r in rows)
    assert protected/total>=.25
    ep=put('effort-publication-v1.json',dict(schema='Theory433SubstantiveEffort-v1',status='PASS',rows=rows,
      total_substantive_units=total,protected_implementation_units=protected,fraction=protected/total,
      total_active_attention_units=sum(r['active_attention_units']for r in rows),minimum_fraction=.25,
      unit='Retrospective active-agent minute-equivalents, not instrumented time or CPU.',uncertainty='Individual estimates about30–50percent; weighted point estimate, not statistical lower confidence bound.',
      denominator_policy='Research, implementation, source reading and substantive independent validation are included. Pure formatting, manifest/pointer copying and protocol administration are separate active attention. Failed actual source adapters may count; reading/copying/peer reuse do not earn protected credit.',
      estimate_not_instrumented_clock=True,final_reconciliation_pending=True,future_effort_prepaid=False,automatic_promotions=0))
    sourceapp=pin(P/'source-inputs-v1/source-application-updates.json');srcrows=read(sourceapp['path'])['rows']
    source=put('source-context-input-v1.json',auth(dict(schema='Theory433RootSourceContext-v1',applications=sourceapp,
      identity_adjudication=pin(P/'source-inputs-v1/source-identity-adjudication.json'),source_normalization=pin(P/'source-inputs-v1/source-normalization-report.json'),
      source_hypothesis_qualification=pin(D/'root/source-hypothesis-qualification-v1.json'),source_locator_correction=pin(P/'source-locator-qualification-v1.json'),
      mirror_read_only=True,native_constructors_added=0,registered_checked_service_additions=10,
      source_application_rows=22,receiver_implementation_application_rows=20,comparison_only_rows=2,
      canonical_source_identities=len({r['source_id']for r in srcrows}),canonical_execution_families=16,
      first_paper_body_credit_from_transport=0,protected_effort=ep,
      authority='Bounded source adaptations and failed exact adapters remain distinct from successful geometric transfers, native constructors and source associations.',
      orthogonal_surprise='FullC49 H1 exclusion, fixed octic excess, unique invariant DGR lift, finite Tor transition disappearance and failed direct Omega coordinate adapter.')))
    halo=put('conditioned-halo-input-v1.json',auth(dict(schema='Theory433ConditionedHaloRootAdjudication-v1',blind=pin(D/'root/blind-adjudication-v1.json'),
      fresh_blind_all_four=True,blind_chronology='Frozen fresh four-client packet preceded source exposure and actual433research.',hard_gates_total=15,hard_gates_closed=0,
      mathematical_adjudication=pin(D/'root/mathematical-adjudication-v1.json'),
      clients={
       'classical-hodge':dict(result='Actual C49 projectors/H1 exclusion, two distinct section bases, actual K3 conic/pencil, octic excess, quadratic chart and bounded CM11/CM19 obstructions.',remaining='Original24/98 and global same-object16direction comparisons, nonzero nonplane coefficients, DGR algebraic coordinates, higher CM15 cycles/index2 and general reconstruction criterion.'),
       'categorical-kahler':dict(result='Integral sparse Gysin A-infinity comparison, distinct graded linking actions and complete local radial sewing.',remaining='Global filtered sheaf comparison, integral chain/cyclic/Floer/brane/Novikov and original geometric/state maps.'),
       'discrete-lie':dict(result='Literal144 representations/projectors, conditional tuple integral98actions, Work2 full secondary branch to nextwall and finite-alphabet reversible arithmetic.',remaining='Actual based/original98mark, building/arithmetic maps, laterphasefan, fullGamma interpreter and physicalclock.'),
       'condensed-perfectoid':dict(result='Actual finite Frobenius-pullback tower/Tor transitions and unimodular alternating similitude obstruction.',remaining='Nonscalar lattice repair, geometric Nygaard/crystalline realization, original95 and infinite solid tensor/limit comparison.')},
      selective_Lean='Evaluated; no new stable kernel formalization necessary for the claimed written/exact computational scope. No Lean authority claimed.')))
    policy=put('receiver-field-policy-v1.json',auth(dict(schema='Theory433CurrentReceiverFieldPolicy-v1',
      implementation=pin('apoly/reviewed_frontier_qualified_433.py'),combined_implementation=pin('apoly/current_atlas_search_qualified_433.py'),
      current_qualifications=pin(P/'root-inputs-v1/reviewed-record-receiver-qualifications.json'),completed_operand_metadata=pin(P/'root-inputs-v1/completed-scoped-operands.json'),
      current_actual_receiver='Explicit nonempty current field only; historical field retained.',current_original_receiver='Independent explicit field only; actual does not imply original.',
      checked_service_context=pin('apoly/checked_source_service_context_429.py'),native_policy='Unchanged native417 routing; new433 literal get and combined written frontend with explicit433config.',
      evidence=[reviews[2],reviews[3]],actual_current_public_validation_required=True,root_adoption_required=False)))
    a=read(P/'publication-admission-template-v3.json')
    a.update(root_adjudicated=True,adjudicated_by='root',selected_records=selpin,
      receiver_qualifications=pin(P/'root-inputs-v1/reviewed-record-receiver-qualifications.json'),service_receiver_qualifications=sqpin,new_service_contracts=con,
      mathematical_adjudication=pin(D/'root/mathematical-adjudication-v1.json'),continuity_assembly=assembly,effort=ep,
      trajectory=pin(D/'trajectory/evaluation-v1.json'),halo=halo,source_context=source,manual_input=pin(D/'root/manual-input-v1.md'),
      runtime_review=reviews[-1],receiver_field_policy=policy,reviewed_search_frontend=pin('apoly/reviewed_frontier_qualified_433.py'),combined_search_frontend=pin('apoly/current_atlas_search_qualified_433.py'),
      independent_reviews=reviews,roadmap_append=pin(D/'root/roadmap-append-v1.md'),synthesis=pin(D/'root/synthesis-input-v1.md'),successor_narrative=pin(D/'root/successor-input-v1.md'))
    pub=put('publication-admission-v1.json',a)
    print(json.dumps(dict(admission=pub,effort=ep,substantive=total,protected=protected,fraction=protected/total,continuity=continuity),indent=2))

if __name__=='__main__':main()
