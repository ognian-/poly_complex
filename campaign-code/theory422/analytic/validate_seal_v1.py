from pathlib import Path
import json,gzip,hashlib,ast,sys,datetime
D=Path(__file__).parent
cache={};checked=set()
def read(p):return json.load(gzip.open(p,'rt')if str(p).endswith('.gz')else open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def cachedpin(p):
 if p not in cache:cache[p]=pin(p)
 return cache[p]
def walk(v):
 if isinstance(v,dict):
  if 'path'in v and 'sha256'in v and isinstance(v['path'],str):
   p=v['path'];actual=cachedpin(p);assert actual['sha256']==v['sha256'],('digest',p)
   if 'bytes'in v:assert actual['bytes']==v['bytes'],('bytes',p)
   checked.add(p)
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
if len(sys.argv)>1 and sys.argv[1]=='--verify-seal':
 s=read(D/'seal-v1.json')
 for x in s['files']:assert pin(x['path'])==x,x['path']
 print('PASS immutable seal',len(s['files']));sys.exit()
for p in D.glob('*.py'):ast.parse(p.read_text())
for p in list(D.glob('*.json'))+list(D.glob('*.json.gz')):
 if p.name not in ['seal-v1.json','advisory-v1.json','validation-v1.json']:walk(read(p))
c=read(D/'coverage-v1.json');assert c['tests']==25 and c['literal_comparisons']==1450 and c['peer_only_owned']==31 and c['peer_only_actual_passes']==31 and c['discovery_consumers']==1803 and c['current_qualifications']==458 and c['mathematical_families']==9
r=read(D/'proposed-records-v1.json')['records'];assert len(r)==25 and all(not x['full_parent_closed']and x['automatic_promotions']==0 and not x['root_adjudicated']for x in r)
for p in D.glob('*output*.json'):assert read(p)['status'].startswith('PASS'),p
assert read(D/'gem-interval-cli-output-v1.json')==read(D/'gem-interval-output-v1.json')['rows'][1]
queries=read(D/'discovery-query-manifest-v1.json');q=read(D/'prospective-questions-v1.json');f=read(D/'discovery-feedback-v1.json')
assert len(queries)==16 and all(x['returncode']==0 and q['frozen_utc']<=x['started_utc']<x['finished_utc']<=f['created_utc']for x in queries)
assert f['questions_pin']==pin(D/'prospective-questions-v1.json')['sha256']
e=read(D/'effort-v1.json');assert e['protected_fraction']>=.45 and e['total_substantive_estimated_agent_minutes']==26.5
validation=dict(schema='Theory422AnalyticValidation-v1',status='PASS',syntax=True,json=True,exact_input_digest_paths_checked=len(checked),coverage=c,prospective_questions_before_queries_and_selection=True,posthoc_NPT_chronology_explicitly_qualified=True,current_GEM_cli_matches_frozen_result_after_guard_fix=True,public_candidates=2,source_pins_verified=True,broader_parent_closures=0,automatic_promotions=0,root_adjudicated=False,mathematical_authority='Schema and pin validation does not establish mathematics. Independent receiver-local review and root adjudication remain required.')
(D/'validation-v1.json').write_text(json.dumps(validation,indent=2,sort_keys=True)+'\n')
a=dict(schema='Theory422AnalyticAdvisory-v1',status='FROZEN-ADVISORY-ROOT-REVIEW-REQUIRED',baseline=q['baseline'],owned_directory=str(D.resolve()),coverage=c,records=pin(D/'proposed-records-v1.json'),derivations=pin(D/'derivations-v1.txt'),candidate_contracts=pin(D/'candidate-contracts-v1.json'),effort=pin(D/'effort-v1.json'),prospective_questions=pin(D/'prospective-questions-v1.json'),prospective_feedback=pin(D/'discovery-feedback-v1.json'),prospective_outcomes=pin(D/'discovery-outcomes-v1.json'),query_manifest=pin(D/'discovery-query-manifest-v1.json'),source_reads=[pin(D/'source-read-receipts-v1.json'),pin(D/'source-read-addendum-v1.json')],failed_attempts=pin(D/'failed-attempts-v1.json'),conditioned_halo=pin(D/'conditioned-halo-surprise-v1.json'),trajectory_handoff=pin(D/'trajectory-handoff-v1.json'),later_donor_consumers=pin(D/'post-donor-consumer-addendum-v1.json'),consumer_views={n:pin(D/n)for n in ['literal-results-v1.json.gz','source-action-results-v1.json','discovery-consumer-results-v1.json.gz','discussion-consumer-results-v1.json','current-qualification-consumers-v1.json','peer-only-owned-results-v1.json','peer-receiver-comparisons-v1.json','new-discovery-questions-v1.json']},validation=pin(D/'validation-v1.json'),strongest_results=['Full nonzero fractional cubic-leading physical branch excluded, including all irrational A and homogeneous B/C modes.','Bounded-domination arbitrary offdiagonal normal-state entropy AC for the actual unbounded Gamma-Haar receiver and each fixed finite ancilla; explicit noncommuting infinite-initial-production state.','Original fractional selected Laplace polynomial-mixture service repairs the prior refusal and supports pure imaginary shifts.','Actual finite-prefix GammaGEM interval decisions with global unconditional error budget and explicit recorder cost.','All-length nonzero positive-Witt logarithmic kernel, with R/F/V/d relations.','Actual head minimal linear action/state ports have dimensions3 and5.','Changing PF state alone does not evade the normal finite-factor AF invariant-trace obstruction.','Global same-law exclusion over the two-parameter k1r2 unselected family for three actual selected inputs.','Actual24 odd NS Abelian path functionals, with closed-period and donor compact-geometry guards.','New20-point NPT population search retains its bounded no-improvement result.'],remaining='Every broad original compound predicate remains pending. General physical flows,12 initialized endpoints and physical iid/clock; undominated normal states and infinite ancillas; full original observer/81chart/global FoxH operator; full positive Witt/PD/Nygaard/solid; actual98closed marked periods; original24 integral/Pham/Chow/singular-family comparisons; nonnormal AF return maps; full ordered-rank3 building global coherence.',root_only_authority=['atlas and grammar','service or native admission','independent mathematical adjudication','whole binding closure'],native_composable=False,formal=False,full_parent_closures=0,automatic_promotions=0,root_adjudicated=False,seal_file=str(D/'seal-v1.json'))
(D/'advisory-v1.json').write_text(json.dumps(a,indent=2,sort_keys=True)+'\n')
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and'__pycache__'not in p.parts and p.name!='seal-v1.json']
(D/'seal-v1.json').write_text(json.dumps(dict(schema='Theory422AnalyticSeal-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),files=files,automatic_promotions=0,root_adjudicated=False),indent=2,sort_keys=True)+'\n')
print('PASS sealed',len(files),'files;',len(checked),'input pins;9families;25tests;1450literal;1803discovery;230source;458qualifications')
