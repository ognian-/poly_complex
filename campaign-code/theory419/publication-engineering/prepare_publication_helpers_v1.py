"""Stage the final418 implementation at explicit419 identity; root installs only after review."""
from pathlib import Path
from hashlib import sha256
import ast,re,json,difflib
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
E=Path(__file__).parent;OLD=R/'campaign-code/theory418';STAGE=E/'proposed-helpers-v1'
FILES={
'publication-prep':['campaign_authorization_v1.py','campaign_context_v1.py','campaign_context_v2.py','root_contract_v1.py','input_versions_v1.py','publication_io_v1.py','run_publication_v7.py','compact_questions_v1.py','optional_search_admission_v1.py','source_context_manifest_v1.py','preflight_v3.py','assemble_records_v5.py','publish_scoped_math_v3.py','finalize_continuity_v3.py','publication_evidence_v2.py','native_receipt_projection_v1.py','trajectory_schema_v1.py','native_admission_v5.py','native_admission_history_415_v1.py','native_admission_history_416_v1.py','native_admission_history_417_v1.py'],
'publication-engineering':['assemble_authorized_inputs_v5.py','finish_campaign_v7.py','closure_receipt_views_v1.py','review_count_view_v2.py','whole_binding_closure_v1.py','local_binding_review_preflight_v1.py','derive_context_counts_v1.py','json_command_output_v1.py','publication_live_dependencies_v2.py','prepare_support_advisory_v1.py','prepare_blind_namespace_v2.py','ledger_encoding_admission_v1.py','prepare_ledger_advisory_v1.py','official_commitment_check_v1.py','compact_ledger_events_v1.py','prepare_closure_inputs_v1.py']}
IDENTICAL={'compact_ledger_events_v1.py','native_admission_history_415_v1.py','native_admission_history_416_v1.py','native_admission_history_417_v1.py'}
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def transform(s,name):
 if name in IDENTICAL:return s
 # Explicit campaign labels/paths only. Historical native417 component names,
 # actual417 frontend routes and native-admission history remain unchanged.
 s=re.sub(r'(Theory|theory|t)(418|419)(?![0-9])',lambda m:m[1]+{'418':'419','419':'420'}[m[2]],s)
 for prefix in ('campaign-code/theory','atlas-deltas/theory','halo-deltas/theory','planning/after-theory'):
  s=s.replace(prefix+'417/',prefix+'418/')
 s=s.replace('theory417-work-evidence-manifest','theory418-work-evidence-manifest').replace('theory417-coordinate-delta','theory418-coordinate-delta').replace('theory417-mechanism-contracts','theory418-mechanism-contracts').replace('historical_theory417_','historical_theory418_')
 s=s.replace('Path(__file__).resolve().parents[3]',"next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())")
 # Explicit campaign-valued fields; this never adjusts mathematical constants.
 replacements={
 'CAMPAIGN=418':'CAMPAIGN=419','PREVIOUS=417':'PREVIOUS=418','CAMPAIGN = 418':'CAMPAIGN = 419','INDEX = 1':'INDEX = 2',
 'C=418;NEXT=419':'C=419;NEXT=420','==(418,417,419)':'==(419,418,420)',
 "campaign=418,previous_campaign=417,successor_campaign=419":"campaign=419,previous_campaign=418,successor_campaign=420",
 "campaign=418,":"campaign=419,","['successor_campaign'] = 419":"['successor_campaign'] = 420",' + [418]':' + [419]',
 "<=418,'Future discussion":"<=419,'Future discussion","addon['campaign']==418":"addon['campaign']==419",
 "successor['successor_campaign']==419":"successor['successor_campaign']==420"}
 for a,b in replacements.items():s=s.replace(a,b)
 if name=='campaign_context_v1.py':
  s=s.replace("adoption=read_pinned(root,capture['opening_helper_adoption'])", "adoption=read_pinned(root,capture['opening_qualification'])")
  s=s.replace("    for key in ('engineering','independent_review'):\n        read_pinned(root,adoption[key])", "    require(adoption['status']=='PASS' and adoption['execution_scope']==capture['execution_scope'],'Exact current opening qualification required')\n    for key in ('opening_engineering_validation','opening_independent_review'):\n        read_pinned(root,capture[key])")
 if name=='prepare_support_advisory_v1.py':
  s=s.replace("opening_helper_adoption=pin(D+'root/opening-helper-adoption-v1.json'),", "opening_engineering_validation=pin(D+'publication-engineering/opening-guard-validation-v2.json'), opening_independent_review=pin(D+'review-opening/validation-v1.json'),")
 if name=='preflight_v3.py':
  # Historical418 absolute-path exception is explicitly removed for419.
  a=s.index('BLIND_EXTERNAL_ORIGINAL =');b=s.index('\ndef check_refs',a)
  s=s[:a]+"BLIND_EXTERNAL_ORIGINAL = None\nBLIND_EXTERNAL_SNAPSHOT = None\n\ndef blind_external_projection(ref):\n    require(not Path(ref.get('path','')).is_absolute(),'No external blind provenance exception is admitted for419')\n    return ref\n"+s[b:]
  s=s.replace('blind(?:-halo)?/advisory-packet|blind/advisory|halo-blind/advisory','blind(?:-halo)?/advisory-packet|blind(?:-halo)?/advisory|halo-blind/advisory')
 if name=='prepare_closure_inputs_v1.py':
  s=s.replace("len(assembly['work_groups'])==19", "len(assembly['work_groups'])>0")
  s=s.replace("in19 fine-grain work records:","in '+str(len(assembly['work_groups']))+' fine-grain work records:")
  s=s.replace('work_records=19','work_records=len(assembly[\'work_groups\'])')
  s=s.replace('both new separately callable services','all six new separately callable services')
  s=s.replace('source-effort-audit-v4.json','source-effort-audit-v1.json')
 return s
rows=[];patch=[]
for directory,names in FILES.items():
 (STAGE/directory).mkdir(parents=True,exist_ok=True)
 for name in names:
  src=OLD/directory/name;dst=STAGE/directory/name;a=src.read_text();b=transform(a,name);ast.parse(b);dst.write_text(b)
  rows.append(dict(source=pin(src),staged=pin(dst),destination='campaign-code/theory419/'+directory+'/'+name,byte_identical=a==b))
  patch.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=str(src.relative_to(R)),tofile=rows[-1]['destination']))
(E/'publication-helper-stage-map-v1.json').write_text(json.dumps(dict(schema='Theory419ProposedPublicationHelpers-v1',status='STAGED-REQUIRES-CURRENT-SCHEMA-REVIEW',files=rows,automatic_promotions=0,root_adjudicated=False,mathematical_credit=0),indent=2)+'\n')
(E/'publication-helper-stage-diff-v1.patch').write_text(''.join(patch))
print(json.dumps(dict(staged=len(rows),root_adjudicated=False,automatic_promotions=0)))
