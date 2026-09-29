"""Recurring lanes, proof-origin trajectories, mechanism contracts and snapshots."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    install('theory318-blind-halo.json',json_data({'schema':'Theory318BlindHalo-v1',
      'baseline':pin('theory318-baseline.json'),
      'strict_four_client_packet':pin('theory318-blind-rdic.md'),
      'independent_strict_geometry':pin('theory318-blind-geometry.md'),
      'exposed_packet':pin('theory318-blind-halo.md'),
      'blind_boundary':'frozen in f645ff848 before source release; exposed halo packet excluded from strict count',
      'standing_clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
      'automatic_promotions':0}))
    sourcepaths=['../poly-assist/sources/arxiv/2609.22077v1/source/paperThomson__2_.tex',
      '../poly-assist/sources/arxiv/1907.01699v2/source/20190509.tex',
      '../poly-assist/sources/arxiv/2609.21034/source/DB-Massey.tex']
    install('theory318-corpus.json',json_data({'schema':'Theory318Corpus-v1','scope':pin('theory318-corpus.md'),
      'packets':[pin(p) for p in ('theory318-corpus-metric.md','theory318-corpus-metric.json',
        'theory318-corpus-transfer.md','theory318-corpus-transfer.json','theory318-geometry.md','theory318-geometry.json')],
      'source_pins':[pin(p) for p in sourcepaths],'mirror_read_only':True,'mirror_downloads':0,
      'orthogonal_reopening':'comparison twisting and changed absolute/relative primitive receiver',
      'automatic_promotions':0}))
    parent='theory317-conditioned-halo.json';clients=deepcopy(read(parent)['clients'])
    delta={
     'classical-hodge':'Actual signed channel permutation below B(c), B-defined pointed correspondence and exact nonzero class-field obstruction; arbitrary Hodge production unchanged.',
     'categorical-kahler':'Supported nonproduct integral caps and boundary flux; complete coefficient A-infinity projection and geometric unfiltered homotopy; full W/F/C-infinity/DB comparison still absent.',
     'discrete-lie':'New actual module cohomology and trace spectral diagnostics are adjacent only; no new native boundary map or ambient extension producer.',
     'condensed-perfectoid':'No new unbounded realization-compatible comparison producer; support/limit gates unchanged.'}
    for c in clients:
        c.update(blind_result='fresh strict four-client packet; separate exposed packet not counted as blind',
          conditioned_deep_attack=c['client_id'] in ('classical-hodge','categorical-kahler'),
          delta=delta[c['client_id']],residual_after=delta[c['client_id']],
          receiver_residual_after='All broad hard gates remain open.',hard_gate_status='unchanged-open',
          frontier_evidence=[pin('theory318-main-integration.md')])
    install('theory318-conditioned-halo.json',json_data({'schema':'Theory318ConditionedHalo-v1',
      'clients':clients,'parent':pin(parent),'blind':pin('theory318-blind-halo.json'),'corpus':pin('theory318-corpus.json'),
      'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    manifest=deepcopy(read('halo-deltas/theory317/manifest.json'))
    manifest.update(schema='Theory318HaloManifest-v1',parent_manifest=pin('halo-deltas/theory317/manifest.json'),
      active_parent_receipt=pin(parent),conditioned_receipt=pin('theory318-conditioned-halo.json'),
      packets=[pin('theory318-blind-halo.json'),pin('theory318-corpus.json')])
    install('halo-deltas/theory318/manifest.json',json_data(manifest))
    probes=read('theory318-native-probes.json');rows=[]
    for kind,key in [('result','events'),('hostile','hostile_events')]:
        for i,e in enumerate(probes[key]):
            rows.append({'id':f't318-{kind}-{i}','origin_family':e['origin_family'],
              'question_pre_proof':False,'execution_post_proof':True,'question':e['question'],
              'proposal':e['proposal'],'probe':e['probe'],'feedback':e['feedback'],
              'source':pin('theory318-native-probes.json'),'automatic_promotions':0})
    groups={'module-filling':'rdic','metric-repair':'ruler','primitive-glue':'overlap','two-boundary-minimum':'metric'}
    for f in read('theory318-sketch-feedback.json')['families']:
        assert f['total_recursive_calls']<=64
        rows.append({'id':'t318-sketch-'+f['family'],'origin_family':groups[f['family']],
          'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
          'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probes'],
          'feedback':f['feedback'],'first_origin':f['first_origin'],
          'source':pin('theory318-sketch-feedback.json'),'automatic_promotions':0})
    install('theory318-trajectories.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in rows))
    install('theory318-policy.json',json_data({'schema':'Theory318Policy-v1','source':pin('theory318-policy.md'),
      'trajectories':pin('theory318-trajectories.jsonl'),'raw_episodes':len(rows),
      'origin_family_count':len({r['origin_family'] for r in rows}),
      'temporal_learned_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
      'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
      'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
      'sketch_conditional_completions':4,'universal_positive_answers':False,
      'source_review':pin('theory318-source-adjudication.json'),'prospective_questions':pin('theory318-search-questions.json'),
      'leakage_audit':'semantic deck pre-proof; concrete new ASTs post-proof; eight grouped mathematical origins; no trained model',
      'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
      'weights_written':False,'readiness':'closed','automatic_promotions':0}))
    config=read('search-current.json');assert config['backend']=='theory318_live_search_current'
    install('theory318-current-config.json',json_data(config))
    install('theory318-search-manual-snapshot-v1.md',(ROOT/'search-manual.md').read_bytes())
    spec=read('theory318-publication-spec.json');contracts=[]
    for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
        comp=next(c for c in spec['components'] if c[0]==slug)
        contracts.append({'id':'T318-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
          'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
          'authority':'reviewed literal implementation' if i<8 else 'guarded written mathematical contract; not executable',
          'default_record_binding':False,'automatic_promotions':0})
    install('theory318-mechanism-contracts.json',json_data({'schema':'Theory318PortableMechanisms-v1',
      'contracts':contracts,'native_feedback':pin('theory318-native-probes.json'),
      'sketch_feedback':pin('theory318-sketch-feedback.json'),
      'first_origin':'manual, blind-independent and source-conditioned mathematics','automatic_promotions':0}))
    print('PASS recurrent records',len(rows),'episodes',len(contracts),'mechanism contracts')

if __name__=='__main__':build()
