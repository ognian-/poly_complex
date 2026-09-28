"""Current publication checks, not a historical mathematical replay."""
import json
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value
from theory314_live_search_current import CURRENT
from theory313_live_search_current import CURRENT as PARENT

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def validate():
 checked=set()
 def check(value):
  if isinstance(value,dict):
   if 'path' in value and 'sha256' in value:
    p=value['path'];assert file_sha(ROOT/p)==value['sha256'],p;checked.add(p)
   for x in value.values():check(x)
  elif isinstance(value,list):
   for x in value:check(x)
 pub=read('theory314-publication.json');check(pub);check(read('theory314-runtime-dependencies.json'))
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
 assert ng[:len(og)]==og and len(ng)==45061
 for r in ng[len(og):]:check(r)
 cm=read(CURRENT['coordinates']);check(cm)
 assert (cm['parent_count'],cm['target_count'],cm['new_count'])==(958,972,14)
 assert cm['jsonl_sha256']==file_sha(ROOT/cm['jsonl'])
 assert cm['records']==[json.loads(x) for x in (ROOT/cm['jsonl']).read_text().splitlines()]
 for r in cm['records']:assert digest_value({k:v for k,v in r.items() if k!='semantic_hash'})==r['semantic_hash']
 for live,frozen in [('search-current.json','theory314-current-config.json'),('search-manual.md','theory314-search-manual-snapshot-v1.md')]:
  assert (ROOT/live).read_bytes()==(ROOT/frozen).read_bytes()
 for n in range(40248,40280):
  check(read(f'evidence/Theory314-work-{n}-v1.json'));assert (ROOT/f'work-{n}.md').is_file()
 halo=read('theory314-conditioned-halo.json');check(halo)
 assert len(halo['clients'])==4 and halo['all_fifteen_hard_gates_remain_open']
 count=0
 for c in halo['clients']:
  spec=read(c['spec_file']['path'])
  assert c['obligations']==spec['hard_obligations'] and c['standing_residual_ASTs']==spec['normalized_residuals']
  count+=len(c['obligations'])
 assert count==15
 policy=read('theory314-policy.json');check(policy)
 assert not policy['training_enabled'] and policy['origin_family_count']==7 and policy['raw_episodes']==26
 probe=read('theory314-native-probes.json')
 assert len(probe['events'])==10 and len(probe['hostile_events'])==16
 assert (probe['native_rules'],probe['native_interfaces'],probe['catalogue_objects'])==(191,200,54)
 commands=[]
 for name in ('info','query','grammar','coordinates','chart','interfaces','native','native-integral-boundary','native-nonproduct'):
  p=f'theory314-cli-{name}-v1.json';envelope=read(p)
  assert envelope['exit_code']==0,name
  result=envelope['response'];assert result['backend']=='theory314_live_search_current'
  assert result['automatic_promotions']==0 and result['atlas_mutated'] is False
  if name.startswith('native'):assert result['result']['result']['status']=='constructed'
  commands.append(pin(p))
 co=read('theory314-cli-coordinates-v1.json')['response']['result']
 assert co['matched_before_cap']==1 and co['matches'][0]['declaration']['id']=='coord-t314-boundary-energy'
 gr=read('theory314-cli-grammar-v1.json')['response']['result']
 assert any(r['declaration']['output_sort']=='NativeDegreeTwoIsogenyNonTateCycleRecipe' for r in gr['matches'])
 tests=read('theory314-tests.json');assert len(tests['runs'])==2 and all(r['exit_code']==0 for r in tests['runs'])
 formal=read('theory314-formal.json');check(formal)
 assert formal['kernel_count']==7 and all(r['exit_code']==0 and 'sorryAx' not in r['output'] for r in formal['runs'])
 reviews=['hodge','hom-transfer','metrics-sources','publication']
 for name in reviews:
  assert (ROOT/f'theory314-review-{name}.md').is_file()
  check(read(f'theory314-review-{name}.json'))
 check(read('theory314-source-adjudication.json'))
 # Corpus staged-proof pins are historical reading-time evidence, not current runtime authorization.
 corpus=read('theory314-corpus.json');drift=[]
 def reading_pins(v):
  if isinstance(v,dict):
   if 'path' in v and 'sha256' in v and file_sha(ROOT/v['path'])!=v['sha256']:
    drift.append({'path':v['path'],'at_read_sha256':v['sha256'],'current_sha256':file_sha(ROOT/v['path'])})
   for x in v.values():reading_pins(x)
  elif isinstance(v,list):
   for x in v:reading_pins(x)
 reading_pins(corpus)
 assert all(r['path']=='theory314-finite.md' for r in drift),drift
 install('theory314-validation.json',json_data({'schema':'Theory314Validation-v1',
  'publication':pin('theory314-publication.json'),'mathematics_tests':pin('theory314-tests.json'),
  'formal':pin('theory314-formal.json'),'policy':pin('theory314-policy.json'),
  'active_trajectories':pin('theory314-trajectories.jsonl'),'active_halo_receipt':pin('theory314-conditioned-halo.json'),
  'trajectory_timing_semantics':pin('theory314-trajectory-semantics.md'),
  'commands':commands,'independent_reviews':[pin(f'theory314-review-{n}.md') for n in reviews],
  'runtime':pin('theory314-runtime-dependencies.json'),'mechanisms':pin('theory314-mechanism-contracts.json'),
  'reviewed_source_contacts':pin('theory314-source-adjudication.json'),'blind':pin('theory314-blind-halo.json'),
  'halo_interpretation':pin('theory314-conditioned-halo.md'),'corpus':pin('theory314-corpus.json'),
  'at_read_staged_document_changes':drift,
  'change_reason':'explicitly added corrected unchanged-Newton-support source guard; independent mathematics unchanged',
  'pins_checked':len(checked),'atlas_counts':pub['global_counts'],'grammar_count':len(ng),'coordinate_count':cm['target_count'],
  'historical_prefixes_preserved':True,'all_new_incidence_resolves':True,'configuration_and_manual_match_snapshots':True,
  'standing_benchmark_discharge':0,'automatic_promotions':0}))
 print('PASS Theory314 final validation',len(checked),'pins',flush=True)

if __name__=='__main__':validate()
