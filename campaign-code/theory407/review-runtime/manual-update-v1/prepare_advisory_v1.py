"""Static manual preparation only; no public execution or activation."""
from pathlib import Path
from hashlib import sha256
import json,re,shlex
R=Path(__file__).resolve().parents[4];D=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,obj):
 p=D/name;b=(json.dumps(obj,sort_keys=True,indent=2)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(p)
manual=D/'manual-input-v1.md';s=manual.read_text();allowed={'total','scoped','pending','new_records','new_services','services'}
assert set(re.findall(r'\{([a-z_]+)\}',s))==allowed
root=json.loads((R/'campaign-code/theory407/root/candidate-service-contracts-v1.json').read_text());services=root['services'];byid={x['id']:x for x in services};selected=json.loads((R/'campaign-code/theory407/root/selected-records-input-v1.json').read_text());recordids={r['id']for r in selected['records']}
commands=[]
for block in re.findall(r'```bash\n(.*?)```',s,re.S):
 for line in block.strip().splitlines():
  a=shlex.split(line);pinned=[]
  for token in a:
   p=R/token
   if p.is_file():pinned.append(pin(p))
  row=dict(command=line,expected_returncode=0,static_existing_path_pins=pinned,executed=False)
  if 'apoly/checked_source_service_qualified.py'in a and'execute'in a:
   ident=a[a.index('execute')+1];q=json.loads((R/a[a.index('--input')+1]).read_text());assert ident in byid and q['schema']==byid[ident]['input_schema'];row.update(service_id=ident,input=pin(a[a.index('--input')+1]),input_schema=q['schema'])
  if'query'in a and a[a.index('query')+1].startswith('t407-'):assert a[a.index('query')+1]in recordids
  commands.append(row)
assert len(commands)==18
assert {r['service_id']for r in commands if'service_id'in r}==set(byid)
for token in('index5','index720','three commitment bindings','full134','40-dimensional','normalized82','two centered CM','zero','427','439','430/440','25/33'):
 assert token in s,token
completed=json.loads((R/'campaign-code/theory407/root/binding-completion-candidates-v1.json').read_text());assert len(completed['completed_bindings'])==3
save('manual-static-validation-v1.json',dict(schema='Theory407ManualStaticValidation-v1',status='PASS-STATIC-ONLY',automatic_promotions=0,manual=pin(manual),commands=commands,literal_fenced_commands=len(commands),service_invocations=6,distinct_services=4,known_publish_placeholders=sorted(allowed),candidate_local_binding_completions=3,no_public_execution_or_admission=True,postactivation_execution_required=True))
guide='''Copy the reviewed draft bytes to campaign-code/theory407/root/manual-input-v1.md before the publication stage. The exact effective code in publication-prep/publish_scoped_math_v1.py reads that literal path; it replaces only {total}, {scoped}, {pending}, {new_records}, {new_services}, {services}, then freezes theory407-search-manual-v1.md. No new configuration key or template loader is needed.\n\nRoot integration sequence: retain the existing publication contract/inputs, install this draft as root/manual-input-v1.md, run python3 -B campaign-code/theory407/publication-prep/run_publication_v1.py all for the full in-memory dry run, then the same command with --apply after its validation. Once all required publication and continuity artifacts exist, run activate (dry run) then activate --apply through that same helper. It verifies both aliases and installs search-current.json plus search-manual.md from immutable snapshots. Root owns these writes; this advisory performs none. If the root already installed a different immutable theory407-search-manual-v1.md, do not overwrite it: stop and version the publication workflow explicitly.\n\nThe publication auditor should execute the18 literal fenced commands after actual activation, record six valid service calls including changed full134 and special82 requests, and separately exercise hostile/wrong-receiver recipes from the frozen runtime contracts. This static preparation does not replace the public audit. No commands or mathematical tests were rerun for this documentation task.\n'''
(D/'integration-v1.md').write_text(guide)
inputs=[pin('theory406-search-manual-v1.md'),pin('campaign-code/theory407/root/selected-records-input-v1.json'),pin('campaign-code/theory407/root/candidate-service-contracts-v1.json'),pin('campaign-code/theory407/root/binding-completion-candidates-v1.json'),pin('campaign-code/theory407/review-publication/complete-class-predicate-review-v1.json'),pin('campaign-code/theory407/review-geometry/NS-index720-addendum-v1.json'),pin('campaign-code/theory407/publication-prep/publish_scoped_math_v1.py'),pin('campaign-code/theory407/publication-prep/run_publication_v1.py'),pin('campaign-code/theory407/publication-engineering/inherited_logic_v1.py')]
save('advisory-v1.json',dict(schema='Theory407SearchManualDraftAdvisory-v1',status='READY-FOR-ROOT-REVIEW',automatic_promotions=0,root_adjudicated=False,manual_input_draft=pin(manual),static_validation=pin(D/'manual-static-validation-v1.json'),integration=pin(D/'integration-v1.md'),inputs=inputs,required_destination='campaign-code/theory407/root/manual-input-v1.md',frozen_manual_destination='theory407-search-manual-v1.md',live_alias_destination='search-manual.md',literal_fenced_commands=18,service_recipes=6,distinct_new_services=4,public_recipes_executed=False,required_later_phase='Postactivation actual public/manual checks by publication reviewer',historical_runtime_artifacts_unchanged=True,root_or_live_paths_written=False,substantive_research_credit=0))
print('PASS static18commands;6recipes4services;actual publication input path identified')
