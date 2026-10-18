"""Default historical correction schema; ordinary new guards live in contracts.
The retained public dispatcher expects the exact historical correction fields.
Introducing a genuinely new historical correction requires a separately reviewed
change to this default, not an ordinary new-service guard row.
"""
from common_v1 import *
from campaign_config_v3 import PREVIOUS_SERVICE_QUALIFICATIONS

def validate_historical_qualifications(s,document,services,admitted=False):
 prior=s.read(PREVIOUS_SERVICE_QUALIFICATIONS)
 need(document.get('schema')=='CheckedSourceReceiverQualifications-v1'and type(document.get('automatic_promotions'))is int and document['automatic_promotions']==0,'Historical correction schema/authority differs')
 if admitted:need(document.get('root_adjudicated')is True and document.get('adjudicated_by')=='root','Root historical-correction admission required')
 need(document.get('qualifications')==prior['qualifications'],'Default historical table must retain only exact inherited correction rows; new service guards belong in contracts/context')
 byid={r['id']:r for r in services};need(len(byid)==len(services),'Duplicate service identity')
 for q in document['qualifications']:
  sid=q['service_id'];need(sid in byid,'Historical correction has no service')
  digest=sha256(canonical(byid[sid]).rstrip(b'\n')).hexdigest()
  need(q['service_record_sha256']==digest,'Historical correction service hash differs')
  need(type(q.get('current_receiver_scope'))is str and q['current_receiver_scope'].strip()and type(q.get('affected_output_fields'))is list and q['affected_output_fields']and all(type(v)is str for v in q['affected_output_fields']),'Historical scope/affected fields required')
  need(q.get('historical_output_requires_qualification')is True and q.get('original_cyclic_same_reference_claim_valid')is False,'Historical correction receiver boundary differs')
  for p in q['evidence']:s.observe(p)
 return dict(inherited_historical_corrections=len(document['qualifications']),new_service_guards_in_this_table=0,automatic_promotions=0)
