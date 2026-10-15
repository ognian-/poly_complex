"""Candidate accounting; independent audit and root closure supply the final decision."""
from common_v1 import *
rows0=[]
def add(name,f,t,p):
 j=read(f);rows0.append(dict(role=name,evidence=pin(f),substantive_estimate=t(j),protected_estimate=p(j),counted_once=True,estimates_not_telemetry=True))
add('blind',D+'blind-halo/effort-estimate-qualification-v1.json',lambda j:j['estimated_substantive_agent_minutes'],lambda j:0)
add('analytic',D+'analytic/effort-v1.json',lambda j:j['total_substantive_agent_minutes'],lambda j:j['source_implementation_agent_minutes'])
add('integral-history',D+'integral-history/effort-v1.json',lambda j:j['actual_estimated_total'],lambda j:j['actual_estimated_protected_source'])
add('geometry',D+'geometry/effort-ledger-v2.json',lambda j:j['total_substantive_minutes'],lambda j:j['protected_implementation_minutes'])
add('root-research',D+'root/research-effort-v1.json',lambda j:j['total_substantive_agent_minutes'],lambda j:j['protected_paper_execution_minutes'])
add('root-adjudication',D+'root/adjudication-effort-v1.json',lambda j:j['estimated_substantive_minutes'],lambda j:j['protected_source_execution_minutes'])
add('runtime-trajectory',D+'runtime/effort-v1.json',lambda j:j['substantive_research_and_implementation'],lambda j:j['protected_source_to_execution'])
add('review-math-a',D+'review-math-a/effort-estimate-v1.json',lambda j:j['substantive_review_denominator']['estimate'],lambda j:j['conservative_unique_paper_to_execution_eligible_subset']['estimate'])
add('review-math-b',D+'review-math-b/effort-v1.json',lambda j:j['total_estimate'],lambda j:j['source_mechanism_independent_checker_implementation_estimate'])
t=sum(r['substantive_estimate']for r in rows0);p=sum(r['protected_estimate']for r in rows0)
save('effort-preparation-v1',dict(schema='Theory420ContinuityEffortPreparation-v1',status='PRELIMINARY-NOT-FINAL',unit='Retrospective estimated substantive agent-minutes, not elapsed telemetry.',rows=rows0,total_substantive_minutes=t,protected_implementation_minutes=p,protected_fraction=p/t,meets_point_estimate_quota=p>=t/4,reading_administration_propagation_waits_excluded=True,independent_continuity_serialization_credit=0,remaining_unincorporated=['Fresh independent runtime/continuity review','Additional root mathematical integration or changed implementation, if any'],independent_audit_questions=['Runtime6 minutes counts only new typed fair-source to Gamma/GEM handoff, not author derivation repeated.','ReviewA1.5 minutes uses conservative independent implementation subset, not its full3 minute checker subset.','ReviewB4 minutes is subject to changed-input implementation and no duplicate replay check.','No duplicated consumer/source identity row creates implementation credit.'],uncertainty='Inherit each primary uncertainty; the point-estimate ratio is not a statistical confidence bound.',source_chronology_qualifications=[pin(D+'analytic/discovery-feedback-v1.json'),pin(D+'integral-history/advisory-v1.json')],automatic_promotions=0))
print(t,p,p/t)
