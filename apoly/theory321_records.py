"""Recurring lanes, proof-origin trajectories, mechanism contracts and snapshots."""
import json
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    install('theory321-blind-halo.json',json_data({'schema':'Theory321BlindHalo-v1',
      'baseline':pin('theory321-baseline.json'),
      'strict_rdic_clients_packet':pin('theory321-blind-rdic.md'),
      'independent_strict_geometry':pin('theory321-blind-geometry.md'),
      'blind_boundary':'two fresh strict blind packets frozen before conditioning; planning a846255b6; third fresh source agent after both blind freezes',
      'standing_clients':['classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'],
      'automatic_promotions':0}))
    install('theory321-corpus.json',json_data({'schema':'Theory321Corpus-v1','scope':pin('theory321-corpus.md'),
      'packets':[pin(p) for p in ('theory321-corpus-hodge.json','theory321-rdic.md','theory321-rdic.json','theory321-fold.md')],
      'mirror_read_only':True,'mirror_downloads':0,'orthogonal_reopening':'actual higher Kummer input, but decomposable DB-zero products remain blind; CM divisor ring is complete','automatic_promotions':0}))
    parent='theory320-conditioned-halo-v2.json';clients=deepcopy(read(parent)['clients'])
    delta={
     'classical-hodge':'Actual CM surfaces span36 rational H22 classes; Gaussian Chow and higher Kummer transport retain the old native octic plane. Actual t4 flat closure; general nondivisor producer remains missing.',
     'categorical-kahler':'Actual smooth type-filtered eight-period cube, explicit gauge comparisons and support/filtration obstruction. No full rational W/F/DB or named conjecture input.',
     'discrete-lie':'Actual trace-relation classification and selfadjoint harmonic spectrum supply prerequisites only; no ambient-extension or building-map producer.',
     'condensed-perfectoid':'No unbounded realization-compatible comparison producer. Compact no-change receipt.'}
    for c in clients:
        c['baseline_typed_trigger_outcome']=c.get('typed_trigger_outcome')
        c.update(blind_result='two fresh strict packets before conditioning; separate post-blind source reader',
          conditioned_deep_attack=c['client_id'] in ('classical-hodge','categorical-kahler'),
          delta=delta[c['client_id']],residual_after=delta[c['client_id']],
          receiver_residual_after='All broad hard gates remain open.',hard_gate_status='unchanged-open',
          frontier_evidence=[pin('theory321-main-integration.md')],typed_trigger_outcome=delta[c['client_id']])
    install('theory321-conditioned-halo.json',json_data({'schema':'Theory321ConditionedHalo-v1',
      'clients':clients,'parent':pin(parent),'blind':pin('theory321-blind-halo.json'),'corpus':pin('theory321-corpus.json'),
      'all_fifteen_hard_gates_remain_open':True,'automatic_promotions':0}))
    manifest=deepcopy(read('halo-deltas/theory320/manifest-v2.json'))
    manifest.pop('previous_manifest',None)
    manifest.update(schema='Theory321HaloManifest-v1',parent_manifest=pin('halo-deltas/theory320/manifest-v2.json'),
      active_parent_receipt=pin(parent),conditioned_receipt=pin('theory321-conditioned-halo.json'),
      packets=[pin('theory321-blind-halo.json'),pin('theory321-corpus.json')])
    install('halo-deltas/theory321/manifest.json',json_data(manifest))
    probes=read('theory321-native-probes.json');rows=[]
    for kind,key in [('result','events'),('hostile','hostile_events')]:
        for i,e in enumerate(probes[key]):
            rows.append({'id':f't321-{kind}-{i}','origin_family':e['origin_family'],
              'question_pre_proof':False,'execution_post_proof':True,'question':e['question'],
              'proposal':e['proposal'],'probe':e['probe'],'feedback':e['feedback'],
              'source':pin('theory321-native-probes.json'),'automatic_promotions':0})
    for f in read('theory321-sketch-feedback.json')['families']:
        assert f['total_recursive_calls']<=64
        rows.append({'id':'t321-sketch-'+f['family'],'origin_family':f['origin_family'],
          'question_pre_proof':True,'concrete_AST_pre_proof':False,'execution_post_proof':True,
          'question':f['frozen_question'],'proposal':f['after'],'probe':f['exact_probes'],
          'feedback':f['feedback'],'first_origin':f['first_origin'],
          'source':pin('theory321-sketch-feedback.json'),'automatic_promotions':0})
    install('theory321-trajectories.jsonl',b''.join(json.dumps(r,sort_keys=True).encode()+b'\n' for r in rows))
    install('theory321-policy.json',json_data({'schema':'Theory321Policy-v1','source':pin('theory321-policy.md'),
      'trajectories':pin('theory321-trajectories.jsonl'),'raw_episodes':len(rows),
      'origin_family_count':len({r['origin_family'] for r in rows}),
      'temporal_learned_holdout':False,'whole_lineage_holdout':False,'effective_independent_sample_size':None,
      'equal_checker_learned_gain':None,'learned_hostile_abstention':None,
      'deterministic_hostile_or_budget_rejections':len(probes['hostile_events']),
      'sketch_conditional_completions':6,'universal_positive_answers':False,
      'source_review':pin('theory321-source-adjudication.json'),'prospective_questions':pin('theory321-search-questions.json'),
      'leakage_audit':'semantic deck pre-proof; concrete new ASTs post-proof; six grouped mathematical origins; no trained model',
      'training_enabled':False,'reinforcement_learning_enabled':False,'return_conditioning_enabled':False,
      'weights_written':False,'readiness':'closed','automatic_promotions':0}))
    config=read('search-current.json');assert config['backend']=='theory321_live_search_current'
    install('theory321-current-config-v1.json',json_data(config))
    install('theory321-search-manual-snapshot-v1.md',(ROOT/'search-manual.md').read_bytes())
    spec=read('theory321-publication-spec-v2.json');contracts=[]
    for i,(name,ins,out,slug,guards) in enumerate(spec['schemas']):
        comp=next(c for c in spec['components'] if c[0]==slug)
        contracts.append({'id':'T321-mechanism-'+name,'inputs':ins,'output':out,'premises':guards,
          'source':pin(comp[2]),'residual_or_nonclaim':comp[5],
          'authority':'reviewed literal implementation' if i<6 else 'guarded written mathematical contract; not executable',
          'default_record_binding':False,'automatic_promotions':0})
    install('theory321-mechanism-contracts.json',json_data({'schema':'Theory321PortableMechanisms-v1',
      'contracts':contracts,'native_feedback':pin('theory321-native-probes.json'),
      'sketch_feedback':pin('theory321-sketch-feedback.json'),
      'first_origin':'manual, blind-independent and source-conditioned mathematics','automatic_promotions':0}))
    print('PASS recurrent records',len(rows),'episodes',len(contracts),'mechanism contracts')

if __name__=='__main__':build()
