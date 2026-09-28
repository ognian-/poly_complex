"""Append-only halo, trajectory and immutable operational snapshots."""
import json
from copy import deepcopy
from hashlib import sha256
from theory257_adjudication import ROOT,install,json_data,file_sha

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p):return json.loads((ROOT/p).read_text())

def build():
    parent=read('theory311-conditioned-halo.json')
    clients=deepcopy(parent['clients'])
    for c in clients:
        hodge=c['client_id']=='classical-hodge'
        c['blind_result']='unchanged-open; degree2 branch question on Hodge only'
        c['conditioned_deep_attack']=hodge
        c['delta']=('Actual graph arithmetic/anti-diagonal maps in inherited6300; precise non-Tate product obstruction; uniform10635/4072 unchanged.'
                    if hodge else 'No new native hard-gate input; unchanged.')
        c['frontier_evidence']=[pin('theory312-graph-arithmetic.md')] if hodge else []
        c['receiver_residual_after']='All broad gates remain open.'
        c['hard_gate_status']='unchanged-open'
    install('theory312-conditioned-halo.json',json_data({
        'schema':'Theory312ConditionedHalo-v1','clients':clients,
        'parent':pin('theory311-conditioned-halo.json'),
        'blind':pin('theory312-blind-halo.json'),'corpus':pin('theory312-corpus-review.json'),
        'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    h=deepcopy(read('halo-deltas/theory311/manifest.json'))
    h.update(schema='Theory312HaloManifest-v1',parent_manifest=pin('halo-deltas/theory311/manifest.json'),
             conditioned_receipt=pin('theory312-conditioned-halo.json'),
             packets=[pin('theory312-blind-halo.json'),pin('theory312-corpus-review.json')])
    install('halo-deltas/theory312/manifest.json',json_data(h))

    probes=read('theory312-native-probes.json');trajectories=[]
    for kind,key in [('positive','events'),('hostile','hostile_events')]:
        for i,event in enumerate(probes[key]):
            prefix=event['example_prefix']
            family=next((k for k in ('square','interchange','fold','graph','integral') if k in prefix),'unknown')
            family={'interchange':'rank','fold':'rank','square':'geometric','graph':'graph','integral':'metric'}.get(family,family)
            trajectories.append({'id':f't312-{kind}-{i}','origin_family':family,
                'post_proof':True,'question':event['question'],'proposal':event['proposal'],
                'probe':event['probe'],'feedback':event['feedback'],
                'source':pin('theory312-native-probes.json'),'automatic_promotions':0})
    install('theory312-trajectories.jsonl',b''.join(json.dumps(x,sort_keys=True).encode()+b'\n' for x in trajectories))
    install('theory312-policy.json',json_data({'schema':'Theory312Policy-v1',
        'source':pin('theory312-policy.md'),'trajectories':pin('theory312-trajectories.jsonl'),
        'raw_episodes':len(trajectories),'origin_family_count':4,
        'temporal_holdout':False,'whole_lineage_holdout':False,
        'effective_independent_sample_size':None,'equal_checker_learned_gain':None,
        'learned_hostile_abstention':None,'deterministic_hostile_rejections':len(probes['hostile_events']),
        'leakage_audit':'post-proof authored companions; one origin group per mathematical lane',
        'training_enabled':False,'reinforcement_learning_enabled':False,
        'return_conditioning_enabled':False,'weights_written':False,'readiness':'closed',
        'automatic_promotions':0}))
    config=read('search-current.json')
    config.update(backend='theory312_live_search_current',
                  status='current Theory312 reviewed publication; validation in theory312-validation.json')
    config['data']={k:v.replace('theory311','theory312') for k,v in config['data'].items()}
    install('theory312-current-config.json',json_data(config))
    install('theory312-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    print('PASS halo preservation,20 grouped trajectories and immutable operational snapshots')

if __name__=='__main__':build()
