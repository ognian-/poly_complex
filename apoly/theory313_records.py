"""Append-only recurring lanes and current configuration snapshot."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p):return json.loads((ROOT/p).read_text())

def build():
    clients=deepcopy(read('theory312-conditioned-halo.json')['clients'])
    for c in clients:
        hodge=c['client_id']=='classical-hodge'
        delta=('Two actual special non-Tate cycles span a rank2 Hodge space in the rank8 N2222 receiver; separate CM-zero32 Tate basis; uniform10635/4072 unchanged.' if hodge else 'No new native input reaches the standing hard obligations; unchanged.')
        c.update(blind_result='four-client frozen sentinel; CM-zero graph reopening only',
                 conditioned_deep_attack=hodge,delta=delta,residual_after=delta,
                 receiver_residual_after='All broad hard gates remain open.',
                 hard_gate_status='unchanged-open',
                 frontier_evidence=[pin('theory313-hodge.md'),pin('theory313-CM-zero.md')] if hodge else [])
    install('theory313-conditioned-halo.json',json_data({
      'schema':'Theory313ConditionedHalo-v1','clients':clients,
      'parent':pin('theory312-conditioned-halo.json'),'blind':pin('theory313-blind-halo.json'),
      'corpus':pin('theory313-corpus-review.json'),
      'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    h=deepcopy(read('halo-deltas/theory312/manifest.json'))
    h.update(schema='Theory313HaloManifest-v1',parent_manifest=pin('halo-deltas/theory312/manifest.json'),
             conditioned_receipt=pin('theory313-conditioned-halo.json'),
             packets=[pin('theory313-blind-halo.json'),pin('theory313-corpus-review.json')])
    install('halo-deltas/theory313/manifest.json',json_data(h))
    probes=read('theory313-native-probes.json');rows=[]
    for kind,key in [('positive','events'),('hostile','hostile_events')]:
        for i,event in enumerate(probes[key]):
            prefix=event['example_prefix']
            family=next(k for k in ('nontate','hom','spectral','thom') if k in prefix)
            rows.append({'id':f't313-{kind}-{i}','origin_family':family,
                         'post_proof':not bool(event.get('question_pin')),
                         'question':event['question'],'proposal':event['proposal'],
                         'probe':event['probe'],'feedback':event['feedback'],
                         'source':pin('theory313-native-probes.json'),'automatic_promotions':0})
    install('theory313-trajectories.jsonl',b''.join(json.dumps(x,sort_keys=True).encode()+b'\n' for x in rows))
    install('theory313-policy.json',json_data({
      'schema':'Theory313Policy-v1','source':pin('theory313-policy.md'),
      'trajectories':pin('theory313-trajectories.jsonl'),'raw_episodes':len(rows),
      'origin_family_count':len({r['origin_family'] for r in rows}),
      'temporal_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
      'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
      'deterministic_hostile_rejections':len(probes['hostile_events']),
      'prospective_constructor_question':pin('theory313-prospective-question.json'),
      'leakage_audit':'one frozen pre-implementation cap goal; human supplied new rule, not held-out learned discovery; other companions post-proof',
      'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
      'weights_written':False,'readiness':'closed','automatic_promotions':0}))
    config=read('search-current.json')
    config.update(backend='theory313_live_search_current',
                  status='current Theory313 reviewed publication; validation in theory313-validation.json')
    config['data']={k:v.replace('theory312','theory313') for k,v in config['data'].items()}
    install('theory313-current-config.json',json_data(config))
    install('theory313-search-manual-snapshot-v2.md',(ROOT/'search-manual.md').read_bytes())
    print('PASS four-client halo, grouped trajectories and operational snapshots')

if __name__=='__main__':build()
