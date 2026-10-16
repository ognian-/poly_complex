#!/usr/bin/env python3
"""Bind the actual root preview and independently inspect its in-memory payloads."""
import argparse, contextlib, importlib.util, io, json
from pathlib import Path
from audit_opening_v1 import R,D,P,pin,checked,read,need,refs

def main():
    args=argparse.ArgumentParser();args.add_argument('--preview',required=True);args.add_argument('--blind',default=P+'root/blind-adjudication-v1.json');a=args.parse_args()
    pre=checked(pin(P+'review-opening/preopening-audit-v1.json'));boundary=checked(pin(P+'review-opening/boundary-review-v1.json'))
    checks={}
    # Rehash all bounded independent-review inputs at finalization.
    for report in (pre,boundary):
        for ref in report['inputs']:need(pin(ref['path'])==ref,'Reviewed input changed');refs[ref['path']]=ref
    v2=checked(pin(P+'root/heterogeneous-role-verifier-qualification-v2.json'))
    need(v2['operative']==read(P+'root/heterogeneous-role-verifier-qualification-v1.json')['operative'],'V2 explanation silently changed verifier')
    checks['manual_only_explanation_correction_adopted']=True
    blind=checked(pin(a.blind));packet=checked(blind['blind_packet']);seal=checked(blind['blind_seal'])
    need(blind['root_adjudicated'] is True and blind['source_phase_may_begin'] is True and blind['automatic_promotions']==0,'Root blind authority required')
    need(packet['baseline_commit']==seal['baseline_commit']==pre['baseline_commit'] and packet['corpus_reads']==seal['corpus_reads']==0,'Blind baseline or corpus boundary changed')
    clients={r['client_id']for r in packet['standing_clients']};need(clients=={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'} and len(packet['standing_clients'])==4,'Blind client omissions')
    for ref in seal['files']:need(pin(ref['path'])==ref,'Changed blind sealed file');refs[ref['path']]=ref
    for receipt in packet['probe_receipts']:
        frozen=checked(pin(P+'blind-halo/runs/'+receipt['probe_id']+'.receipt.json'));need(frozen==receipt,'Blind inline receipt differs from frozen file')
        need(receipt['exit_code']==0 and receipt['timed_out'] is False and receipt['automatic_promotions']==0,'Blind receipt not completed')
        need(pin(receipt['stdout']['path'])==receipt['stdout'] and pin(receipt['stderr']['path'])==receipt['stderr'],'Blind stream bytes changed')
    lead=checked(pin(P+'root/blind-lead-routing-v1.json'))
    need(lead['root_adjudicated'] is True and lead['automatic_promotions']==0 and lead['consumer_test_ordinals']==[4,16,73,83],'Blind lead routing changed')
    need(lead['advisory']==packet['orthogonal_advisory'] and lead['guards'] and 'conditional' in lead['authority'].lower(),'Blind lead source or conditional guard lost')
    checks['conditional_blind_lead_routed_without_new_discussion']=dict(question=lead['persistent_question_id'],consumers=lead['consumer_test_ordinals'],advisory_only_mathematical_scope=True)
    checks['fresh_blind_actual_receipts_and_seal']=dict(clients=sorted(clients),receipts=len(packet['probe_receipts']),sealed_files=len(seal['files']),corpus_reads=0,blindness_is_attested_not_independently_observable=True)
    actual=checked(pin(a.preview));need(actual['status']=='PREVIEW-ONLY','Actual root opening preview required')
    operative='campaign-code/theory421/publication-engineering/prepare_opening_scope_v3.py';refs[operative]=pin(operative)
    spec=importlib.util.spec_from_file_location('opening_preview_for_review',R/operative);m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
    # This reconstructs inexpensive opening serialization only. It does not call
    # the canonical commitment checker, public search, source work, or --apply.
    m.ARGS=argparse.Namespace(baseline='theory421-baseline.json',capture=P+'publication-engineering/predecessor-input-pins-v1.json',goal=P+'root/goal-continuation-v1.json',contract=P+'root/prospective-research-contract-v1.json',blind=a.blind)
    m.APPLY=False;stream=io.StringIO()
    with contextlib.redirect_stdout(stream):m.main()
    rebuilt=json.loads(stream.getvalue());need(rebuilt==actual,'Actual root preview differs from exact reconstruction')
    def proposed(path):return json.loads(m.PLANNED[path])
    portfolio=proposed(P+'root/execution-test-portfolio-v1.json');prior=checked(portfolio['inherited_portfolio'])
    need(len(portfolio['tests'])==89,'Actual preview lost test')
    field_comparisons=0
    for i,t in enumerate(portfolio['tests']):
        need({k:v for k,v in t.items()if k!='source'}==prior['tests'][i],'Actual preview changed original test fields')
        need(t['source']==dict(manifest=portfolio['inherited_portfolio'],json_pointer=f'/tests/{i}',full_record_preserved=True),'Actual preview wrong original test pointer')
        field_comparisons+=len(prior['tests'][i])
    scope=proposed(P+'root/execution-scope-v1.json');old=checked(scope['immediate_predecessor_scope'])
    need(m.resolve_questions(scope)==m.resolve_questions(old),'Original resolved question payload changed')
    need(m.context_inventory(scope)['contexts']==m.context_inventory(old)['contexts'],'Original exact context payload changed')
    need(scope['historical_theory420_scope_header_counts']==old['counts'],'Historical header rewritten')
    need(scope['consumed_discussion_supplements']==scope['pending_discussion_supplements']==[] and scope['historical_consumed_discussion_supplements']==old['historical_consumed_discussion_supplements'],'Discussion history fabricated or dropped')
    counts=scope['counts'];expected=dict(tests=89,pending_pairs=2272,completed_input_pairs=158,pending_facets=557,pending_parents=63,contexts=5353,pending_contexts=5067,completed_contexts=286,active_sources=175,source_consumer_pairs=1164,discovery_groups=1047,discovery_consumer_pairs=5750,qualifications=369)
    need(all(counts[k]==v for k,v in expected.items()),'Actual preview current counts changed')
    need(scope['successor_campaign']==422 and scope['goal_complete'] is False and scope['enclosing_goal_still_active'] is True,'Opening misstates enclosing goal')
    checks['actual_preview_in_memory_payload_independent_comparison']=dict(planned_files=len(m.PLANNED),full_test_field_comparisons=field_comparisons,exact_resolved_question_equality=True,exact_context_equality=True,historical_headers_retained=True,new_discussion_contexts=0,current_counts=expected,serialization_only=True,canonical_commitment_checker_replayed=False,public_apis_replayed=False,global_writes=0)
    report=dict(schema='Theory421IndependentOpeningFinalReview-v1',status='PASS-ADVISORY',preopening=pin(P+'review-opening/preopening-audit-v1.json'),boundary=pin(P+'review-opening/boundary-review-v1.json'),actual_preview=pin(a.preview),checks=checks,inputs=list(refs.values()),automatic_promotions=0,root_adjudicated=False,mathematical_execution_credit=0,source_execution_credit=0,global_writes=0,residuals=['Root alone may adopt and apply the exact reviewed opening. Later research and public publication require their own receiver-local adjudication and evidence.'],review_note='An initial reviewer substring replay falsely suggested missing stage-map hunks. The corrected independent AST literal reconstruction is exact for all seven helpers; no stage-map defect or extra qualification is asserted.')
    out=D/'advisory-v1.json';need(not out.exists(),'Immutable final review exists');out.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
    sealpath=D/'seal-v1.json';need(not sealpath.exists(),'Immutable seal exists')
    files=[pin(str(p.relative_to(R)))for p in sorted(D.iterdir())if p.is_file() and p!=sealpath]
    sealpath.write_text(json.dumps(dict(schema='Theory421IndependentOpeningReviewSeal-v1',files=files,automatic_promotions=0,root_adjudicated=False,mathematical_execution_credit=0,source_execution_credit=0),sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(status=report['status'],advisory=pin(str(out.relative_to(R))),seal=pin(str(sealpath.relative_to(R))),checks=len(checks))))
if __name__=='__main__':main()
