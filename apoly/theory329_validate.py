"""Main-owned integration validation of append-only mathematics and actual execution."""
import json,re,subprocess
from hashlib import sha256
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def require(c,m):
 if not c:raise ValueError(m)

def validate():
 from atlas_delta_adapter import digest_value
 from theory154_atlas import fast_materialize
 from theory111_closure import reconstruct_grammar
 from theory329_publish import CURRENT,FIRST_WORK,COLS
 from theory329_campaign import COMPONENTS,WORKS,schemas,coordinates
 from theory329_interfaces import SPECS,engine
 from theory329_services import verify,DEPENDENCY_PATH,DEPENDENCY_SHA
 from theory329_validation_run import cli_cases,validate_cli_response,FORMAL_KERNELS,NATIVE_CASE_NAMES
 checked=set();dep=read(DEPENDENCY_PATH);draft=dep['reviewed_unactivated_service_draft']
 def check(value,history=False):
  if isinstance(value,dict):
   if 'automatic_promotions' in value:require(value['automatic_promotions']==0,'automatic promotion')
   if 'path' in value and 'sha256' in value:
    p,h=value['path'],value['sha256']
    if p==draft['path'] and h==draft['sha256']:
     text=(ROOT/p).read_text().replace("DEPENDENCY_SHA='"+DEPENDENCY_SHA+"'","DEPENDENCY_SHA='PENDING'")
     require(sha256(text.encode()).hexdigest()==h,'service changed beyond activation')
    else:
     actual=p
     if history: raise ValueError('no unregistered historical pin substitution')
     require((ROOT/actual).is_file() and file_sha(ROOT/actual)==h,'changed pin '+p)
     checked.add(actual)
   for key in ('source_pins','pins','files','code_pins'):
    if isinstance(value.get(key),dict):
     for p,h in value[key].items():
      if isinstance(h,str) and re.fullmatch('[0-9a-f]{64}',h):
       named={'atlas_manifest_sha256':CURRENT['atlas'],'grammar_manifest_sha256':CURRENT['grammar'],
              'coordinate_meta_sha256':CURRENT['coordinates'],'reviewed_library_sha256':'theory257-techniques-v2.json'}
       check({'path':named.get(p,p),'sha256':h},history)
   for v in value.values():check(v,history)
  elif isinstance(value,list):
   for v in value:check(v,history)
 baseline=read('theory329-baseline.json');parent=baseline['data']
 for row in baseline['pins']:
  if row['path'] in ('search-current.json','search-manual.md'):
   raw=subprocess.check_output(['git','show',baseline['commit']+':'+row['path']],cwd=ROOT)
   require(sha256(raw).hexdigest()==row['sha256'],'baseline mutable pin mismatch')
  else:check(row)
 require(parent['atlas']=='atlas-deltas/theory328/atlas/manifest.json','wrong parent atlas')
 for p in parent.values():require(any(r['path']==p for r in baseline['pins']),'parent lacks pin')
 spec=read('theory329-publication-spec-v2.json');pub=read('theory329-publication-v1.json')
 require(spec['components']==json.loads(json.dumps(COMPONENTS)),'component inventory differs')
 require(spec['works']==json.loads(json.dumps(WORKS)),'work inventory differs')
 require(spec['schemas']==json.loads(json.dumps(schemas())),'schema inventory differs')
 require(spec['coordinates']==json.loads(json.dumps(coordinates())),'coordinate inventory differs')
 require((len(WORKS),len(spec['schemas']),len(spec['coordinates']),len(SPECS))==(24,20,10,6),'wrong reviewed scope')
 require(pub['current']==CURRENT and {k:v['path'] for k,v in pub['parent'].items()}==parent,'wrong publication routing')
 check(pub);verify();check(dep);check(read('theory329-runtime-activation-v2.json'))
 require(DEPENDENCY_SHA==file_sha(ROOT/DEPENDENCY_PATH),'wrong activation digest')
 require(DEPENDENCY_PATH=='theory329-runtime-dependencies-v2.json','inactive draft selected')
 parent_closure=read('theory328-runtime-dependencies-v2.json')
 active_pins={r['path']:r['sha256'] for r in dep['pins']}
 require(all(active_pins.get(r['path'])==r['sha256'] for r in parent_closure['pins']),
         'direct-service guard lost an inherited dependency')
 for name in ('scroll-evidence.json','work2-evidence.json','hodge-data.json','metric-evidence.json',
              'completion-evidence-v2.json','completion-evidence-correction.json','scroll-independent.json',
              'native-geometry-independent.json','hodge-independent.json','review-resolution.json',
              'hodge-corpus.json','metric-corpus.json','completion-corpus.json','corpus.json'):
  check(read('theory329-'+name))
 for source_packet in ('theory329-hodge-corpus.json','theory329-metric-corpus.json','theory329-completion-corpus.json'):
  def source_hashes(value):
   if isinstance(value,dict):
    for key in ('raw','archive'):
     path=value.get('path' if key=='raw' else 'archive_path');h=value.get(key+'_sha256')
     if path is not None and h is not None:check({'path':path,'sha256':h})
    for item in value.values():source_hashes(item)
   elif isinstance(value,list):
    for item in value:source_hashes(item)
  source_hashes(read(source_packet))
 adjudication=read('theory329-source-adjudication.json');check(adjudication)
 require(adjudication['metadata_contacts']==30 and len(adjudication['selected_source_checked_contacts'])==8
         and adjudication['unadjudicated_contacts']==22 and adjudication['source_to_native_casts']==0,
         'source review coverage misstated')
 old,new=fast_materialize(parent['atlas']),fast_materialize(CURRENT['atlas'])
 require(FIRST_WORK==old['work']+1,'work numbering discontinuity')
 require(digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest'],'atlas digest mismatch')
 for c in COLS:
  require(new[c][:len(old[c])]==old[c],'historical prefix changed '+c)
  require(len(new[c])==pub['global_counts'][c] and len(new[c])-len(old[c])==pub['new_counts'][c],'counts mismatch '+c)
  require(len({r['id'] for r in new[c]})==len(new[c]),'duplicate identity '+c)
  for row in new[c][len(old[c]):]:check(row)
 nodes={r['id'] for r in new['nodes']};edges={r['id'] for r in new['edges']}
 require(all(r['source'] in nodes and r['target'] in nodes for r in new['edges'][len(old['edges']):]),'bad endpoints')
 require(all(set(r['incidence'])<=edges for r in new['higher_cells'][len(old['higher_cells']):]),'bad higher incidence')
 require(new['residual_transitions'][:len(old['residual_transitions'])]==old['residual_transitions'],'old residual changed')
 og,ng=reconstruct_grammar(parent['grammar']),reconstruct_grammar(CURRENT['grammar'])
 require(ng[:len(og)]==og and len(ng)==pub['grammar_total']==45331,'grammar prefix/count mismatch')
 added=ng[len(og):];names={x[0] for x in SPECS}
 require({r['executor'] for r in added if r['semantic_executable']}==names,'executor inventory mismatch')
 require(sum(bool(r['semantic_executable']) for r in added)==6,'wrong executable grammar count')
 check(added)
 cm=read(CURRENT['coordinates']);check(cm)
 require(cm['parent_count']==read(parent['coordinates'])['target_count'] and cm['target_count']==1173,'coordinate totals')
 require(cm['jsonl_sha256']==file_sha(ROOT/cm['jsonl']),'coordinate file hash')
 require(cm['records']==[json.loads(s) for s in (ROOT/cm['jsonl']).read_text().splitlines()],'coordinate rows')
 require(len(cm['records'])==10 and len({r['id'] for r in cm['records']})==10,'coordinate identity count')
 for r in cm['records']:
  require(digest_value({k:v for k,v in r.items() if k!='semantic_hash'})==r['semantic_hash'],'coordinate semantic digest')
  require(all(len(a['labels'])==n for a,n in zip(r['axes'],r['shape'])),'coordinate axes')
 config=read('theory329-current-config.json')
 require(config['backend']=='theory329_live_search_current' and config['data']==CURRENT,'current config')
 for live,snap in [('search-current.json','theory329-current-config.json'),('search-manual.md','theory329-search-manual-snapshot.md')]:
  require((ROOT/live).read_bytes()==(ROOT/snap).read_bytes(),'snapshot mismatch')
 for n in range(FIRST_WORK,FIRST_WORK+len(WORKS)):
  require((ROOT/f'work-{n}.md').is_file(),'missing work')
  ev=read(f'evidence/Theory329-work-{n}-v1.json');require(ev['work']==n,'wrong work evidence');check(ev)
 require(len(new['phase_grouped_work_records']['records'])==24,'work manifest coverage');check(new['phase_grouped_work_records'])
 halo=read('theory329-conditioned-halo.json');prior=read('theory328-conditioned-halo.json');check(halo)
 previous={r['client_id']:r for r in prior['clients']};obligations=0
 require(len(halo['clients'])==4 and halo['all_fifteen_hard_gates_remain_open'],'halo count')
 for c in halo['clients']:
  p=previous[c['client_id']];s=read(c['spec_file']['path'])
  require(c['spec_file']==p['spec_file'],'benchmark source changed')
  require(c['obligations']==p['obligations']==s['hard_obligations'],'hard obligations changed')
  require(c['standing_residual_ASTs']==p['standing_residual_ASTs']==s['normalized_residuals'],'residual AST changed')
  require(c['standing_residual_after']==c['standing_residual_ASTs'],'residual status changed')
  require(all(r['status']=='open' for r in c['obligations']) and c['hard_gate_status']=='unchanged-open','unproved gate discharge')
  if c['client_id']=='condensed-perfectoid':require(c['scoped_discharge']==p['scoped_discharge'],'Theory271 changed')
  obligations+=len(c['obligations'])
 require(obligations==15,'wrong gate total')
 probes=read('theory329-native-probes-v2.json');sketch=read('theory329-sketch-feedback-v2.json');policy=read('theory329-policy.json')
 check(probes);check(sketch);check(policy);check(read('theory329-mechanism-contracts.json'))
 contracts=read('theory329-mechanism-contracts.json')['contracts']
 require(len(contracts)==20 and sum(r['authority']=='reviewed supplied literal operation' for r in contracts)==6,
         'mechanism contract inventory changed')
 require((probes['native_rules'],probes['native_interfaces'],probes['catalogue_objects'])==(295,307,54),'native counts')
 require(len(probes['events'])==10 and len(probes['hostile_events'])==10,'probe counts')
 require(all(e['probe']['status']=='constructed' for e in probes['events']),'positive probe failure')
 require(all(e['probe']['status'] in ('no-certificate','budget-stop') for e in probes['hostile_events']),'hostile certificate')
 require(probes['source_record_bindings']==probes['first_origin_discoveries_from_these_executions']==0,'source cast/false invention')
 require(len(sketch['families'])==8 and sketch['first_origin_discoveries']==0,'sketch claim')
 for f in sketch['families']:
  require(f['total_recursive_calls']<=64 and all(r['holes'] for r in f['before']),'missing bounded hole')
  require(any(not r['holes'] and not r['debt'] for r in f['after']),'completion failure')
  require(not any(not r['holes'] and not r['debt'] for r in f['hostile']),'wrong coefficient completed')
 require(policy['readiness']=='closed' and all(policy[k] is False for k in ('training_enabled','reinforcement_learning_enabled','return_conditioning_enabled','weights_written')),'unapproved training')
 trajectories=[json.loads(s) for s in (ROOT/'theory329-trajectories.jsonl').read_text().splitlines()]
 require(len(trajectories)==policy['raw_episodes']==28 and len({r['origin_family'] for r in trajectories})==policy['origin_family_count']==4,'origin grouping')
 require(policy['effective_independent_sample_size'] is None and policy['equal_checker_learned_gain'] is None,'unsupported statistical result')
 ids={r['id'] for r in trajectories}
 require(sum('parent_episode_id' in r for r in trajectories)==1,'feedback edge absent')
 require(all(r.get('parent_episode_id') in ids for r in trajectories if 'parent_episode_id' in r),'feedback parent missing')
 run=read('theory329-validation-runs.json');check(run)
 require(run['status']=='passed' and run['mode']=='--run-final' and run['frozen_final_receipt'],'not final executed validation')
 require(run['tests']['campaign_tests']>=54 and run['tests']['manual_fixture_tests']==11,'test inventory incomplete')
 for r in run['tests']['runs']:
  output=r['stdout']+r['stderr'];require(r['exit_code']==0 and output.rstrip().endswith('OK'),'failed actual suite')
  require(int(re.search(r'Ran (\d+) tests?',output)[1])==r['observed_tests']==len(r['expected_test_ids']),'suite inventory')
 formal=run['formal'];require(formal['kernel_count']==8 and tuple(formal['kernel_names'])==FORMAL_KERNELS,'Lean inventory')
 require(len(formal['runs'])==1 and formal['runs'][0]['exit_code']==0
         and 'sorryAx' not in formal['runs'][0]['output'],'Lean failed')
 require(run['cli']['public_recipe_count']==6 and run['cli']['native_constructor_count']==6,'CLI coverage')
 require([r['name'] for r in run['cli']['runs']]==[n for n,_ in cli_cases()],'CLI inventory')
 for r,(name,args) in zip(run['cli']['runs'],cli_cases()):
  require(r['exit_code']==0,'CLI failed');validate_cli_response(name,json.loads(r['stdout']),config,args)
 cache=read('theory329-cache-final.json')
 require(not cache['under_tmp'] and cache['logical_bytes']<=cache['max_bytes'] and cache['snapshot_count']<=cache['max_snapshots'],'cache cap')
 verify()
 result={'schema':'Theory329Validation-v1','baseline_commit':baseline['commit'],
  'publication':pin('theory329-publication-v1.json'),'executed_runs':pin('theory329-validation-runs.json'),
  'integration_validator':pin('apoly/theory329_validate.py'),
  'runtime_dependencies':pin(DEPENDENCY_PATH),'authority_review':pin('theory329-publication-review.md'),
  'corpus':pin('theory329-corpus.json'),'policy':pin('theory329-policy.json'),
  'current_config':pin('theory329-current-config.json'),'cache':pin('theory329-cache-final.json'),
  'checked_pin_count':len(checked),'work_count':24,'work_range':[40786,40809],
  'schema_count':20,'coordinates_added':10,'Python_tests':run['actual_total_test_count'],'campaign_tests':run['tests']['campaign_tests'],
  'formal_kernel_count':8,'actual_CLI_recipes':12,'native_rules':295,'native_interfaces':307,
  'native_analyses':10,'hostile_native_rejections':10,'sketch_families':8,'source_contacts_read':8,
  'standing_benchmark_discharge':0,'training_enabled':False,'automatic_promotions':0}
 install('theory329-validation.json',json_data(result));print('PASS complete integration',len(checked),'pins')
 return result
if __name__=='__main__':validate()
