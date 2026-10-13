"""Root-authorized current service metadata, with unchanged mathematical contracts."""
from copy import deepcopy
from current_receipt_views_v1 import need,zero,current_trajectory_check,current_runtime_counts as original_runtime_counts
CURRENT_SERVICE_AUTHORITY='Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'

def current_runtime_counts(review,native,proposed,admitted,decision,decision_ref,previous_ref):
 zero(decision,'root publication decision')
 need(decision.get('root_adjudicated')is True,'Service metadata lacks root decision')
 need(admitted.get('current_authority_decision')==decision_ref,'Registry names another root decision')
 expected=dict(inherited_services=192,new_services=3,previous_registry=previous_ref,root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES')
 metadata=decision['checked_service_publication_metadata']
 need(type(metadata)is dict and metadata==expected and set(metadata)==set(expected),'Root service metadata differs')
 need(all(admitted.get(k)==v for k,v in expected.items()),'Published service metadata differs from root decision')
 need(type(admitted['inherited_services'])is int and type(admitted['new_services'])is int and admitted['root_admission_pending']is False and admitted['runtime_review_only']is False and admitted['root_adjudicated']is True,'Published service metadata type differs')
 need(admitted.get('candidate_registry')==review['proposed_service_registry'],'Published proposal provenance differs')
 before=proposed['services'];after=admitted['services'];authorities=decision['checked_service_authorities']
 need(len(before)==195 and len(after)==195 and before[:192]==after[:192],'Inherited service prefix/count differs')
 need(set(authorities)=={r['id']for r in before[192:]} and len(authorities)==3 and all(v==CURRENT_SERVICE_AUTHORITY for v in authorities.values()),'Root service authority mapping differs')
 expected_rows=deepcopy(before)
 for row in expected_rows[192:]:row['authority']=authorities[row['id']]
 need(after==expected_rows,'Published contracts change more than the three root-admitted authority strings')
 return original_runtime_counts(review,native,before,before)
