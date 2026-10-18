"""Verify frozen input dimensions and draft provenance without authority changes."""
from common_v1 import *
from campaign_config_v1 import *
from prepare_root_inputs_v2 import norm

def run():
 require_calibrated();s=Store();opening=s.read(D+'root/opening-completion-v1.json')
 need(opening['scope']==pin(OPENING) and opening['active_campaign']==432,'Actual canonical opening')
 scope=s.checked(opening['scope']);checks=[];roles={};question_counts={};source_counts={}
 def check(label,value):need(value,label);checks.append(label)
 expected={'root':5,'analytic':9,'geometry':14,'integral-history':9}
 sealed=0
 for role,files in FILES.items():
  records=s.read(D+files['records'])['records'];check(role+' exact record count',len(records)==expected[role])
  sealpin=pin(D+files['seal']);seal=s.checked(sealpin);artifacts=seal.get('files',seal.get('artifacts'))
  check(role+' nonempty frozen seal',type(artifacts)is list and bool(artifacts))
  for artifact in artifacts:s.observe(norm(artifact));sealed+=1
  roles[role]=dict(records=len(records),records_manifest=pin(D+files['records']),seal=sealpin,artifact_pin_occurrences=len(artifacts))
 check('37 exact candidate records',sum(r['records']for r in roles.values())==EXPECTED['records']==37)
 check('223 inherited completed operands',len(s.checked(scope['completed_scoped_operand_metadata'])['rows'])==EXPECTED['completed_operands']==223)
 check('1027 inherited qualifications',len(s.checked(scope['complete_current_inputs']['current_qualifications'])['qualifications'])==EXPECTED['qualifications']==1027)
 check('2272 pending bindings',len(s.checked(scope['complete_current_inputs']['complete_binding_handoff'])['rows'])==EXPECTED['pending_bindings']==2272)
 check('601 literal variants',len(s.checked(scope['complete_current_inputs']['complete_literal_variants'])['rows'])==EXPECTED['literal_variants']==601)
 check('5353 inherited contexts',len(s.checked(scope['current_context_projection']['original_complete_context_inventory'])['contexts'])==EXPECTED['contexts']==5353)
 for path in DISCOVERIES:
  p=pin(D+path);q=s.checked(p);key='questions'if'questions'in q else'rows'
  question_counts[path]=dict(manifest=p,json_pointer='/'+key,rows=len(q[key]))
 for path in SOURCES:
  p=pin(D+path);q=s.checked(p);key='sources'if'sources'in q else'rows'
  source_counts[path]=dict(manifest=p,json_pointer='/'+key,rows=len(q[key]))
 check('47 explicit new role questions and zero invented engineering questions',sum(q['rows']for q in question_counts.values())==47)
 check('26 submitted source applications',sum(q['rows']for q in source_counts.values())==26)
 check('Four unused work numbers',all(not (ROOT/f'work-{n}.md').exists() for n in range(WORK_GROUP_START,WORK_GROUP_START+4)))
 selected=s.read(OWN+'root-inputs-v1/selected-records-input.json')
 check('Draft authority is explicit',selected['root_adjudicated']is False and all(r['root_adjudicated']is False for r in selected['records']))
 services=s.read(OWN+'service-inputs-v1/candidate-service-contracts.json')['services']
 check('Twelve unique service identities',len(services)==len({r['id']for r in services})==EXPECTED_NEW_SERVICES==12)
 check('Per-service byte and outer time limits',all(1<=r['max_input_bytes']<=10000000 and 1<=r['timeout_seconds']<=300 for r in services))
 specifications=s.read(OWN+'service-inputs-v1/service-specifications.json')['services']
 check('Sage and stdlib Python environments explicit',sum(r['environment']=='sage' for r in specifications.values())==10 and sum(r['environment']=='python' for r in specifications.values())==2)
 check('Corrected Gamma child pinned',specifications['t432-gamma-checked-v1']['child']==pin(D+'root/runtime-corrections/gamma_fisher_v2.py'))
 check('Child budget leaves outer allowance',all(1<=r['timeout_seconds']<=280 for r in specifications.values()))
 historical=s.read(OWN+'historical-service-qualification-template-v1.json')
 old=s.read(PREVIOUS_SERVICE_QUALIFICATIONS)
 check('Exactly two historical correction rows preserved',historical['qualifications']==old['qualifications'] and len(historical['qualifications'])==2)
 s.finish()
 return write_owned(OWN+'calibration-validation-v1.json',dict(schema='Theory432PublicationCalibrationValidation-v1',status='PASS',checks=checks,opening=pin(D+'root/opening-completion-v1.json'),configuration=pin(OWN+'campaign_config_v1.py'),disabled_configuration_snapshot=pin(OWN+'disabled-campaign-config-snapshot-v1.py'),role_inputs=roles,seal_artifact_pin_occurrences=sealed,question_provenance=question_counts,source_provenance=source_counts,draft_record_count=37,draft_service_count=12,work_numbers=list(range(WORK_GROUP_START,WORK_GROUP_START+4)),root_admission_required=True,mathematical_reproof_claimed=False,protected_paper_to_execution_credit=0,automatic_promotions=0,implementation=pin(OWN+Path(__file__).name)))

if __name__=='__main__':print(json.dumps(run(),indent=2))
