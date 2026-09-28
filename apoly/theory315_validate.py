"""Check active publication, exact dependency pins and receiver evidence."""
import json,re,sys,time
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value
from theory315_live_search_current import CURRENT
from theory314_live_search_current import CURRENT as PARENT

def read(p):
 if '--await-artifacts' in sys.argv and not (ROOT/p).exists() and p.startswith('theory315-cli-'):
  print('Awaiting final execution receipt',p,flush=True)
  deadline=time.monotonic()+1200
  while not (ROOT/p).exists() and time.monotonic()<deadline:time.sleep(2)
 return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def validate():
 checked=set()
 def check(v):
  if isinstance(v,dict):
   if 'path' in v and 'sha256' in v:
    assert file_sha(ROOT/v['path'])==v['sha256'],v['path'];checked.add(v['path'])
   for x in v.values():check(x)
  elif isinstance(v,list):
   for x in v:check(x)
 pub=read('theory315-publication.json');check(pub);check(read('theory315-runtime-dependencies.json'))
 from theory315_services import verify
 verify()
 old,new=fast_materialize(PARENT['atlas']),fast_materialize(CURRENT['atlas'])
 assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
 for col in ('nodes','edges','higher_cells','proof_routes','residual_signatures'):
  assert new[col][:len(old[col])]==old[col],col
  assert len(new[col])==pub['global_counts'][col]
  assert len({r['id'] for r in new[col]})==len(new[col])
  for r in new[col][len(old[col]):]:check(r)
 nodes={r['id'] for r in new['nodes']};edges={r['id'] for r in new['edges']}
 assert all(r['source'] in nodes and r['target'] in nodes for r in new['edges'][len(old['edges']):])
 assert all(set(r['incidence'])<=edges for r in new['higher_cells'][len(old['higher_cells']):])
 og,ng=reconstruct_grammar(PARENT['grammar']),reconstruct_grammar(CURRENT['grammar'])
 assert ng[:len(og)]==og and len(ng)==45081
 for r in ng[len(og):]:check(r)
 assert sum(r['semantic_executable'] for r in ng[len(og):])==10
 cm=read(CURRENT['coordinates']);check(cm)
 assert (cm['parent_count'],cm['target_count'],cm['new_count'])==(972,987,15)
 assert cm['jsonl_sha256']==file_sha(ROOT/cm['jsonl'])
 assert cm['records']==[json.loads(x) for x in (ROOT/cm['jsonl']).read_text().splitlines()]
 for r in cm['records']:assert digest_value({k:v for k,v in r.items() if k!='semantic_hash'})==r['semantic_hash']
 for live,frozen in [('search-current.json','theory315-current-config.json'),('search-manual.md','theory315-search-manual-snapshot-v1.md')]:
  assert (ROOT/live).read_bytes()==(ROOT/frozen).read_bytes()
 for n in range(40280,40320):
  check(read(f'evidence/Theory315-work-{n}-v1.json'));assert (ROOT/f'work-{n}.md').is_file()
 halo=read('theory315-conditioned-halo.json');check(halo)
 assert len(halo['clients'])==4 and halo['all_fifteen_hard_gates_remain_open']
 count=0
 for c in halo['clients']:
  spec=read(c['spec_file']['path'])
  assert c['obligations']==spec['hard_obligations'] and c['standing_residual_ASTs']==spec['normalized_residuals']
  count+=len(c['obligations'])
 assert count==15
 policy=read('theory315-policy.json');check(policy)
 assert not policy['training_enabled'] and policy['origin_family_count']==7 and policy['raw_episodes']==23
 trajectories=[json.loads(s) for s in (ROOT/'theory315-trajectories.jsonl').read_text().splitlines()]
 assert all(r['execution_post_proof'] for r in trajectories)
 assert sum(r['question_pre_proof'] for r in trajectories)==2
 probe=read('theory315-native-probes.json')
 assert len(probe['events'])==9 and len(probe['hostile_events'])==14
 assert (probe['native_rules'],probe['native_interfaces'],probe['catalogue_objects'])==(201,212,54)
 assert all(e['probe']['status']=='constructed' for e in probe['events'])
 assert all(e['probe']['status']!='constructed' for e in probe['hostile_events'])
 commands=[]
 for name in ('info','query','grammar','coordinates','chart','interfaces','native-supplied-isogeny-cycle',
              'native-coherent-relative-thom','native-metric','native-rdic'):
  version=2 if name in ('query','coordinates') else 1
  p=f'theory315-cli-{name}-v{version}.json';e=read(p);assert e['exit_code']==0,name
  result=e['response'];assert result['backend']=='theory315_live_search_current'
  assert result['automatic_promotions']==0 and result['atlas_mutated'] is False
  if name.startswith('native'):assert result['result']['result']['status']=='constructed'
  commands.append(pin(p))
 co=read('theory315-cli-coordinates-v2.json')['response']['result']
 assert co['matched_before_cap']==1 and co['matches'][0]['declaration']['id']=='coord-t315-law-spectrum'
 gr=read('theory315-cli-grammar-v1.json')['response']['result']
 assert any(r['declaration']['output_sort']=='NativeOctonionicTraceModule' for r in gr['matches'])
 tests=read('theory315-tests.json')
 assert len(tests['runs'])==2 and all(r['exit_code']==0 for r in tests['runs'])
 assert [int(re.search(r'Ran (\d+) tests',r['output']).group(1)) for r in tests['runs']]==[68,11]
 formal=read('theory315-formal.json');check(formal)
 assert formal['kernel_count']==5 and all(r['exit_code']==0 and 'sorryAx' not in r['output'] for r in formal['runs'])
 reviews=['hodge','geometry','hom-transfer','metric-filtered','rdic','services','publication']
 for name in reviews:
  p=ROOT/f'theory315-review-{name}.md'
  if '--await-artifacts' in sys.argv and not p.exists():
   print('Awaiting independent review',p.name,flush=True)
   deadline=time.monotonic()+1200
   while not p.exists() and time.monotonic()<deadline:time.sleep(2)
  assert p.is_file()
 check(read('theory315-source-adjudication.json'));check(read('theory315-corpus.json'))
 # Independent packets pin reading-time staged producers; guard-only changes
 # are disclosed rather than pretending every historical pin is current.
 drift=[]
 def historical(v):
  if isinstance(v,dict):
   if 'path' in v and 'sha256' in v and file_sha(ROOT/v['path'])!=v['sha256']:
    drift.append({'path':v['path'],'at_read_sha256':v['sha256'],'current_sha256':file_sha(ROOT/v['path'])})
   for x in v.values():historical(x)
  elif isinstance(v,list):
   for x in v:historical(x)
 for p in ('theory315-review-rdic.json','theory315-review-hom-transfer.json','theory315-review-metric-filtered-v2.json'):
  historical(read(p))
 assert all(r['path'] in ('apoly/theory315_rdic.py','theory315-rdic.md','theory315-geometry.md') for r in drift),drift
 install('theory315-validation.json',json_data({'schema':'Theory315Validation-v1',
  'publication':pin('theory315-publication.json'),'mathematics_tests':pin('theory315-tests.json'),
  'formal':pin('theory315-formal.json'),'policy':pin('theory315-policy.json'),
  'trajectories':pin('theory315-trajectories.jsonl'),'halo':pin('theory315-conditioned-halo.json'),
  'runtime':pin('theory315-runtime-dependencies.json'),'mechanisms':pin('theory315-mechanism-contracts.json'),
  'source_adjudication':pin('theory315-source-adjudication.json'),'blind':pin('theory315-blind-halo.json'),
  'corpus':pin('theory315-corpus.json'),'main_integration':pin('theory315-main-integration.md'),
  'staging_clarifications':pin('theory315-staging-clarifications.md'),
  'operational_clarifications':pin('theory315-operational-clarifications.md'),
  'cache_recovery':pin('theory315-cache-recovery.json'),
  'independent_reviews':[pin(f'theory315-review-{n}.md') for n in reviews],
  'commands':commands,'at_read_guard_only_drift':drift,'pins_checked':len(checked),
  'atlas_counts':pub['global_counts'],'grammar_count':len(ng),'coordinate_count':cm['target_count'],
  'historical_prefixes_preserved':True,'all_new_incidence_resolves':True,
  'configuration_and_manual_match_snapshots':True,'standing_benchmark_discharge':0,'automatic_promotions':0}))
 print('PASS Theory315 validation',len(checked),'pins',flush=True)
if __name__=='__main__':validate()
