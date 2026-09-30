"""Main integration checks against actual runs and append-only mathematical data."""
import json, re, subprocess
from hashlib import sha256
from theory257_adjudication import ROOT, file_sha, install, json_data
from atlas_delta_adapter import digest_value

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def need(c,m):
 if not c:raise ValueError(m)

def validate():
 from theory330_services import verify, DEPENDENCY_PATH, DEPENDENCY_SHA
 from theory330_publish import CURRENT, PARENT, COLS, FIRST_WORK
 from theory330_campaign import COMPONENTS, WORKS, schemas, coordinates
 from theory330_validation_run import cli_cases, validate_cli_response, KERNELS
 from theory154_atlas import fast_materialize
 from theory111_closure import reconstruct_grammar
 checked=set()
 def check(obj):
  if isinstance(obj,dict):
   if 'automatic_promotions' in obj:need(obj['automatic_promotions']==0,'promotion authority')
   if 'path' in obj and 'sha256' in obj:
    p,h=obj['path'],obj['sha256'];need(file_sha(ROOT/p)==h,'changed pin '+p);checked.add(p)
   for v in obj.values():check(v)
  elif isinstance(obj,list):
   for v in obj:check(v)
 baseline=read('theory330-baseline.json')
 for r in baseline['pins']:
  if r['path'] in ('search-current.json','search-manual.md'):
   raw=subprocess.check_output(['git','show',baseline['commit']+':'+r['path']],cwd=ROOT)
   need(sha256(raw).hexdigest()==r['sha256'],'historical mutable baseline')
  else:check(r)
 need(PARENT==baseline['data'] and FIRST_WORK==40810,'baseline routing')
 spec=read('theory330-publication-spec-v1.json');pub=read('theory330-publication-v1.json')
 need(spec['components']==json.loads(json.dumps(COMPONENTS)) and spec['works']==json.loads(json.dumps(WORKS)),'published scope')
 need(spec['schemas']==json.loads(json.dumps(schemas())) and spec['coordinates']==json.loads(json.dumps(coordinates())),'schema/coordinate inventory')
 need((len(WORKS),len(spec['schemas']),len(spec['coordinates']))==(31,21,11),'scope count')
 need(pub['current']==CURRENT and {k:r['path'] for k,r in pub['parent'].items()}==PARENT,'publication routing')
 check(pub);verify();dep=read(DEPENDENCY_PATH)
 need(DEPENDENCY_SHA==file_sha(ROOT/DEPENDENCY_PATH),'runtime activation')
 olddep=read('theory329-runtime-dependencies-v2.json');active={r['path']:r['sha256'] for r in dep['pins']}
 need(all(active.get(r['path'])==r['sha256'] for r in olddep['pins']),'flattened inherited dependency lost')
 check(read('theory330-runtime-activation-v2.json')['activated_service'])
 draft=dep['reviewed_unactivated_service_draft'];raw=(ROOT/draft['path']).read_text()
 need(sha256(raw.replace("DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'","DEPENDENCY_SHA='PENDING'").encode()).hexdigest()==draft['sha256'],'activation changed service beyond review')
 check(dep['historical_service']);check(dep['v1_activation']);check(dep['additional_review'])
 for p in ('theory330-corpus.json','theory330-work2-metric-corpus.json','theory330-source-adjudication.json',
  'theory330-geometry.json','theory330-hodge.json','theory330-work2-evidence.json',
  'theory330-metric-evidence.json','theory330-completion.json','theory330-PDE-first-step.json'):
  check(read(p))
 adjudication=read('theory330-source-adjudication.json')
 need(len(adjudication['contacts'])==30 and all(r['native_binding'] is False for r in adjudication['contacts']),'contact authority')
 old,new=fast_materialize(PARENT['atlas']),fast_materialize(CURRENT['atlas'])
 need(FIRST_WORK==old['work']+1 and new['work']==40840,'work continuity')
 need(digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest'],'atlas semantic digest')
 for c in COLS:
  need(new[c][:len(old[c])]==old[c],'changed old prefix '+c)
  need(len(new[c])==pub['global_counts'][c] and len(new[c])-len(old[c])==pub['new_counts'][c],'atlas count '+c)
  need(len({r['id'] for r in new[c]})==len(new[c]),'duplicate record '+c)
  for r in new[c][len(old[c]):]:check(r)
 for k in ('global_frontiers','residual_transitions'):need(new[k][:len(old[k])]==old[k],'historical '+k)
 nodes={r['id'] for r in new['nodes']};edges={r['id'] for r in new['edges']}
 need(all(r['source'] in nodes and r['target'] in nodes for r in new['edges'][len(old['edges']):]),'edge endpoints')
 need(all(set(r['incidence'])<=edges for r in new['higher_cells'][len(old['higher_cells']):]),'higher incidence')
 og,ng=reconstruct_grammar(PARENT['grammar']),reconstruct_grammar(CURRENT['grammar'])
 need(ng[:len(og)]==og and len(ng)==pub['grammar_total']==45352,'grammar prefix/count')
 need(sum(r['semantic_executable'] for r in ng[len(og):])==5,'executable grammar authority')
 for r in ng[len(og):]:check(r)
 cm=read(CURRENT['coordinates']);check(cm)
 rows=[json.loads(s) for s in (ROOT/cm['jsonl']).read_text().splitlines()]
 need(rows==cm['records'] and len(rows)==11 and cm['target_count']==pub['coordinate_total']==1184,'coordinate count')
 need(cm['digest']==digest_value({k:v for k,v in cm.items() if k!='digest'}),'coordinate manifest digest')
 for r in rows:
  need(r['raw_value_hash']==digest_value(r['values']) and r['shape_hash']==digest_value(r['shape']),'coordinate numeric hash')
  typed={k:r[k] for k in ('carrier','coefficient','coordinate_type','values','axes','receiver_scope')}
  need(r['typed_value_hash']==digest_value(typed),'coordinate typing hash')
  need(r['semantic_hash']==digest_value({k:v for k,v in r.items() if k!='semantic_hash'}),'coordinate semantic hash')
  need(all(len(a['labels'])==n for a,n in zip(r['axes'],r['shape'])),'coordinate axes')
 manifest=read(CURRENT['atlas']);workrows=manifest['top_level_overlay']['phase_grouped_work_records']['records']
 need([r['work'] for r in workrows]==list(range(40810,40841)),'work addresses')
 for r in workrows:
  check(r);check(read(r['evidence']['path']))
 halo=read('theory330-conditioned-halo.json');check(halo);prior=read('theory329-conditioned-halo.json')
 previous={r['client_id']:r for r in prior['clients']};gates=0
 need(len(halo['clients'])==4 and halo['all_fifteen_hard_gates_remain_open'],'halo')
 for c in halo['clients']:
  p=previous[c['client_id']];source=read(c['spec_file']['path'])
  need(c['spec_file']==p['spec_file'] and c['obligations']==p['obligations']==source['hard_obligations'],'benchmark baseline drift')
  need(c['standing_residual_ASTs']==p['standing_residual_ASTs']==c['standing_residual_after'],'benchmark residual drift')
  need(all(r['status']=='open' for r in c['obligations']) and c['hard_gate_status']=='unchanged-open','unproved broad discharge')
  gates+=len(c['obligations'])
 need(gates==15,'hard gates')
 probe=read('theory330-native-probes-v1.json');sketch=read('theory330-sketch-feedback-v1.json')
 check(probe);check(sketch)
 need((probe['native_rules'],probe['native_interfaces'],probe['catalogue_objects'])==(300,312,54),'runtime inventory')
 need(len(probe['events'])==12 and all(r['probe']['status']=='constructed' for r in probe['events']),'native probes')
 need(len(probe['hostile_events'])==9 and all(r['probe']['status'] in ('no-certificate','budget-stop') for r in probe['hostile_events']),'hostile probes')
 need(probe['source_record_bindings']==probe['first_origin_discoveries_from_these_executions']==0,'source cast/first origin')
 need(len(sketch['families'])==10 and all(f['first_origin_discovery'] is False for f in sketch['families']),'sketch count')
 for f in sketch['families']:
  need(f['calls']<=64 and all(r['holes'] for r in f['before']),'bounded missing premise')
  need(any(not r['holes'] and not r['debt'] for r in f['after']),'supplied sketch completion')
  need(not any(not r['holes'] and not r['debt'] for r in f['hostile']),'hostile sketch')
 contracts=read('theory330-mechanism-contracts.json');check(contracts)
 need(len(contracts['contracts'])==21 and sum(r['authority']=='reviewed supplied local analysis' for r in contracts['contracts'])==5,'contracts')
 policy=read('theory330-policy.json');check(policy)
 need(policy['readiness_gate']=='closed' and all(policy[k] is False for k in ('training_enabled','reinforcement_learning_enabled','return_conditioning_enabled','weights_written')),'policy authority')
 trajectories=[json.loads(s) for s in (ROOT/'theory330-trajectories.jsonl').read_text().splitlines()]
 need(len(trajectories)==policy['raw_episodes']==31 and len({r['origin_family'] for r in trajectories})==policy['conservative_origin_group_count']==5,'trajectory groups')
 need(policy['effective_independent_sample_size'] is None and policy['equal_checker_budget_learned_gain'] is None,'unmeasured learning')
 run=read('theory330-validation-runs.json');check(run)
 need(run['status']=='passed' and run['frozen_final_receipt'] and run['mode']=='--run-final','actual final execution')
 need(run['actual_total_test_count']==68 and run['tests']['campaign_tests']==57 and run['tests']['manual_fixture_tests']==11,'actual test counts')
 need(run['formal']['kernel_count']==7 and tuple(run['formal']['kernel_names'])==KERNELS,'Lean coverage')
 config=read('search-current.json')
 need(config==read('theory330-current-config.json') and config['data']==CURRENT,'maintained config')
 need((ROOT/'search-manual.md').read_bytes()==(ROOT/'theory330-search-manual-snapshot.md').read_bytes(),'maintained manual')
 need(len(run['cli']['runs'])==len(cli_cases())==16,'CLI coverage')
 for actual,(name,args) in zip(run['cli']['runs'],cli_cases()):
  need(actual['name']==name and actual['exit_code']==0,'CLI execution failed');validate_cli_response(name,actual['response'],config)
 cache=read('theory330-cache-final.json')
 need(cache==run['cache'] and not cache['under_tmp'] and cache['logical_bytes']<=cache['max_bytes'] and cache['snapshot_count']<=cache['max_snapshots'],'cache')
 need(run['independent_CAS']['reparsed_Q1_equations']==6,'independent CAS')
 verify()
 result={'schema':'Theory330Validation-v1','baseline_commit':baseline['commit'],
  'publication':pin('theory330-publication-v1.json'),'executed_runs':pin('theory330-validation-runs.json'),
  'integration_validator':pin('apoly/theory330_validate.py'),'runtime_dependencies':pin(DEPENDENCY_PATH),
  'authority_review':pin('theory330-publication-review.md'),'corpus':pin('theory330-corpus.json'),
  'policy':pin('theory330-policy.json'),'current_config':pin('theory330-current-config.json'),'cache':pin('theory330-cache-final.json'),
  'checked_pin_count':len(checked),'work_count':31,'work_range':[40810,40840],'schema_count':21,
  'coordinates_added':11,'Python_tests':68,'campaign_tests':57,'formal_kernel_count':7,'actual_CLI_recipes':16,
  'native_rules':300,'native_interfaces':312,'native_analyses':12,'hostile_native_rejections':9,
  'sketch_families':10,'source_contacts_read':30,'standing_benchmark_discharge':0,'training_enabled':False,'automatic_promotions':0}
 install('theory330-validation.json',json_data(result));print('PASS complete integration',len(checked),'pins')
 return result

if __name__=='__main__':validate()
