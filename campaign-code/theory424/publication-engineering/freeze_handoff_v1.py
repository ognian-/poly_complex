"""Freeze current engineering implementation pins, reviewed deltas and handoff only."""
from pathlib import Path
from hashlib import sha256
import argparse,ast,difflib,json
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir())
D='campaign-code/theory424/';E=D+'publication-engineering/'
def pin(p):
 p=str(p);b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def save(p,value):
 raw=value.encode()if isinstance(value,str)else(json.dumps(value,sort_keys=True,indent=2)+'\n').encode();q=R/p;assert p.startswith(E)and len(raw)<100000000;assert not q.exists()or q.read_bytes()==raw;q.write_bytes(raw);return pin(p)
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--revision',type=int,default=1);a=ap.parse_args();assert a.revision>0
 rows=[];diff=[]
 for folder in ('publication-engineering','publication-prep'):
  for p in sorted((R/D/folder).glob('*.py')):
   rel=str(p.relative_to(R));ast.parse(p.read_text());assert not p.is_symlink();old='campaign-code/theory423/'+folder+'/'+p.name
   if (R/old).exists():
    diff.extend(difflib.unified_diff((R/old).read_text().splitlines(True),p.read_text().splitlines(True),fromfile=old,tofile=rel));origin=pin(old)
   else:origin=None;diff.extend(difflib.unified_diff([],p.read_text().splitlines(True),fromfile='/dev/null',tofile=rel))
   rows.append(dict(current=pin(rel),source=origin))
 for name in ('native_admission_history_415_v1.py','native_admission_history_416_v1.py','native_admission_history_417_v1.py'):
  assert (R/D/'publication-prep'/name).read_bytes()==(R/'campaign-code/theory423/publication-prep'/name).read_bytes()
 assert (R/D/'publication-engineering/compact_ledger_events_v1.py').read_bytes()==(R/'campaign-code/theory423/publication-engineering/compact_ledger_events_v1.py').read_bytes()
 patch=save(E+f'operative-helper-diff-v{a.revision}.patch',''.join(diff));mapping=save(E+f'operative-helper-map-v{a.revision}.json',dict(schema='Theory424OperativePublicationHelperMap-v1',root_adjudicated=False,automatic_promotions=0,helpers=rows,diff=patch,historical_kernels_and_ledger_codec_byte_identical=True))
 commands={
 'selection':['python','-B',E+'prepare_selected_records_advisory_v1.py','--review-map',D+'root/current-review-map-v2.json'],
 'historical_qualifications':['python','-B',E+'prepare_historical_qualifications_v1.py','--selected',D+'root/selected-records-input-v1.json','--precedence',D+'root/current-producer-precedence-v1.json','--qualifications',D+'root/receiver-qualifications-v1.json'],
 'callable_metadata':['python','-B',E+'prepare_support_templates_v1.py','callable'],
 'evidence_adoption':['python','-B',E+'prepare_evidence_adoption_v1.py'],
 'current_reviewed_adapter_validation':['python','-B',E+'validate_current_adapters_v1.py'],
 'manual':['python','-B',E+'prepare_manual_advisory_v1.py'],
 'serialize_preview':['python','-B',E+'assemble_authorized_inputs_v6.py','all','--selection',D+'root/selected-records-input-v1.json','--continuity-inputs',D+'review-continuity/advisory-packet-v1.json'],
 'publication_preview':['python','-B',D+'publication-prep/run_publication_v8.py','all'],
 'activation_preview':['python','-B',D+'publication-prep/run_publication_v8.py','activate'],
 'closure_input_counts':['python','-B',E+'prepare_closure_inputs_v6.py','counts'],
 'closure_guidance':['python','-B',E+'finish_campaign_v9.py','missing'],
 'closure_validation':['python','-B',E+'finish_campaign_v9.py','validate']}
 tests=[D+'publication-prep/helper-guard-validation-v4.json',E+'closure-and-frontier-guard-validation-v2.json',E+'candidate-view-validation-v3.json',E+'publication-support-validation-v1.json']
 for p in tests:assert json.loads((R/p).read_bytes())['status'].startswith('PASS')
 handoff=dict(schema='Theory424PublicationPreparationHandoff-v1',status='HELPERS-PREPARED-GUARD-TESTED-CURRENT-VIEWS-PASS-ROOT-INTEGRATION-PENDING',root_adjudicated=False,automatic_promotions=0,helper_map=mapping,tests=[pin(p)for p in tests],support=pin(E+'publication-support-proposal-v1.json'),capture=pin(E+'opening-capture-advisory-v1.json'),runtime_role_map=pin(D+'runtime/publication-role-map-v1.json'),runtime_validator=pin(D+'runtime/publication_validation_v1.py'),runtime_seal=pin(D+'runtime/seal-v1.json'),commands=commands,
 command_notes=['Use actual explicit later revisions; filenames in commands are guidance, not automatic admission.','Root must complete current89 review map and adopt selected records before selection-dependent stages. Original integral candidate IDs and receiver claims stay literal; only explicit root overrides project them.','Root runtime review schema accepts bounded independence from runtime implementation with a mandatory mathematical-independence qualification; no false independent theorem review is inferred.','Decision proposal helper prepare_decision_advisory_v2.py requires exact --independent-review-packet and --local-binding-independent-review plus root final effort/halo/frontier/layout. Root alone adopts decisions.','Serializer preview is read-only; root applies with --apply --root-adjudicated after review. Publication runner uses a Git-directory lock even for preview; this subagent did not invoke it.','Current source/discovery fields preserve exact old source arrays, source-consumer pairs and discovery-consumer pairs while linking all89 current producers. Source identity growth, service executions, written results and native composition stay distinct.','Theory424 closure retains physical ledger and exact admitted checker; the staged rollover changes no canonical route during424. All artifacts remain strictly below100000000 bytes.','Current root effort_unit is passed through exactly; no administrative serialization or adapter testing is counted as paper implementation.','Root supplies synthesis-narrative-advisory-v1.md and successor-narrative-advisory-v1.md before prepare_closure_inputs_v6.py documents, or writes its own root-adjudicated documentary synthesis.','No whole-repository view was created. Root final public native/frontend checks remain separate from candidate/core checks.','Full publication, activation, conservation, public validation, clean commit and remote equality remain required. Theory424 cannot complete the424–427 goal; aggregate review remains required.'],
 pending=['complete root89 review map and exact selected/adopted metadata','fresh complete continuity assembly and independent literal/assembly review','root final effort/conditioned halo/source growth/frontier decisions','actual full in-memory publication preview and root installation','postactivation public frontend/manual/native validation','independent closure-schema review and official conservation checks','root synthesis, clean closure and documentary push'],
 authoritative_paths_written=[],git_actions=0,goal_mutations=0,publication_invocations=0,mathematical_execution_credit=0,source_execution_credit=0,effort=dict(kind='Administrative serialization and guard validation only',substantive_research_minutes=0,paper_implementation_minutes=0))
 ref=save(E+f'handoff-v{a.revision}.json',handoff);print(json.dumps(dict(status=handoff['status'],handoff=ref,helpers=len(rows)),indent=2))
if __name__=='__main__':main()
