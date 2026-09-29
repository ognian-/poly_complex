"""Recurring lanes, proof-origin trajectories, mechanism contracts and snapshots."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    parent='theory321-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
    delta={
     'classical-hodge':'Actual nondivisor quadric primitive and closed K3 higher cycle on changed receivers. No octic correspondence; numeric regulator nonvanishing not certified; universal cycle producer remains missing.',
     'categorical-kahler':'Relative cone/corner repair retains flux, shifted filtration and eight bulk periods. No full rational W/F/DB or named conjecture input.',
     'discrete-lie':'Actual nonharmonic singular channel and unequal-length harmonic spectrum. No ambient-extension or building-map producer.',
     'condensed-perfectoid':'No unbounded realization-compatible comparison producer. Compact no-change receipt.'}
    for c in clients:
        c['baseline_typed_trigger_outcome']=c.get('typed_trigger_outcome')
        c.update(blind_result='two fresh blind packets cover four clients; post-blind source role reused an agent after thread limit, explicitly disclosed',
          conditioned_deep_attack=c['client_id'] in ('classical-hodge','categorical-kahler'),
          delta=delta[c['client_id']],residual_after=delta[c['client_id']],
          receiver_residual_after='All broad hard gates remain open.',hard_gate_status='unchanged-open',
          frontier_evidence=[pin('theory322-main-integration.md')],typed_trigger_outcome=delta[c['client_id']])
    install('theory322-conditioned-halo.json',json_data({'schema':'Theory322ConditionedHalo-v1',
      'clients':clients,'parent':pin(parent),'blind':pin('theory322-blind-halo.json'),'corpus':pin('theory322-corpus.json'),
      'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    manifest=deepcopy(read('halo-deltas/theory321/manifest.json'))
    manifest.pop('previous_manifest',None)
    manifest.update(schema='Theory322HaloManifest-v1',parent_manifest=pin('halo-deltas/theory321/manifest.json'),
      active_parent_receipt=pin(parent),conditioned_receipt=pin('theory322-conditioned-halo.json'),
      packets=[pin('theory322-blind-halo.json'),pin('theory322-corpus.json')])
    install('halo-deltas/theory322/manifest.json',json_data(manifest))
    probes=read('theory322-native-probes.json');rows=[]
    for kind,key in [('result','events'),('hostile','hostile_events')]:
        for i,e in enumerate(probes[key]):
            rows.append({'id':f't322-{kind}-{i}','origin_family':e['origin_family'],
              'question_pre_proof':False,'execution_post_proof':True,'question':e['question'],
              'proposal':e['proposal'],'probe':e['probe'],'feedback':e['feedback'],
              'source':pin('theory322-native-probes.json'),'automatic_promotions':0})
    for f in read('theory322-sketch-feedback.json')['families']:
        assert f['total_recursive_calls']<=64
        rows.append({'id':'t322-sketch-'+f['family'],'origin_family':f['origin_family'],
          'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
          'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probes'],
          'feedback':f['feedback'],'first_origin':f['first_origin'],
          'source':pin('theory322-sketch-feedback.json'),'automatic_promotions':0})
    install('theory322-trajectories.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in rows))
    install('theory322-policy.json',json_data({'schema':'Theory322Policy-v1','source':pin('theory322-policy.md'),
      'trajectories':pin('theory322-trajectories.jsonl'),'raw_episodes':len(rows),
      'origin_family_count':len({r['origin_family'] for r in rows}),
      'temporal_learned_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
      'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
      'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
      'sketch_conditional_completions':4,'universal_positive_answers':False,
      'source_review':pin('theory322-source-adjudication.json'),'prospective_questions':pin('theory322-search-questions.json'),
      'leakage_audit':'semantic deck pre-proof; concrete new ASTs post-proof; four grouped mathematical origins; no trained model',
      'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
      'weights_written':False,'readiness':'closed','automatic_promotions':0}))
    config=read('search-current.json');assert config['backend']=='theory322_live_search_current'
    install('theory322-current-config-v1.json',json_data(config))
    install('theory322-search-manual-snapshot-v1.md',(ROOT/'search-manual.md').read_bytes())
    spec=read('theory322-publication-spec.json');contracts=[]
    for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
        comp=next(c for c in spec['components'] if c[0]==slug)
        contracts.append({'id':'T321-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
          'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
          'authority':'reviewed literal implementation' if i<4 else 'guarded written mathematical contract; not executable',
          'default_record_binding':False,'automatic_promotions':0})
    install('theory322-mechanism-contracts.json',json_data({'schema':'Theory322PortableMechanisms-v1',
      'contracts':contracts,'native_feedback':pin('theory322-native-probes.json'),
      'sketch_feedback':pin('theory322-sketch-feedback.json'),
      'first_origin':'manual, blind-independent and source-conditioned mathematics','automatic_promotions':0}))
    print('PASS recurrent records',len(rows),'episodes',len(contracts),'mechanism contracts')

if __name__=='__main__':build()

