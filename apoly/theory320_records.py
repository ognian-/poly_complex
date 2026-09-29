"""Recurring lanes, proof-origin trajectories, mechanism contracts and snapshots."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    install('theory320-blind-halo.json',json_data({'schema':'Theory320BlindHalo-v1',
      'baseline':pin('theory320-baseline.json'),
      'strict_four_client_packet':pin('theory320-blind-rdic.md'),
      'independent_strict_geometry':pin('theory320-blind-geometry.md'),
      'blind_boundary':'two fresh strict blind packets frozen before conditioning; planning075f7647b; third fresh source agent after blind freeze',
      'standing_clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
      'automatic_promotions':0}))
    install('theory320-corpus.json',json_data({'schema':'Theory320Corpus-v1','scope':pin('theory320-corpus.md'),
      'packets':[pin(p) for p in ('theory320-corpus-hodge.md','theory320-corpus-hodge.json','theory320-rdic.md','theory320-rdic.json')],
      'mirror_read_only':True,'mirror_downloads':0,'orthogonal_reopening':'Deligne-zero input remains AJ-zero after products or algebraic correspondences; higher/relative data required','automatic_promotions':0}))
    parent='theory319-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
    delta={
     'classical-hodge':'Three native rational-Chow channel residuals vanish; actual decomposable flat cycle calibration. Same native class plane and broad production gaps.',
     'categorical-kahler':'Actual weighted correction cube and relative complex F-filtered homotopy. Full rational W/F/DB and conjecture inputs remain open.',
     'discrete-lie':'Closed regular/singular RDIC transmission is a reusable prerequisite; no new ambient-extension or boundary-map producer.',
     'condensed-perfectoid':'No unbounded realization-compatible comparison producer. Compact no-change receipt.'}
    for c in clients:
        c.update(blind_result='two fresh strict packets before conditioning; separate post-blind source reader',
          conditioned_deep_attack=c['client_id'] in ('classical-hodge','categorical-kahler'),
          delta=delta[c['client_id']],residual_after=delta[c['client_id']],
          receiver_residual_after='All broad hard gates remain open.',hard_gate_status='unchanged-open',
          frontier_evidence=[pin('theory320-main-integration.md')])
    install('theory320-conditioned-halo.json',json_data({'schema':'Theory320ConditionedHalo-v1',
      'clients':clients,'parent':pin(parent),'blind':pin('theory320-blind-halo.json'),'corpus':pin('theory320-corpus.json'),
      'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    manifest=deepcopy(read('halo-deltas/theory319/manifest.json'))
    manifest.update(schema='Theory320HaloManifest-v1',parent_manifest=pin('halo-deltas/theory319/manifest.json'),
      active_parent_receipt=pin(parent),conditioned_receipt=pin('theory320-conditioned-halo.json'),
      packets=[pin('theory320-blind-halo.json'),pin('theory320-corpus.json')])
    install('halo-deltas/theory320/manifest.json',json_data(manifest))
    probes=read('theory320-native-probes.json');rows=[]
    for kind,key in [('result','events'),('hostile','hostile_events')]:
        for i,e in enumerate(probes[key]):
            rows.append({'id':f't320-{kind}-{i}','origin_family':e['origin_family'],
              'question_pre_proof':False,'execution_post_proof':True,'question':e['question'],
              'proposal':e['proposal'],'probe':e['probe'],'feedback':e['feedback'],
              'source':pin('theory320-native-probes.json'),'automatic_promotions':0})
    for f in read('theory320-sketch-feedback.json')['families']:
        assert f['total_recursive_calls']<=64
        rows.append({'id':'t320-sketch-'+f['family'],'origin_family':f['origin_family'],
          'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
          'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probes'],
          'feedback':f['feedback'],'first_origin':f['first_origin'],
          'source':pin('theory320-sketch-feedback.json'),'automatic_promotions':0})
    install('theory320-trajectories.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in rows))
    install('theory320-policy.json',json_data({'schema':'Theory320Policy-v1','source':pin('theory320-policy.md'),
      'trajectories':pin('theory320-trajectories.jsonl'),'raw_episodes':len(rows),
      'origin_family_count':len({r['origin_family'] for r in rows}),
      'temporal_learned_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
      'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
      'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
      'sketch_conditional_completions':6,'universal_positive_answers':False,
      'source_review':pin('theory320-source-adjudication.json'),'prospective_questions':pin('theory320-search-questions.json'),
      'leakage_audit':'semantic deck pre-proof; concrete new ASTs post-proof; six grouped mathematical origins; no trained model',
      'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
      'weights_written':False,'readiness':'closed','automatic_promotions':0}))
    config=read('search-current.json');assert config['backend']=='theory320_live_search_current'
    install('theory320-current-config-v1.json',json_data(config))
    install('theory320-search-manual-snapshot-v1.md',(ROOT/'search-manual.md').read_bytes())
    spec=read('theory320-publication-spec.json');contracts=[]
    for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
        comp=next(c for c in spec['components'] if c[0]==slug)
        contracts.append({'id':'T320-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
          'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
          'authority':'reviewed literal implementation' if i<6 else 'guarded written mathematical contract; not executable',
          'default_record_binding':False,'automatic_promotions':0})
    install('theory320-mechanism-contracts.json',json_data({'schema':'Theory320PortableMechanisms-v1',
      'contracts':contracts,'native_feedback':pin('theory320-native-probes.json'),
      'sketch_feedback':pin('theory320-sketch-feedback.json'),
      'first_origin':'manual, blind-independent and source-conditioned mathematics','automatic_promotions':0}))
    print('PASS recurrent records',len(rows),'episodes',len(contracts),'mechanism contracts')

if __name__=='__main__':build()
