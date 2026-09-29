"""Recurring lanes, proof-origin trajectories, mechanism contracts and snapshots."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    parent='theory324-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
    delta={
     'classical-hodge':'Effective closed matching-period disk and two-fibre exactness wall; actual normal-function extension data, native octic correspondence and universal cycle producer remain missing.',
     'categorical-kahler':'Strict relative associative inclusion, coherent projections and external log pairing; two-fibre period and bulk obstruction retained. Global categorical input remains missing.',
     'discrete-lie':'Isolated actual-domain cluster response through internal crossing; no ambient extension or building-map producer.',
     'condensed-perfectoid':'No new unbounded realization-compatible comparison producer; preserve Theory271 scoped all-solid products/countable-tower results. Compact no-change receipt.'}
    for c in clients:
        c['baseline_typed_trigger_outcome']=c.get('typed_trigger_outcome')
        c.update(blind_result='two fresh blind packets cover four clients; conditioned geometry source role plus separate fresh comparison/corpus reader',
          conditioned_deep_attack=c['client_id'] in ('classical-hodge','categorical-kahler'),
          delta=delta[c['client_id']],residual_after=delta[c['client_id']],
          receiver_residual_after='All broad hard gates remain open.',hard_gate_status='unchanged-open',
          frontier_evidence=[pin('theory325-main-integration.md')],typed_trigger_outcome=delta[c['client_id']])
    install('theory325-conditioned-halo.json',json_data({'schema':'Theory325ConditionedHalo-v1',
      'clients':clients,'parent':pin(parent),'blind':pin('theory325-blind-halo.json'),'corpus':pin('theory325-corpus.json'),
      'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    manifest=deepcopy(read('halo-deltas/theory324/manifest.json'))
    manifest.pop('previous_manifest',None)
    manifest.update(schema='Theory325HaloManifest-v1',parent_manifest=pin('halo-deltas/theory324/manifest.json'),
      active_parent_receipt=pin(parent),conditioned_receipt=pin('theory325-conditioned-halo.json'),
      packets=[pin('theory325-blind-halo.json'),pin('theory325-corpus.json')])
    install('halo-deltas/theory325/manifest.json',json_data(manifest))
    probes=read('theory325-native-probes.json');rows=[]
    parents={e['example_prefix']:f't325-result-{i}' for i,e in enumerate(probes['events'])}
    for kind,key in [('result','events'),('hostile','hostile_events')]:
        for i,e in enumerate(probes[key]):
            rows.append({'id':f't325-{kind}-{i}','origin_family':e['origin_family'],
              'question_pre_proof':False,'execution_post_proof':True,'question':e['question'],
              'proposal':e['proposal'],'probe':e['probe'],'feedback':e['feedback'],
              'source':pin('theory325-native-probes.json'),'automatic_promotions':0})
            if 'feedback_parent' in e:
                rows[-1].update(feedback_parent=e['feedback_parent'],parent_episode_id=parents[e['feedback_parent']])
    for f in read('theory325-sketch-feedback.json')['families']:
        assert f['total_recursive_calls']<=64
        rows.append({'id':'t325-sketch-'+f['family'],'origin_family':f['origin_family'],
          'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
          'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probes'],
          'feedback':f['feedback'],'first_origin':f['first_origin'],'coefficient_profile':f['coefficient_profile'],'record_binding':False,
          'source':pin('theory325-sketch-feedback.json'),'automatic_promotions':0})
    install('theory325-trajectories.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in rows))
    install('theory325-policy.json',json_data({'schema':'Theory325Policy-v1','source':pin('theory325-policy.md'),
      'trajectories':pin('theory325-trajectories.jsonl'),'raw_episodes':len(rows),
      'origin_family_count':len({r['origin_family'] for r in rows}),
      'temporal_learned_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
      'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
      'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
      'hostile_classes':{'unknown_field':4,'coefficient_mismatch':4,'budget_stop':1},'preserved_feedback_parent_count':1,
      'sketch_conditional_completions':4,'universal_positive_answers':False,
      'source_review':pin('theory325-source-adjudication.json'),'prospective_questions':pin('theory325-search-questions.json'),
      'leakage_audit':'semantic deck pre-proof; concrete new ASTs post-proof; four grouped mathematical origins; no trained model',
      'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
      'weights_written':False,'readiness':'closed','automatic_promotions':0}))
    config=read('search-current.json');assert config['backend']=='theory325_live_search_current'
    install('theory325-current-config.json',json_data(config))
    install('theory325-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    spec=read('theory325-publication-spec.json');contracts=[]
    for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
        comp=next(c for c in spec['components'] if c[0]==slug)
        contracts.append({'id':'T325-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
          'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
          'authority':'reviewed literal implementation' if i<4 else 'guarded written mathematical contract; not executable',
          'default_record_binding':False,'automatic_promotions':0})
    install('theory325-mechanism-contracts.json',json_data({'schema':'Theory325PortableMechanisms',
      'contracts':contracts,'native_feedback':pin('theory325-native-probes.json'),
      'sketch_feedback':pin('theory325-sketch-feedback.json'),
      'first_origin':'manual, blind-independent and source-conditioned mathematics','automatic_promotions':0}))
    print('PASS recurrent records',len(rows),'episodes',len(contracts),'mechanism contracts')

if __name__=='__main__':build()

