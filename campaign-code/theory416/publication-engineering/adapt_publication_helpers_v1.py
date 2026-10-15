"""Reconstruct the bounded 416 helper adaptation from exact final 415 sources.

Only the two 416 publication directories are written. Historical native and
compact-ledger modules retain their exact bytes. The generated diff records
every changed line; adaptation supplies no mathematical or root authority.
"""
from pathlib import Path
from hashlib import sha256
import difflib,json,re

R=Path(__file__).resolve().parents[3]
OLD=R/'campaign-code/theory415'
NEW=R/'campaign-code/theory416'
FILES={
 'publication-prep':[
  'campaign_authorization_v1.py','campaign_context_v1.py','campaign_context_v2.py',
  'root_contract_v1.py','input_versions_v1.py','publication_io_v1.py',
  'run_publication_v5.py','compact_questions_v1.py','optional_search_admission_v1.py',
  'source_context_manifest_v1.py','preflight_v3.py','assemble_records_v3.py',
  'publish_scoped_math_v3.py','finalize_continuity_v3.py','publication_evidence_v2.py'],
 'publication-engineering':[
  'assemble_authorized_inputs_v5.py','finish_campaign_v6.py',
  'closure_receipt_views_v1.py','review_count_view_v2.py','whole_binding_closure_v1.py',
  'local_binding_review_preflight_v1.py','derive_context_counts_v1.py',
  'json_command_output_v1.py','publication_live_dependencies_v2.py',
  'prepare_support_advisory_v1.py','prepare_blind_namespace_v2.py',
  'ledger_encoding_admission_v1.py','prepare_ledger_advisory_v1.py',
  'official_commitment_check_v1.py','compact_ledger_events_v1.py']}

def pin(path):
 raw=path.read_bytes();return dict(path=str(path.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest())

def adapt(text,name):
 if name=='compact_ledger_events_v1.py':return text
 # Preserve historical runtime identities independently of current campaign IDs.
 historical=['apoly/current_atlas_search_415.py','apoly/policy_bound_search_415.py']
 if name in ('ledger_encoding_admission_v1.py','prepare_ledger_advisory_v1.py'):
  historical+=['campaign-code/theory414/publication-engineering/independent-compact-ledger-review-v1.json',
   'campaign-code/theory414/publication-engineering/compact_ledger_events_v1.py','reviewed414']
 for i,s in enumerate(historical):text=text.replace(s,f'@@HISTORICAL_{i}@@')
 # Ordered campaign identities only; no bare substring replacement of native IDs.
 text=re.sub(r'(Theory|theory|t)(414|415|416)(?=[^0-9]|$)',lambda m:m[1]+str(int(m[2])+1),text)
 text=re.sub(r'\b(414|415|416)\b',lambda m:str(int(m[1])+1),text)
 for i,s in enumerate(historical):text=text.replace(f'@@HISTORICAL_{i}@@',s)
 text=text.replace('native_admission_v2','native_admission_v3')
 if name=='campaign_authorization_v1.py':
  text=text.replace('AUTHORIZED = [415, 416, 417, 417]','AUTHORIZED = [414, 415, 416, 417]').replace('INDEX = 2','INDEX = 3')
 if name=='assemble_authorized_inputs_v5.py':
  text=text.replace('execution_scope_path, execution_scope_path,','execution_scope_path,')
 if name=='review_count_view_v2.py':text=text.replace('the 89 new scoped subclauses','new scoped subclauses')
 if name=='prepare_blind_namespace_v2.py':text=text.replace('import preflight_v2 as preflight','import preflight_v3 as preflight')
 if name=='official_commitment_check_v1.py':text=text.replace("refs['sealed_wrapper']","refs['cached_canonical_wrapper']")
 if name=='campaign_context_v1.py':
  text=text.replace("require(read_pinned(root,capture['official_opening_sealed_diagnostic'])['status']=='PASS-FROZEN-INPUT-CONDITION','Official opening input seal not passed')",
   "execution=read_pinned(root,capture['actual_opening_execution'])\n    canonical=execution['canonical_validation']\n    require(canonical['actual_exit_code']==0 and canonical['result']==capture['official_opening_check'],'Actual canonical opening invocation differs')\n    for key in ('unchanged_historical_wrapper','canonical'):read_pinned_bytes(root,canonical[key])")
  at='def exact_pin(root,path):'
  text=text.replace(at,"def read_pinned_bytes(root,ref):\n    require(exact_pin(root,ref['path'])==ref,'Pinned implementation changed: '+ref['path'])\n    return (Path(root)/ref['path']).read_bytes()\n\n"+at)
 if name=='prepare_support_advisory_v1.py':
  text=text.replace("    from verify_predecessor_v1 import verify\n    verify()\n",'')
  text=text.replace("official_opening_check=pin(D+'root/official-opening-check-v1.json'), official_opening_sealed_diagnostic=pin(D+'root/official-opening-sealed-diagnostic-v1.json')", "official_opening_check=pin(D+'root/opening-canonical-validation-v1.json'), actual_opening_execution=pin(D+'root/opening-actual-execution-v1.json')")
 return text

def main():
 rows=[];diff=[]
 for directory,names in FILES.items():
  (NEW/directory).mkdir(parents=True,exist_ok=True)
  for name in names:
   source=OLD/directory/name;target=NEW/directory/name
   old=source.read_text();new=adapt(old,name)
   if target.exists() and target.read_text()!=new:raise ValueError('Existing generated helper differs; preserve it and use a new adapter revision: '+str(target))
   if not target.exists():target.write_text(new)
   rows.append(dict(source=pin(source),target=pin(target),byte_identical=old==new))
   diff.extend(difflib.unified_diff(old.splitlines(True),new.splitlines(True),fromfile=str(source.relative_to(R)),tofile=str(target.relative_to(R))))
 historical=OLD/'publication-prep/native_admission_v2.py';target=NEW/'publication-prep/native_admission_history_415_v1.py'
 if target.exists() and target.read_bytes()!=historical.read_bytes():raise ValueError('Historical native validator changed')
 if not target.exists():target.write_bytes(historical.read_bytes())
 rows.append(dict(source=pin(historical),target=pin(target),byte_identical=True))
 manifest=dict(schema='Theory416PublicationHelperAdaptation-v1',status='PREPARED-NOT-ADMITTED',automatic_promotions=0,root_adjudicated=False,mathematical_execution_credit=0,source_execution_credit=0,files=rows,manual_followup_required=['Explicit416 native admission and native receipt adapter','Current runtime role owner/path declarations','Actual opening/continuity compatibility checks'],historical_opening_files_untouched=True)
 for name,raw in [('publication-helper-initial-diff-v1.patch',''.join(diff).encode()),('publication-helper-source-map-v1.json',(json.dumps(manifest,indent=2,sort_keys=True)+'\n').encode())]:
  p=NEW/'publication-engineering'/name
  if p.exists() and p.read_bytes()!=raw:raise ValueError('Immutable adaptation output differs')
  if not p.exists():p.write_bytes(raw)
 print(json.dumps(dict(status=manifest['status'],helpers=len(rows),automatic_promotions=0)))

if __name__=='__main__':main()
