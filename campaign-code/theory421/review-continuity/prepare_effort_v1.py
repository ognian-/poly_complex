"""Transparent preliminary effort aggregation; final independent audit remains separate."""
from common_v1 import *
rows0=[]
def add(name,f,t,p):
 j=read(f);rows0.append(dict(role=name,evidence=pin(f),substantive_estimate=t(j),protected_estimate=p(j),counted_once=True,estimates_not_telemetry=True))
add('blind',D+'blind-halo/advisory-v1.json',lambda j:j['substantive_effort_estimate']['point'],lambda j:0)
add('analytic',D+'analytic/effort-v1.json',lambda j:j['total_substantive_agent_minutes'],lambda j:j['source_implementation_agent_minutes'])
add('integral-history',D+'integral-history/effort-v1.json',lambda j:j['actual_estimated_total'],lambda j:j['actual_estimated_protected_source'])
add('geometry',D+'geometry/effort-ledger-v1.json',lambda j:j['total_substantive_point'],lambda j:j['protected_paper_to_execution_point'])
add('root-research',D+'root/research-effort-v1.json',lambda j:j['total_substantive_agent_minutes'],lambda j:j['protected_paper_execution_minutes'])
add('runtime-trajectory',D+'runtime/effort-v1.json',lambda j:j['substantive_research_and_implementation'],lambda j:j['protected_source_to_execution'])
add('review-root-math',D+'review-root-math/advisory-v1.json',lambda j:j['effort']['total'],lambda j:j['effort']['paper_to_execution'])
add('review-geometry',D+'review-geometry/advisory-v1.json',lambda j:j['effort']['point'],lambda j:j['effort']['protected_paper_to_execution_point'])
add('review-integral-analytic',D+'review-integral-analytic/effort-v1.json',lambda j:j['total_estimate'],lambda j:j['qualifying_paper_to_execution_review_estimate'])
t=sum(r['substantive_estimate']for r in rows0);p=sum(r['protected_estimate']for r in rows0)
save('effort-preparation-v1',dict(schema='Theory421ContinuityEffortPreparation-v1',status='PRELIMINARY-NOT-FINAL',unit='Retrospective estimated substantive agent-minutes, not elapsed telemetry.',rows=rows0,total_substantive_minutes=t,protected_implementation_minutes=p,protected_fraction=p/t,meets_point_estimate_quota=p>=t/4,reading_administration_propagation_waits_excluded=True,continuity_serialization_credit=0,remaining_unincorporated=['Additional root mathematical adjudication','Fresh independent runtime, literal and final audits','Any actual subsequent mathematical implementation'],independent_audit_questions=['Paper review credit requires actual source-mechanism reconstruction, not reading or digest checks.','Runtime wrapper engineering is in the denominator and has zero additional source credit.','One family is counted once; source/discovery/literal consumer volume creates no research credit.','No quota inference from planning allocation.'],uncertainty='Inherit each primary uncertainty; the point-estimate ratio is not a statistical lower bound.',automatic_promotions=0))
print(t,p,p/t)
