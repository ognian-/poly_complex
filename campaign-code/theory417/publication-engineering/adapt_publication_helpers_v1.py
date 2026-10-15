"""Prepare current publication serializers, preserving every historical byte.

Root review/adoption and all actual mathematical inputs are still required.
This routine writes only new helpers in the two Theory417 preparation dirs.
"""
from pathlib import Path
from hashlib import sha256
import re,json,difflib
R=Path(__file__).resolve().parents[3];OLD=R/'campaign-code/theory416';NEW=R/'campaign-code/theory417'
FILES={
'publication-prep':['campaign_authorization_v1.py','campaign_context_v1.py','campaign_context_v2.py','root_contract_v1.py','input_versions_v1.py','publication_io_v1.py','run_publication_v7.py','compact_questions_v1.py','optional_search_admission_v1.py','source_context_manifest_v1.py','preflight_v3.py','assemble_records_v5.py','publish_scoped_math_v3.py','finalize_continuity_v3.py','publication_evidence_v2.py','native_receipt_projection_v1.py'],
'publication-engineering':['assemble_authorized_inputs_v5.py','finish_campaign_v7.py','closure_receipt_views_v1.py','review_count_view_v2.py','whole_binding_closure_v1.py','local_binding_review_preflight_v1.py','derive_context_counts_v1.py','json_command_output_v1.py','publication_live_dependencies_v2.py','prepare_support_advisory_v1.py','prepare_blind_namespace_v2.py','ledger_encoding_admission_v1.py','prepare_ledger_advisory_v1.py','official_commitment_check_v1.py','compact_ledger_events_v1.py']}
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def adapt(s,name):
 if name=='compact_ledger_events_v1.py':return s
 hist=['apoly/current_atlas_search_415.py','apoly/policy_bound_search_415.py','apoly/current_atlas_search_416.py','apoly/policy_bound_search_416.py','campaign-code/theory414/publication-engineering/independent-compact-ledger-review-v1.json','campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py','reviewed414']
 for i,x in enumerate(hist):s=s.replace(x,f'@@HIST_{i}@@')
 s=re.sub(r'(Theory|theory|t)(415|416|417)(?=[^0-9]|$)',lambda m:m[1]+str(int(m[2])+1),s)
 s=re.sub(r'\b(415|416|417)\b',lambda m:str(int(m[1])+1),s)
 for i,x in enumerate(hist):s=s.replace(f'@@HIST_{i}@@',x)
 s=s.replace('native_admission_v3','native_admission_v4')
 if name=='campaign_authorization_v1.py':s=s.replace('AUTHORIZED = [414, 416, 417, 418]','AUTHORIZED = [414, 415, 416, 417]').replace('INDEX = 3','INDEX = 4')
 # The 417 opening has its own reviewed exact helper/apply receipt, not a replay
 # of the former canonical opening adapter. Preserve and validate those facts.
 if name=='campaign_context_v1.py':
  a=s.index("    require(read_pinned(root,capture['official_opening_check'])")
  b=s.index("    require(capture['authoritative_opening_roles']",a)
  s=s[:a]+'''    execution=read_pinned(root,capture['actual_opening_execution'])
    require(execution['status']=='OPENED' and execution['scope']==capture['execution_scope'] and execution['validation']==capture['opening_validation'],'Actual417 opening apply differs')
    adoption=read_pinned(root,capture['opening_helper_adoption'])
    require(adoption['root_adjudicated'] is True and adoption['adjudicated_by']=='root' and adoption['automatic_promotions']==0,'Exact root opening helper adoption required')
    for key in ('review','review_seal','engineering_advisory','engineering_seal'):
        read_pinned(root,adoption[key])
'''+s[b:]
 if name=='prepare_support_advisory_v1.py':
  s=s.replace("opening_qualification=pin(D+'root/opening-qualification-v1.json')","opening_qualification=pin(D+'root/opening-continuity-adoption-v1.json')")
  s=s.replace("official_opening_check=pin(D+'root/opening-canonical-validation-v1.json'), actual_opening_execution=pin(D+'root/opening-actual-execution-v1.json')","opening_helper_adoption=pin(D+'root/opening-helper-adoption-v1.json'), actual_opening_execution=pin(D+'root/opening-apply-v1.json')")
 return s
rows=[];diff=[]
for directory,names in FILES.items():
 (NEW/directory).mkdir(parents=True,exist_ok=True)
 for name in names:
  a=OLD/directory/name;b=NEW/directory/name;s=a.read_text();t=adapt(s,name)
  assert not b.exists()or b.read_text()==t,'Preserve existing helper, revise explicitly: '+str(b)
  if not b.exists():b.write_text(t)
  rows.append(dict(source=pin(a),target=pin(b),byte_identical=s==t))
  diff.extend(difflib.unified_diff(s.splitlines(True),t.splitlines(True),fromfile=str(a.relative_to(R)),tofile=str(b.relative_to(R))))
for oldname,newname in [('native_admission_history_415_v1.py','native_admission_history_415_v1.py'),('native_admission_v3.py','native_admission_history_416_v1.py')]:
 a=OLD/'publication-prep'/oldname;b=NEW/'publication-prep'/newname
 assert not b.exists()or b.read_bytes()==a.read_bytes()
 if not b.exists():b.write_bytes(a.read_bytes())
 rows.append(dict(source=pin(a),target=pin(b),byte_identical=True))
p=NEW/'publication-engineering/publication-helper-initial-map-v1.json';j=dict(schema='Theory417PublicationHelperPreparation-v1',status='PREPARED-NOT-ADMITTED',automatic_promotions=0,root_adjudicated=False,files=rows,followups=['Fresh417 native declaration adapter','Actual root capture/support preview','Current runtime/continuity roles and final counts','Independent changed-helper review'],mathematical_credit=0)
b=(json.dumps(j,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
p=NEW/'publication-engineering/publication-helper-initial-diff-v1.patch';b=''.join(diff).encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
print(json.dumps({'prepared_helpers':len(rows),'status':j['status']}))
