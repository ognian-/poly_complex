"""Main-owned recurrent lanes, mechanisms, snapshots and grouped trajectories."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
GROUPS={'cubic':'cycle-comparison','quadric':'cycle-comparison','marked':'cycle-comparison','compiler':'cycle-comparison',
 'incident':'incident-filling','hodge':'relative-regulator','spectral':'operator-deck','trace':'operator-deck',
 'artin':'coefficient-completion','geometric':'geometric-charts-metric'}
def build():
 parent='theory327-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
 delta={
 'classical-hodge':'Full Fermat cubic rational Hodge producer span; native quadric primitive and isogeny graph; actual ambient Kummer membrane recipe. General producer growth, complete arbitrary target comparison, normalized regulator and standing octic lift remain.',
 'categorical-kahler':'Actual native all-arity J-anchored Cech action and unary wedge homotopy; strict singular product separator. Identity-prefix/singular enhancement and broad categorical conjecture inputs remain.',
 'discrete-lie':'Native S3-by-circle all-degree trace complex and all-n log control; full-inertia nonsplit coarse twist. No general building, ambient Lie or arbitrary-group determinant extension.',
 'condensed-perfectoid':'Native infinite-coefficient skyscraper and ordinary nonperfect completion separator; Koszul masking of raw defect. Distinct from solid exchange; general completed site comparison and perfectoid realization remain.'}
 for c in clients:
  c['baseline_typed_trigger_outcome']=c.get('typed_trigger_outcome')
  c.update(blind_result='fresh blind four-client packets and orthogonal seed before conditioned corpus',
   conditioned_deep_attack=True,delta=delta[c['client_id']],residual_after=delta[c['client_id']],
   receiver_residual_after='All broad hard gates remain open.',hard_gate_status='unchanged-open',
   frontier_evidence=[pin('theory328-main-integration.md')],typed_trigger_outcome=delta[c['client_id']])
 install('theory328-conditioned-halo.json',json_data({'schema':'Theory328ConditionedHalo-v1',
  'clients':clients,'parent':pin(parent),'blind':pin('theory328-blind-halo.json'),
  'corpus':pin('theory328-corpus.json'),'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
 manifest=deepcopy(read('halo-deltas/theory327/manifest.json'));manifest.pop('previous_manifest',None)
 manifest.update(schema='Theory328HaloManifest-v1',parent_manifest=pin('halo-deltas/theory327/manifest.json'),
  active_parent_receipt=pin(parent),conditioned_receipt=pin('theory328-conditioned-halo.json'),
  packets=[pin('theory328-blind-halo.json'),pin('theory328-corpus.json')])
 install('halo-deltas/theory328/manifest.json',json_data(manifest))
 probes=read('theory328-native-probes.json');rows=[]
 parents={e['example_prefix']:f't328-result-{i}' for i,e in enumerate(probes['events'])}
 parents.update({e['example_prefix']:f't328-hostile-{i}' for i,e in enumerate(probes['hostile_events'])})
 for kind,key in [('result','events'),('hostile','hostile_events')]:
  for i,e in enumerate(probes[key]):
   r={'id':f't328-{kind}-{i}','raw_origin_tag':e['origin_family'],'origin_family':GROUPS[e['origin_family']],
    'question_pre_proof':False,'execution_post_proof':True,'question':e['question'],'proposal':e['proposal'],
    'probe':e['probe'],'feedback':e['feedback'],'source':pin('theory328-native-probes.json'),'automatic_promotions':0}
   if 'feedback_parent' in e:r.update(feedback_parent=e['feedback_parent'],parent_episode_id=parents[e['feedback_parent']])
   rows.append(r)
 for f in read('theory328-sketch-feedback.json')['families']:
  assert f['total_recursive_calls']<=64
  rows.append({'id':'t328-sketch-'+f['family'],'raw_origin_tag':f['origin_family'],
   'origin_family':GROUPS[f['origin_family']],'question_pre_proof':True,'concrete_AST_pre_proof':False,
   'execution_post_proof':True,'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probes'],
   'feedback':f['feedback'],'first_origin':f['first_origin'],'coefficient_profile':f['coefficient_profile'],
   'record_binding':False,'source':pin('theory328-sketch-feedback.json'),'automatic_promotions':0})
 install('theory328-trajectories.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in rows))
 install('theory328-policy.json',json_data({'schema':'Theory328Policy-v1','source':pin('theory328-policy.md'),
  'trajectories':pin('theory328-trajectories.jsonl'),'raw_episodes':len(rows),
  'origin_family_count':len({r['origin_family'] for r in rows}),'raw_origin_tag_count':len({r['raw_origin_tag'] for r in rows}),
  'origin_grouping':GROUPS,'origin_groups_are_not_independence_claims':True,
  'temporal_learned_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
  'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
  'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
  'hostile_classes':{'unknown_field':9,'erased_anchor':1,'receiver_guard':2,'budget_stop':1},
  'sketch_coefficient_mismatches':9,'preserved_feedback_parent_count':1,'sketch_conditional_completions':9,
  'source_review':pin('theory328-source-adjudication.json'),'prospective_questions':pin('theory328-search-questions.json'),
  'leakage_audit':'pre-proof semantic deck; post-proof concrete AST; conservatively grouped companions; no learned model',
  'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
  'weights_written':False,'readiness':'closed','automatic_promotions':0}))
 config=read('search-current.json');assert config['backend']=='theory328_live_search_current'
 install('theory328-current-config.json',json_data(config))
 install('theory328-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
 spec=read('theory328-publication-spec.json');contracts=[]
 for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
  comp=next(c for c in spec['components'] if c[0]==slug)
  contracts.append({'id':'T328-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
   'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
   'authority':'reviewed literal implementation' if i<9 else 'written mathematical schema, not executable',
   'default_record_binding':False,'automatic_promotions':0})
 install('theory328-mechanism-contracts.json',json_data({'schema':'Theory328PortableMechanisms',
  'contracts':contracts,'native_feedback':pin('theory328-native-probes.json'),'sketch_feedback':pin('theory328-sketch-feedback.json'),
  'first_origin':'manual, blind-independent and source-conditioned mathematics','automatic_promotions':0}))
 print('PASS recurrent records',len(rows),'episodes',len(contracts),'contracts; groups',len({r['origin_family'] for r in rows}))
if __name__=='__main__':build()
