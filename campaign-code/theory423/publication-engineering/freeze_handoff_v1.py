"""Freeze bounded administrative handoff; root owns every admission and publication."""
from pathlib import Path
from hashlib import sha256
import ast,difflib,json
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());D=R/'campaign-code/theory423';E=D/'publication-engineering'
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,value):
 p=E/name;b=(json.dumps(value,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
rows=[];diff=[]
for folder in ['publication-prep','publication-engineering']:
 for p in sorted((D/folder).glob('*.py')):
  ast.parse(p.read_text());assert not p.is_symlink();old=R/'campaign-code/theory422'/folder/p.name
  rows.append(dict(current=pin(p),predecessor=pin(old)if old.exists()else None))
  diff.extend(difflib.unified_diff(old.read_text().splitlines(True)if old.exists()else[],p.read_text().splitlines(True),fromfile=str(old.relative_to(R))if old.exists()else'/dev/null',tofile=str(p.relative_to(R))))
p=E/'operative-helper-diff-v1.patch';raw=''.join(diff);assert not p.exists()or p.read_text()==raw;p.write_text(raw)
helpermap=save('operative-helper-map-v1.json',dict(schema='Theory423OperativePublicationHelpers-v1',files=rows,diff=pin(p),initial_adaptation_is_historical=True,root_adjudicated=False,automatic_promotions=0,helper_admission_is_root_separate=True))
commands={
 'selection':['python','-B','campaign-code/theory423/publication-engineering/prepare_selected_records_advisory_v1.py','--qualifications','campaign-code/theory423/root/receiver-qualifications-v3.json'],
 'historical_qualifications':['python','-B','campaign-code/theory423/publication-engineering/prepare_historical_qualifications_v1.py','--selected','campaign-code/theory423/root/selected-records-input-v1.json','--precedence','campaign-code/theory423/root/current-producer-precedence-v1.json','--qualifications','campaign-code/theory423/root/receiver-qualifications-v3.json'],
 'validate_historical':['python','-B','campaign-code/theory423/publication-engineering/validate_historical_qualifications_v1.py'],
 'callable_metadata':['python','-B','campaign-code/theory423/publication-engineering/prepare_support_templates_v1.py','callable','--selected','campaign-code/theory423/root/selected-records-input-v1.json','--registry','campaign-code/theory423/runtime/proposed-service-registry-v1.json'],
 'decision_proposal':['python','-B','campaign-code/theory423/publication-engineering/prepare_decision_advisory_v1.py'],
 'serialize_preview':['python','-B','campaign-code/theory423/publication-engineering/assemble_authorized_inputs_v6.py','all','--selection','campaign-code/theory423/root/selected-records-input-v1.json','--continuity-inputs','campaign-code/theory423/review-continuity/advisory-packet-v1.json'],
 'publication_preview':['python','-B','campaign-code/theory423/publication-prep/run_publication_v8.py','all'],
 'activation_preview':['python','-B','campaign-code/theory423/publication-prep/run_publication_v8.py','activate'],
 'closure_guidance':['python','-B','campaign-code/theory423/publication-engineering/finish_campaign_v9.py','missing'],
 'closure_validation':['python','-B','campaign-code/theory423/publication-engineering/finish_campaign_v9.py','validate'],
 'documentary_closure':['python','-B','campaign-code/theory423/publication-engineering/finish_campaign_v9.py','prepare-closure'],
 'observe_clean':['python','-B','campaign-code/theory423/publication-engineering/finish_campaign_v9.py','observe-clean'],
 'final_remote_verification':['python','-B','campaign-code/theory423/publication-engineering/finish_campaign_v9.py','verify-final']}
result=dict(schema='Theory423PublicationPreparationHandoff-v1',status='HELPERS-PREPARED-CURRENT-VIEWS-PASS-ROOT-INPUTS-AND-INDEPENDENT-REVIEW-PENDING',root_adjudicated=False,automatic_promotions=0,helper_map=helpermap,support_proposal=pin(E/'publication-support-proposal-v2.json'),support_validation=pin(E/'publication-support-validation-v2.json'),guard_validation=pin(D/'publication-prep/helper-guard-validation-v1.json'),current_adapter_validation=pin(E/'current-adapter-validation-v1.json'),root_payload_wrappers=[pin(E/(name+'-proposal-v1.json'))for name in ['blind-publication-adjudication','blind-reference-namespace','ledger-encoding-admission']],commands=commands,command_notes=['Choose exact later versions explicitly; examples show defaults only. Never rewrite frozen root/advisory inputs.','Root alone adopts qualified selected rows, historical projections, exact reviewed service contracts and publication-evidence role map.','Serializer preview is read-only; root applies only after actual independent review by adding --apply --root-adjudicated. Publication stages require root-reviewed inputs before --apply; aliases activate separately.','Preserve full six role consumer joins and late discoveries. Unfinished full literal predicates remain pending; local Haar detail result alone does not close stronger geometric/full-cost variants.','Current trajectory version2 uses owned snapshots after observed geometry draft drift. Raw original v1 evidence is forensic and must not replace operative role map.','Finish v9 retains nested trajectory check and strict metadata collision protection. Final clean HEAD=upstream=live remote makes single423 goal eligible; it never calls the goal tool or opens424.','Do not overlap official cached continuity check with creation/removal of hardlinked native policy views.','Ledger opening prefix99595167 bytes is immutable; compact suffix must pass actual reconstruction and final size<100000000.'],waiting_for=['root current89 review map and selected input','fresh independent runtime review pinned to exact current role map','root exact contracts and evidence-role adoption','complete continuity advisory plus independent literal/assembly review','root final effort accounting and conditioned halo','root publication decisions and successor prose','actual public postactivation review and final closure-schema review'],publication_invocations=0,source_execution_credit=0,mathematical_execution_credit=0,effort=dict(kind='administrative serialization/validation only',substantive_research_minutes=0,paper_implementation_minutes=0),authoritative_paths_written=[],git_actions=0,goal_mutations=0)
print(json.dumps(save('handoff-v1.json',result),indent=2))
