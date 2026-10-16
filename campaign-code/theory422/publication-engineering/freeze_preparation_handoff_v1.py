"""Freeze the administrative proposal handoff; execute no public commands."""
from pathlib import Path
from hashlib import sha256
import difflib,json,re,shlex
R=next(p for p in Path(__file__).resolve().parents if (p/'AGENTS.md').is_file() and (p/'apoly').is_dir())
D='campaign-code/theory422/';E=D+'publication-engineering/'
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def save(p,value):
 b=(json.dumps(value,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();f=R/p
 assert not f.exists() or f.read_bytes()==b
 f.write_bytes(b);return pin(p)
manual=E+'manual-input-proposal-v1.md';text=(R/manual).read_text()
assert (R/manual).read_bytes()==(R/D/'root/manual-input-v2.md').read_bytes()
placeholders=re.findall(r'\{([^{}]+)\}',text)
assert set(placeholders)=={'new_records','new_services','services','total','scoped','pending'}
commands=[];ids={r['id']for r in read(D+'root/selected-records-input-v2.json')['records']}
service_ids={r['id']for r in read(D+'root/candidate-service-contracts-v1.json')['services']}
for block in re.findall(r'```(?:bash|sh|shell)?\n(.*?)```',text,re.S):
 for line in block.splitlines():
  if not line.strip():continue
  argv=shlex.split(line);assert argv[0]=='python3';script=argv[2] if argv[1]=='-B' else argv[1];assert (R/script).is_file()
  if '--config'in argv:assert argv[argv.index('--config')+1]=='theory422-search-current-v1.json'
  if script.endswith('reviewed_frontier_qualified.py')and 'query'in argv:assert argv[argv.index('query')+1]in ids
  if 'execute'in argv:
   assert argv[argv.index('execute')+1]in service_ids
   assert (R/argv[argv.index('--input')+1]).is_file()
  commands.append(dict(command=line,script=pin(script),actual_command_executed=False))
assert len(commands)==15
manual_report=save(E+'manual-proposal-static-validation-v1.json',dict(schema='Theory422ManualProposalStaticValidation-v1',status='PASS-STATIC-ONLY',root_adjudicated=False,automatic_promotions=0,manual_proposal=pin(manual),adopted_manual=pin(D+'root/manual-input-v2.md'),exact_adopted_bytes=True,placeholders=placeholders,commands=commands,public_execution_still_required=True,core_field_search_requires_exact_current_config_public_test=True,native_policy_view_requires_freeze_and_cleanup=True,optional_search_admission=None,mathematical_execution_credit=0,source_execution_credit=0))
adaptations=[]
for source,current in [('campaign-code/theory421/publication-engineering/prepare_historical_qualifications_v1.py',E+'prepare_historical_qualifications_v1.py'),('campaign-code/theory421/publication-engineering/prepare_adoption_advisories_v1.py',E+'prepare_decision_advisory_v1.py')]:
 diff=''.join(difflib.unified_diff((R/source).read_text().splitlines(True),(R/current).read_text().splitlines(True),fromfile=source,tofile=current))
 target=E+Path(current).stem+'-source-diff-v1.patch';p=R/target;assert not p.exists() or p.read_text()==diff;p.write_text(diff)
 adaptations.append(dict(source=pin(source),proposal_script=pin(current),diff=pin(target)))
names=['publication-support-proposal-v1.json','publication-support-validation-v1.json','selected-records-advisory-v1.json','current-producer-precedence-advisory-v1.json','selected-records-advisory-validation-v1.json','callable-metadata-root-qualification-proposal-v2.json','callable-selection-rebinding-validation-v2.json','callable-occurrence-adapter-proposal-v1.json','historical-qualification-admission-proposal-v1.json','historical-qualification-validation-v1.json','publication-decisions-advisory-v1.json','publication-decisions-advisory-validation-v1.json','manual-input-proposal-v1.md','synthesis-narrative-advisory-v1.md','successor-narrative-advisory-v1.md']
handoff=dict(schema='Theory422AdministrativePublicationPreparationHandoff-v1',status='PREPARED-ADVISORY-FROZEN',root_adjudicated=False,automatic_promotions=0,artifacts=[pin(E+n)for n in names],manual_static_validation=manual_report,source_adaptations=adaptations,current_selected=pin(D+'root/selected-records-input-v2.json'),current_precedence=pin(D+'root/current-producer-precedence-v2.json'),current_continuity=pin(D+'review-continuity/advisory-packet-v2.json'),final_effort=pin(D+'root/research-effort-final-v1.json'),selection_proposal_v1_is_historical_after_root_v2=True,root_alone_installs_and_adopts=True,public_commands_executed=0,mathematical_execution_credit=0,source_execution_credit=0,global_writes=0,remaining_root_steps=['Review/adopt decision proposal; run actual current authorized-input preview and root application.','Publish and test documented actual public commands, including current-config core-field experiment and guarded native417 route after freeze.','Use complete admitted frontier and actual successor arrays for unopened423 scope; inherited458 qualification count is opening history, final historical qualification count547.','Official closure and successor validation, independent aggregate review, clean pushed state, and final goal adjudication remain root-owned.'])
print(json.dumps(save(E+'administrative-preparation-handoff-v1.json',handoff),indent=2))
