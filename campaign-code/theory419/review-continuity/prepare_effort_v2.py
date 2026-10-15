"""Aggregate actual estimates without converting administrative propagation to work."""
from common_v1 import *
import argparse
ap=argparse.ArgumentParser();ap.add_argument('--version',type=int,required=True);ap.add_argument('--extra',action='append',default=[]);ap.add_argument('--root-effort',default=D+'root/effort-v4.json');a=ap.parse_args()
rows=[]
def add(f,total,protected):
 j=read(f);rows.append(dict(role=f.split('/')[2],evidence=pin(f),substantive_estimate=total(j),protected_estimate=protected(j),counted_once=True))
add(D+'analytic/effort-v3.json',lambda j:j['total_substantive_agent_minutes'],lambda j:j['protected_paper_implementation_agent_minutes'])
add(D+'integral-history/effort-v1.json',lambda j:j['actual_estimated_total'],lambda j:j['actual_estimated_protected_source'])
add(D+'geometry/effort-ledger-v1.json',lambda j:j['actual_estimated_substantive_agent_minutes'],lambda j:j['actual_estimated_paper_implementation_agent_minutes'])
add(a.root_effort,lambda j:j['total_substantive_minutes'],lambda j:j['protected_implementation_minutes'])
add(D+'runtime/effort-v1.json',lambda j:j['total_substantive_minutes'],lambda j:j['protected_source_to_execution_minutes'])
add(D+'review-math-a/advisory-v1.json',lambda j:j['effort']['estimate'],lambda j:j['effort']['protected_paper_to_execution_estimate'])
add(D+'review-math-b/advisory-v2.json',lambda j:j['effort']['point_estimate'],lambda j:j['effort']['protected_source_to_execution'])
for f in a.extra:
 j=read(f);rows.append(dict(role=j.get('role',f.split('/')[2]),evidence=pin(f),substantive_estimate=j['total_substantive_minutes'],protected_estimate=j.get('protected_implementation_minutes',j.get('protected_source_to_execution_minutes',0)),counted_once=True))
total=sum(r['substantive_estimate']for r in rows);prot=sum(r['protected_estimate']for r in rows)
j=dict(schema='Theory419ContinuityEffortPreparation-v1',status='PRELIMINARY-NOT-FINAL',unit='Retrospective estimated substantive agent-minutes; not instrumented telemetry.',rows=rows,total_substantive_minutes=total,protected_implementation_minutes=prot,protected_fraction=prot/total,meets_point_estimate_quota=prot>=total/4,reading_administration_propagation_waits_excluded=True,independent_continuity_serialization_credit=0,remaining_unincorporated=['Later root mathematical integration','Fresh runtime/Prym independent review','Any additional substantive closure review'],uncertainty='Inherit each primary estimate; quota is a point-estimate allocation audit, not a statistical confidence bound.',automatic_promotions=0)
p=save('effort-preparation-v'+str(a.version),j);print(p,total,prot,prot/total)
