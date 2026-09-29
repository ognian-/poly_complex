"""Exact active-publication validation, preserving all historical prefixes."""
import json,re
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory154_atlas import fast_materialize
from theory111_closure import reconstruct_grammar
from atlas_delta_adapter import digest_value
from theory316_live_search_current import CURRENT
from theory315_live_search_current import CURRENT as PARENT
def read(p):return json.loads((ROOT/p).read_text())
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
 pub=read('theory316-publication.json');check(pub)
 check(read('theory316-runtime-dependencies.json'))
 from theory316_services import verify
 verify()
 old,new=fast_materialize(PARENT['atlas']),fast_materialize(CURRENT['atlas'])
 assert digest_value(new)==read(CURRENT['atlas'])['target_semantic_digest']
 for c in ('nodes','edges','higher_cells','proof_routes','residual_signatures'):
  assert new[c][:len(old[c])]==old[c]
  assert len(new[c])==pub['global_counts'][c]
  assert len({r['id'] for r in new[c]})==len(new[c])
  for r in new[c][len(old[c]):]:check(r)
 nodes={r['id'] for r in new['nodes']};edges={r['id'] for r in new['edges']}
 assert all(r['source'] in nodes and r['target'] in nodes for r in new['edges'][len(old['edges']):])
 assert all(set(r['incidence'])<=edges for r in new['higher_cells'][len(old['higher_cells']):])
 og,ng=reconstruct_grammar(PARENT['grammar']),reconstruct_grammar(CURRENT['grammar'])
 assert ng[:len(og)]==og and len(ng)==45102
 for r in ng[len(og):]:check(r)
 assert sum(r['semantic_executable'] for r in ng[len(og):])==11
 cm=read(CURRENT['coordinates']);check(cm)
 assert (cm['parent_count'],cm['target_count'],cm['new_count'])==(987,1001,14)
 assert cm['jsonl_sha256']==file_sha(ROOT/cm['jsonl'])
 assert cm['records']==[json.loads(x) for x in (ROOT/cm['jsonl']).read_text().splitlines()]
 for r in cm['records']:assert digest_value({k:v for k,v in r.items() if k!='semantic_hash'})==r['semantic_hash']
 for live,frozen in [('search-current.json','theory316-current-config.json'),('search-manual.md','theory316-search-manual-snapshot-v1.md')]:
  assert (ROOT/live).read_bytes()==(ROOT/frozen).read_bytes()
 for n in range(40320,40360):
  check(read(f'evidence/Theory316-work-{n}-v1.json'));assert (ROOT/f'work-{n}.md').is_file()
 halo=read('theory316-conditioned-halo.json');check(halo)
 assert len(halo['clients'])==4 and halo['all_fifteen_hard_gates_remain_open']
 obligations=0
 for c in halo['clients']:
  spec=read(c['spec_file']['path'])
  assert c['obligations']==spec['hard_obligations'] and c['standing_residual_ASTs']==spec['normalized_residuals']
  obligations+=len(c['obligations'])
 assert obligations==15
 policy=read('theory316-policy.json');check(policy)
 assert not policy['training_enabled'] and policy['effective_independent_sample_size'] is None
 traces=[json.loads(s) for s in (ROOT/'theory316-trajectories.jsonl').read_text().splitlines()]
 assert len(traces)==policy['raw_episodes']
 assert all(r['execution_post_proof'] and not r['question_pre_proof'] for r in traces)
 assert len({r['origin_family'] for r in traces})==policy['origin_family_count']
 probe=read('theory316-native-probes.json')
 assert (probe['native_rules'],probe['native_interfaces'],probe['catalogue_objects'])==(212,224,54)
 assert len(probe['events'])==13 and len(probe['hostile_events'])==21
 assert all(e['probe']['status']=='constructed' for e in probe['events'])
 assert all(e['probe']['status']!='constructed' for e in probe['hostile_events'])
 sketch=read('theory316-sketch-feedback.json');check(sketch)
 assert len(sketch['families'])==4 and sketch['exact_receiver_probes']==4
 assert all(sum(f['constructor_calls'])<=64 for f in sketch['families'])
 assert sum(f['positive_completion'] for f in sketch['families'])==3
 commands=[]
 for name in ('info','query','grammar','coordinates','chart','interfaces','native-common-field-cycle-descent',
              'native-three-face-coherence','native-integral-Schur-minimum','native-diffuse-law-to-Mellin'):
  p=f'theory316-cli-{name}-v1.json';r=read(p)
  assert r['exit_code']==0,name
  response=r['response'];assert response['backend']=='theory316_live_search_current'
  assert response['automatic_promotions']==0 and response['atlas_mutated'] is False
  if name.startswith('native'):assert response['result']['result']['status']=='constructed'
  commands.append(pin(p))
 co=read('theory316-cli-coordinates-v1.json')['response']['result']
 assert co['matched_before_cap']==1 and co['matches'][0]['declaration']['id']=='coord-t316-diffuse-law-ranks'
 gr=read('theory316-cli-grammar-v1.json')['response']['result']
 assert any(r['declaration']['output_sort']=='NativeDiffuseLawMellin' for r in gr['matches'])
 tests=read('theory316-tests.json');assert len(tests['runs'])==2
 assert all(r['exit_code']==0 and r['output'].rstrip().endswith('OK') for r in tests['runs'])
 counts=[int(re.search(r'Ran (\d+) tests',r['output']).group(1)) for r in tests['runs']]
 assert counts[0]>=56 and counts[1]==11,counts
 formal=read('theory316-formal.json');check(formal)
 assert formal['kernel_count']==5 and all(r['exit_code']==0 and 'sorryAx' not in r['output'] for r in formal['runs'])
 reviews=['geometry','hodge-transfer','hom-quotient','rdic-metric','search','services','publication']
 reading_time_drift=[]
 for n in reviews:
  assert (ROOT/f'theory316-review-{n}.md').is_file()
  review=read(f'theory316-review-{n}.json')
  if n=='rdic-metric':
   # Explicit historical reading-time hashes are not current dependency pins.
   expected={
    'theory316-rdic.md':'7e6170647a213c654fa23869e516d2ae9c4a54364353d16010a82ed71bf35b43',
    'theory316-quotient.md':'01488357e86259b3ed8c0f0801f7311dde913fe2c474ec1da4cc56d0a57515ef',
    'apoly/theory316_quotient.py':'c7dbe17796246a4bd693502b39f2e5ef68741ab83d6f32ced62545392a038446',
    'theory316-quotient.json':'9ff54e9c1260071b8af325b955405f2b9bb6bb293f5592662fb22c9d3c62144f'}
   historical=review.pop('preclarification_pins')
   assert {r['path']:r['sha256'] for r in historical}==expected
   for r in historical:
    current=file_sha(ROOT/r['path'])
    if current!=r['sha256']:reading_time_drift.append({**r,'current_sha256':current})
  check(review)
  for key in ('pins','source_pins'):
   refs=review.get(key,{})
   if isinstance(refs,dict):
    for p,h in refs.items():
     if isinstance(h,str) and re.fullmatch('[0-9a-f]{64}',h):
      assert file_sha(ROOT/p)==h,p;checked.add(p)
 for p in ('theory316-source-adjudication.json','theory316-corpus.json','theory316-mechanism-contracts.json'):
  check(read(p))
 install('theory316-validation.json',json_data({'schema':'Theory316Validation-v1',
  'publication':pin('theory316-publication.json'),'mathematics_tests':pin('theory316-tests.json'),
  'formal':pin('theory316-formal.json'),'policy':pin('theory316-policy.json'),'trajectories':pin('theory316-trajectories.jsonl'),
  'halo':pin('theory316-conditioned-halo.json'),'runtime':pin('theory316-runtime-dependencies.json'),
  'mechanisms':pin('theory316-mechanism-contracts.json'),'source_adjudication':pin('theory316-source-adjudication.json'),
  'blind':pin('theory316-blind-halo.json'),'corpus':pin('theory316-corpus.json'),
  'main_integration':pin('theory316-main-integration.md'),'staging':pin('theory316-staging-clarifications.md'),
  'sketch_feedback':pin('theory316-sketch-feedback.json'),'multiscale':pin('theory316-multiscale-charts.json'),
  'independent_reviews':[pin(f'theory316-review-{n}.md') for n in reviews],
  'commands':commands,'pins_checked':len(checked),'Python_test_counts':counts,
  'explicit_preclarification_reading_time_drift':reading_time_drift,
  'atlas_counts':pub['global_counts'],'grammar_count':len(ng),'coordinate_count':cm['target_count'],
  'historical_prefixes_preserved':True,'all_new_incidence_resolves':True,
  'configuration_and_manual_match_snapshots':True,'standing_benchmark_discharge':0,'automatic_promotions':0}))
 print('PASS Theory316 validation',len(checked),'pins',counts,'tests',flush=True)
if __name__=='__main__':validate()
