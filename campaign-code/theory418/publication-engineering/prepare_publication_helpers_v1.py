"""Stage reviewed-current publication helpers; never install or admit them here."""
from pathlib import Path
from hashlib import sha256
import re,json,difflib,ast
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
E=R/'campaign-code/theory418/publication-engineering'; OLD=R/'campaign-code/theory417'; STAGE=E/'proposed-helpers'
FILES={
'publication-prep':['campaign_authorization_v1.py','campaign_context_v1.py','campaign_context_v2.py','root_contract_v1.py','input_versions_v1.py','publication_io_v1.py','run_publication_v7.py','compact_questions_v1.py','optional_search_admission_v1.py','source_context_manifest_v1.py','preflight_v3.py','assemble_records_v5.py','publish_scoped_math_v3.py','finalize_continuity_v3.py','publication_evidence_v2.py','native_receipt_projection_v1.py','trajectory_schema_v1.py'],
'publication-engineering':['assemble_authorized_inputs_v5.py','finish_campaign_v7.py','closure_receipt_views_v1.py','review_count_view_v2.py','whole_binding_closure_v1.py','local_binding_review_preflight_v1.py','derive_context_counts_v1.py','json_command_output_v1.py','publication_live_dependencies_v2.py','prepare_support_advisory_v1.py','prepare_blind_namespace_v2.py','ledger_encoding_admission_v1.py','prepare_ledger_advisory_v1.py','official_commitment_check_v1.py','compact_ledger_events_v1.py']}
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def rebase(s,name):
 if name=='compact_ledger_events_v1.py':return s
 hist=['apoly/current_atlas_search_415.py','apoly/policy_bound_search_415.py','apoly/current_atlas_search_416.py','apoly/policy_bound_search_416.py','apoly/current_atlas_search_417.py','apoly/policy_bound_search_417.py']
 for i,x in enumerate(hist):s=s.replace(x,f'@@HIST_{i}@@')
 s=re.sub(r'(Theory|theory|t)(416|417|418)(?=[^0-9]|$)',lambda m:m[1]+str(int(m[2])+1),s)
 s=re.sub(r'\b(416|417|418)\b',lambda m:str(int(m[1])+1),s)
 for i,x in enumerate(hist):s=s.replace(f'@@HIST_{i}@@',x)
 s=s.replace('native_admission_v4','native_admission_v5')
 if name=='campaign_authorization_v1.py':s=s.replace('AUTHORIZED = [414, 415, 417, 418]','AUTHORIZED = [418, 419, 420, 421, 422]').replace('INDEX = 4','INDEX = 1')
 if name=='campaign_context_v1.py':
  s=s.replace("require(baseline['pending_discussion_supplements']==capture['accepted_discussion_supplements'],'Accepted discussion supplement differs')","require(baseline['pending_discussion_supplements']==capture['prebaseline_pending_discussion_supplements'],'Pre-baseline discussion prefix differs')")
  s=s.replace("require(capture['accepted_discussion_supplements']==pointer['pending_discussion_supplements']==scope['consumed_discussion_supplements'],'Discussion integration lineage differs')", "require(pointer['pending_discussion_supplements']==capture['prebaseline_pending_discussion_supplements'],'Predecessor pending discussion differs')\n    require(capture['accepted_discussion_supplements']==scope['consumed_discussion_supplements'],'Actual adopted discussion differs')\n    registration=read_pinned(root,capture['discussion_registration'])\n    require(registration['supplement'] in capture['accepted_discussion_supplements'],'Opening discussion registration differs')")
  s=s.replace("for key in ('review','review_seal','engineering_advisory','engineering_seal'):","for key in ('engineering','independent_review'):")
 if name=='publication_evidence_v2.py':
  s=s.replace("for x in(q,s,m):need(x['canonical_mathematical_families']==t['canonical_mathematical_families']==3,'Ancestry quotient differs')", "need(type(t['canonical_mathematical_families']) is int and t['canonical_mathematical_families']>0,'Positive actual ancestry family count required')\n for x in(q,s,m):need(x['canonical_mathematical_families']==t['canonical_mathematical_families'],'Ancestry quotient differs')")
 if name=='publication_live_dependencies_v2.py':
  s=s.replace("'native_recorder_continuation_extension'):","'native_recorder_continuation_extension','native_principal_product_extension'):")
 if name=='prepare_support_advisory_v1.py':
  s=s.replace("supplement_refs=b['pending_discussion_supplements'];mandatory=[]","supplement_refs=scope['consumed_discussion_supplements'];mandatory=[]")
  s=s.replace("s=read(ref['path']);mandatory.extend(s['mandatory_question_ids'])","s=read(ref['path']);mandatory.extend(s.get('mandatory_question_ids',[r['persistent_question_id'] for r in s['commitments']]))")
  s=s.replace("require(len(new)==len(mandatory),'Discussion test count differs from exact supplement')\n    require([t['discussion_question_id']for t in new]==mandatory,'Mandatory discussion identity/order differs')", "require(not new,'418 discussion refines existing tests; no added test slots')\n    require(set(mandatory)==set(scope['mandatory_discussion_question_ids']),'Mandatory discussion identities differ')\n    require(sum(len(c['consumer_test_ordinals']) for ref in supplement_refs for c in read(ref['path'])['commitments'])==54,'Full54 discussion consumer pairs required')")
  s=s.replace("opening_qualification=pin(D+'root/opening-continuity-adoption-v1.json')", "opening_qualification=pin(D+'root/opening-qualification-v1.json')")
  s=s.replace("accepted_discussion_supplements=supplement_refs,pre_opening_ledger_prefix", "accepted_discussion_supplements=supplement_refs,prebaseline_pending_discussion_supplements=b['pending_discussion_supplements'],discussion_registration=scope['discussion_registration'],pre_opening_ledger_prefix")
 return s
rows=[];diff=[]
for directory,names in FILES.items():
 (STAGE/directory).mkdir(parents=True,exist_ok=True)
 for name in names:
  src=OLD/directory/name;dest=STAGE/directory/name;a=src.read_text();b=rebase(a,name);ast.parse(b)
  dest.write_text(b); rows.append(dict(source=pin(src),staged=pin(dest),destination='campaign-code/theory418/'+directory+'/'+name,byte_identical=a==b,kind='current-adapter'))
  diff.extend(difflib.unified_diff(a.splitlines(True),b.splitlines(True),fromfile=str(src.relative_to(R)),tofile=rows[-1]['destination']))
for name in ['native_admission_history_415_v1.py','native_admission_history_416_v1.py','native_admission_v4.py']:
 src=OLD/'publication-prep'/name;dest=STAGE/'publication-prep'/('native_admission_history_417_v1.py' if name=='native_admission_v4.py' else name);dest.write_bytes(src.read_bytes());rows.append(dict(source=pin(src),staged=pin(dest),destination='campaign-code/theory418/publication-prep/'+dest.name,byte_identical=True,kind='immutable-native-history'))
manifest=dict(schema='Theory418ProposedPublicationHelpers-v1',status='STAGED-NOT-INSTALLED-NOT-ADMITTED',files=rows,automatic_promotions=0,root_adjudicated=False,mathematical_credit=0,notes=['New five-campaign authorization418-422,index1','Post-baseline five discussion refinements preserve54 consumers without adding tests or contexts','Native history byte-identical;418zero-addition adapter separately staged','Trajectory family count derives from pinned actual evaluation','All actual mathematical, runtime and continuity roles still require root selection and independent review'])
(E/'publication-helper-stage-map-v1.json').write_text(json.dumps(manifest,indent=2)+'\n');(E/'publication-helper-stage-diff-v1.patch').write_text(''.join(diff));print(json.dumps({'helpers':len(rows),'status':manifest['status']}))
