"""Recurring lanes, proof-origin trajectories, mechanism contracts and snapshots."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    install('theory319-blind-halo.json',json_data({'schema':'Theory319BlindHalo-v1',
      'baseline':pin('theory319-baseline.json'),
      'strict_four_client_packet':pin('theory319-blind-rdic.md'),
      'independent_strict_geometry':pin('theory319-blind-geometry.md'),
      'blind_boundary':'fresh packets frozen before source release; planning commit4d7dd6b13; reused source specialist is not a fresh blind trial',
      'standing_clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
      'automatic_promotions':0}))
    sourcepaths=['../poly-assist/sources/arxiv/2609.22077v1/source/paperThomson__2_.tex',
      '../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex',
      '../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex']
    install('theory319-corpus.json',json_data({'schema':'Theory319Corpus-v1','scope':pin('theory319-corpus.md'),
      'packets':[pin(p) for p in ('theory319-corpus-hk.md','theory319-corpus-hk.json','theory319-geometry.md','theory319-geometry.json')],
      'source_pins':[pin(p) for p in sourcepaths],'mirror_read_only':True,'mirror_downloads':0,
      'orthogonal_reopening':'ordinary Abel-Jacobi is blind to codimension-two Chow residual on the actual octic because H3=0',
      'automatic_promotions':0}))
    parent='theory318-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
    delta={
     'classical-hodge':'Actual changed degree-two isogeny and four-channel Chow expansion; conditional source-family Chern representative; same native plane and broad production gaps.',
     'categorical-kahler':'Integral triple supported cube, C-infinity coefficient projection and complex F-filtered homotopy; actual bundle obstructions. Full rational W/F/DB and conjecture inputs remain open.',
     'discrete-lie':'New actual module cohomology and trace spectral diagnostics are adjacent only; no new native boundary map or ambient extension producer.',
     'condensed-perfectoid':'No new unbounded realization-compatible comparison producer; support/limit gates unchanged.'}
    for c in clients:
        c.update(blind_result='two fresh strict packets before conditioning; reused source reader not counted as blind',
          conditioned_deep_attack=c['client_id'] in ('classical-hodge','categorical-kahler'),
          delta=delta[c['client_id']],residual_after=delta[c['client_id']],
          receiver_residual_after='All broad hard gates remain open.',hard_gate_status='unchanged-open',
          frontier_evidence=[pin('theory319-main-integration.md')])
    install('theory319-conditioned-halo.json',json_data({'schema':'Theory319ConditionedHalo-v1',
      'clients':clients,'parent':pin(parent),'blind':pin('theory319-blind-halo.json'),'corpus':pin('theory319-corpus.json'),
      'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    manifest=deepcopy(read('halo-deltas/theory318/manifest.json'))
    manifest.update(schema='Theory319HaloManifest-v1',parent_manifest=pin('halo-deltas/theory318/manifest.json'),
      active_parent_receipt=pin(parent),conditioned_receipt=pin('theory319-conditioned-halo.json'),
      packets=[pin('theory319-blind-halo.json'),pin('theory319-corpus.json')])
    install('halo-deltas/theory319/manifest.json',json_data(manifest))
    probes=read('theory319-native-probes.json');rows=[]
    for kind,key in [('result','events'),('hostile','hostile_events')]:
        for i,e in enumerate(probes[key]):
            rows.append({'id':f't319-{kind}-{i}','origin_family':e['origin_family'],
              'question_pre_proof':False,'execution_post_proof':True,'question':e['question'],
              'proposal':e['proposal'],'probe':e['probe'],'feedback':e['feedback'],
              'source':pin('theory319-native-probes.json'),'automatic_promotions':0})
    for f in read('theory319-sketch-feedback.json')['families']:
        assert f['total_recursive_calls']<=64
        rows.append({'id':'t319-sketch-'+f['family'],'origin_family':f['origin_family'],
          'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
          'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probes'],
          'feedback':f['feedback'],'first_origin':f['first_origin'],
          'source':pin('theory319-sketch-feedback.json'),'automatic_promotions':0})
    install('theory319-trajectories.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in rows))
    install('theory319-policy.json',json_data({'schema':'Theory319Policy-v1','source':pin('theory319-policy.md'),
      'trajectories':pin('theory319-trajectories.jsonl'),'raw_episodes':len(rows),
      'origin_family_count':len({r['origin_family'] for r in rows}),
      'temporal_learned_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
      'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
      'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
      'sketch_conditional_completions':6,'universal_positive_answers':False,
      'source_review':pin('theory319-source-adjudication.json'),'prospective_questions':pin('theory319-search-questions.json'),
      'leakage_audit':'semantic deck pre-proof; concrete new ASTs post-proof; eight grouped mathematical origins; no trained model',
      'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
      'weights_written':False,'readiness':'closed','automatic_promotions':0}))
    config=read('search-current.json');assert config['backend']=='theory319_live_search_current'
    install('theory319-current-config-v2.json',json_data(config))
    install('theory319-search-manual-snapshot-v1.md',(ROOT/'search-manual.md').read_bytes())
    spec=read('theory319-publication-spec.json');contracts=[]
    for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
        comp=next(c for c in spec['components'] if c[0]==slug)
        contracts.append({'id':'T319-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
          'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
          'authority':'reviewed literal implementation' if i<8 else 'guarded written mathematical contract; not executable',
          'default_record_binding':False,'automatic_promotions':0})
    install('theory319-mechanism-contracts.json',json_data({'schema':'Theory319PortableMechanisms-v1',
      'contracts':contracts,'native_feedback':pin('theory319-native-probes.json'),
      'sketch_feedback':pin('theory319-sketch-feedback.json'),
      'first_origin':'manual, blind-independent and source-conditioned mathematics','automatic_promotions':0}))
    print('PASS recurrent records',len(rows),'episodes',len(contracts),'mechanism contracts')

if __name__=='__main__':build()
