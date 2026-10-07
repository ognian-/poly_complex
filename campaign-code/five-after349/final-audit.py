"""Audit five committed discovery scopes without rerunning historical mathematics.

Checks frozen byte/provenance/authority/commit chains and the current reviewed
runtime. It never promotes claims, trains models, manages mirrors or executes
archival producers. Run only after all five scoped closure commits exist.
"""
from pathlib import Path
from hashlib import sha256
import importlib,json,gzip,subprocess,sys
R=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(R/'apoly'))
START='93c82422b215927d0861ab78d0a133f16ca4b210'
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def check(row):
 assert pin(row['path'])['sha256']==row['sha256'],row['path']
def git(*a):return subprocess.check_output(['git',*a],cwd=R).decode().strip()
def ancestor(a,b):subprocess.check_call(['git','merge-base','--is-ancestor',a,b],cwd=R)
def canonical(v):return sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def audit():
 assert not git('status','--porcelain=v1','--untracked-files=all'),'final five-scope audit requires committed clean checkpoint'
 previous=START; rows=[]; archives=[]
 for n in range(350,355):
  t=f'theory{n}'; base=read(t+'-baseline.json'); cp=read(t+'-checkpoint.json'); validation=read(t+'-validation.json')
  assert base['commit']==cp['baseline_commit']==previous
  assert cp['campaign_number']==n-349 and cp['campaigns_requested']==5
  assert cp['status']=='scoped campaign complete after validation' and validation['status']=='PASS'
  assert validation['automatic_promotions']==cp['automatic_promotions']==0
  closure=git('log','--diff-filter=A','--format=%H','-1','--',t+'-checkpoint.json')
  assert git('show','-s','--format=%s',closure)==cp['closure_commit']['expected_message']
  assert len(cp['phase_commits'])==2
  commits=[git('rev-parse',p['commit']) for p in cp['phase_commits']]
  ancestor(previous,commits[0]);ancestor(commits[0],commits[1]);ancestor(commits[1],closure);ancestor(closure,'HEAD')
  for key in ['validation','synthesis','current_search','successor']:check(cp[key])
  spec=read(t+'-publication-spec.json');pub=read(t+'-publication.json'); binding=read(t+'-recurrent-lanes-root-binding.json')
  assert spec['automatic_promotions']==pub['automatic_promotions']==binding['automatic_promotions']==0
  check(pub['specification']);check(pub['publisher']);check(spec['main_review'])
  for key in ['blind_packet','source_packet','conditioned_halo','trajectory_policy','mathematical_review','runtime_review','runtime_manifest','native_probes']:check(binding[key])
  for row in binding['producer_code']:check(row)
  assert binding['standing_clients']==4 and binding['standing_open_gates']==15 and binding['automatic_hard_discharges']==0
  assert binding['training_enabled'] is False and binding['learned_model'] is None
  math=read(t+'-mathematical-tests.json');assert math['status']=='PASS' and math['automatic_promotions']==0 and math['formal_authority'] is False
  for row in math['sources']:check(row)
  indie=read(t+'-independent-review.json');assert str(indie.get('status',indie.get('decision',indie.get('verdict','')))).startswith('PASS') and indie['automatic_promotions']==0
  runtime=read(t+'-runtime-review.json');assert str(runtime.get('status',runtime.get('decision',runtime.get('verdict','')))).startswith('PASS') and runtime['automatic_promotions']==0
  sources=read(t+'-source-packet.json')
  for source in sources['sources']:
   check(source['source'])
   if source.get('metadata'):check(source['metadata'])
  recipes=read(t+'-search-recipes.json');assert recipes['status']=='PASS' and recipes['automatic_promotions']==0 and recipes['atlas_mutated'] is False and len(recipes['recipes'])==9
  for key in ['manual_snapshot','configuration_snapshot']:check(recipes[key])
  assert read(t+'-search-current.json')['data']==pub['current']
  halo=read(t+'-conditioned-halo.json');gates=[]
  assert len(halo['clients'])==4
  for client in halo['clients']:
   receipt=client['no_change_receipt'];assert receipt['hard_discharges']==receipt['automatic_promotions']==0
   for key in ['residual_digest','spec_digest','spec_file_sha256']:assert receipt[key+'_before']==receipt[key+'_after']
   for g in client['hard_gates']:assert g['hard_discharge'] is False and g['status']=='unchanged-open';gates.append(g['id'])
  assert len(gates)==len(set(gates))==15
  policy=read(t+'-policy-lane.json');assert policy['automatic_promotions']==0
  assert policy['execution']['equal_checker_budget_pass'] and policy['execution']['expected_guard_outcomes_pass']
  assert len(policy['baselines'])==2 and all(b['checker_budget']==policy['execution']['suite_rows'] for b in policy['baselines'])
  assert policy['deterministic_replay']['all_exact_result_hashes_equal']
  assert policy['readiness_gate']['learned_model'] is None and policy['readiness_gate']['supervised_training_run'] is False
  assert policy['effective_sample_size']['conservative_independent_campaigns']==1
  native=read(t+'-native-probes.json');assert native['automatic_promotions']==0 and native['inherited_forcing_chart_rejected']
  for row in native['executions']:
   assert row['checker_budget']==1 and row['envelope']['translation']['status']=='bound' and row['result']['status'] in ['constructed','obstructed']
  if 'full_execution_archive' in native:
   a=native['full_execution_archive'];check(a);raw=gzip.decompress((R/a['path']).read_bytes());assert len(raw)==a['uncompressed_bytes'] and sha256(raw).hexdigest()==a['uncompressed_sha256']
   full=json.loads(raw);assert len(full['executions'])==len(native['executions'])
   assert sorted(row['full_receipt_reference']['execution_index'] for row in native['executions'])==list(range(len(full['executions'])))
   for row in native['executions']:
    ref=row['full_receipt_reference'];original=full['executions'][ref['execution_index']]
    assert canonical(original)==ref['canonical_execution_sha256'] and canonical(original['result'])==ref['canonical_result_sha256'] and canonical(original['envelope'])==ref['canonical_envelope_sha256']
    assert ref['archive']==a['path']
    for key in ['family','mode','checker_budget']:assert row[key]==original[key]
    assert row['envelope']['translation']==original['envelope']['translation']
    for key,value in row['result'].items():assert original['result'][key]==value
   archives.append(dict(campaign=n,archive=a,exact_reconstruction=True));del raw,full
  atlas=read(pub['current']['atlas']);assert atlas['parent_manifest']==base['data']['atlas']
  assert read(pub['current']['grammar'])['parent_manifest']==base['data']['grammar']
  assert read(pub['current']['coordinates'])['parent_manifest']==pin(base['data']['coordinates'])
  works=atlas['top_level_overlay']['phase_grouped_work_records']['records'];assert len(works)==len(spec['works'])
  assert cp['work_addresses']==dict(first=spec['first_work'],last=spec['first_work']+len(works)-1)
  for work in works:check(work);check(work['evidence'])
  assert git('show',closure+':'+t+'-checkpoint.json')==json.dumps(cp,sort_keys=True,indent=2)
  rows.append(dict(campaign=n,number=n-349,title=spec['title'],baseline=previous,mathematics=commits[0],atlas_runtime_search=commits[1],closure=closure,checkpoint=pin(t+'-checkpoint.json'),validation=pin(t+'-validation.json'),main=spec['main_review'],synthesis=cp['synthesis'],successor=cp['successor'],actual_focused_tests=math['tests'],actual_native_modes=len(native['executions']),actual_CLI_recipes=len(recipes['recipes']),selected_source_pins=len(sources['sources']),works=len(works),publication_counts=pub['new_counts'],trajectory_execution=policy['execution'],recurrent_binding=pin(t+'-recurrent-lanes-root-binding.json'),standing_open_gates=15))
  previous=closure
 service=importlib.import_module('theory354_services');service.verify()
 config=read('search-current.json');pub=read('theory354-publication.json')
 assert config['backend']=='theory354_live_search_current' and config['data']==pub['current']
 for name in ['search-current.json','search-manual.md']:assert (R/name).read_bytes()==(R/('theory354-'+name)).read_bytes()
 names=git('diff','--name-only',START,'HEAD').splitlines();sizes=[(p,(R/p).stat().st_size) for p in names if (R/p).is_file()]
 assert sizes and all(size<100_000_000 for p,size in sizes)
 report=dict(schema='FiveCampaignsAfterTheory349FinalAudit-v1',status='PASS',automatic_promotions=0,automatic_hard_discharges=0,requested_campaigns=5,completed_campaigns=5,starting_commit=START,final_scoped_closure=previous,clean_committed_checkpoint_before_audit=True,campaigns=rows,actual_focused_tests=sum(r['actual_focused_tests'] for r in rows),actual_current_backend_mode_executions=sum(r['actual_native_modes'] for r in rows),actual_CLI_recipe_executions=sum(r['actual_CLI_recipes'] for r in rows),selected_source_pin_instances=sum(r['selected_source_pins'] for r in rows),fine_grain_work_records=sum(r['works'] for r in rows),runtime_manifest=pin(service.DEPENDENCY_PATH),runtime_pins_rehashed=len(read(service.DEPENDENCY_PATH)['pins']),current_manual=pin('search-manual.md'),current_configuration=pin('search-current.json'),current_snapshots_byte_equal=True,source_mirrors_read_only=True,full_native_archives=archives,all_changed_files_under_100MB=True,largest_changed_file=max(sizes,key=lambda v:v[1]),changed_files=len(sizes),standing_clients=4,standing_open_gates=15,training_enabled=False,learned_model=None,formal_authority=False,authority='root-reviewed receiver-local proofs and frozen independent/operational receipts; no historical mathematics replay or automatic promotion',effective_sample_caution='five correlated campaign scopes are not independent training families; no holdout or learned advantage claim',deferred='deep standing attacks lack matching native clients; general geometric/polygraphic/Floer, universal phase radius, heatFoxH and normalizedRDIC bridges remain guarded; Lean/lake unavailable',producer=pin(str(Path(__file__).relative_to(R))))
 out=R/'five-campaigns-after-theory349-final-audit.json';assert not out.exists();out.write_text(json.dumps(report,sort_keys=True,indent=2)+'\n')
 print('PASS five actual committed discovery scopes; tests',report['actual_focused_tests'],'native',report['actual_current_backend_mode_executions'],'CLI',report['actual_CLI_recipe_executions'],'works',report['fine_grain_work_records'])
if __name__=='__main__':audit()
