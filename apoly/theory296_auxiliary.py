"""Append-only recurrent lanes and grouped trajectories; main integration only."""
import json
from copy import deepcopy
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
    parent=read('halo-deltas/theory295/manifest.json');old=read('theory295-conditioned-halo.json')
    changes={
      'classical-hodge':('Marked relative rational cycles; cyclic6 parameter germ; rank6300 Tate receiver; saturated8-span and Chow quotient killed by2.',['relative','integral','work2']),
      'condensed-perfectoid':('Native ordinary I-adic canonical even-unit/odd-log factorization; no solid continuous comparison.',['solid','coherence']),
      'discrete-lie':('Integral cancellation with spectral memory and literal finite/Gamma positive trace; no group binding.',['circulation']),
      'categorical-kahler':('unchanged',[])}
    clients=deepcopy(old['clients'])
    for row in clients:
        cid=row['client_id'];spec=read('benchmark-clients/'+cid+'-v31.json')
        assert row['obligations']==spec['hard_obligations']
        delta,lanes=changes[cid]
        row.update(delta=delta,residual_before=deepcopy(spec['normalized_residuals']),residual_after=delta,
          receiver_residual_after='See each exact receiver residual; all15 standing hard gates remain open.',
          standing_residual_ASTs=deepcopy(spec['normalized_residuals']),standing_residual_after=deepcopy(spec['normalized_residuals']),
          frontier_evidence=[pin('theory296-'+s+'.md') for s in lanes],
          route_change_scope='specified receiver, no broad benchmark completion',
          route_change_class='unchanged' if not lanes else 'proved scoped advance or precise conditional target',
          conditioned_deep_attack=bool(lanes),standing_obligation_ASTs_unchanged=True,hard_gate_status='unchanged-open',
          authority='main-reviewed written proof or explicitly conditional input hole')
        if not lanes:row['unchanged_receipt']={'obligations':digest_value(spec['hard_obligations']),
          'residuals':digest_value(spec['normalized_residuals']),'new_native_matching_output':False}
    halo={'schema':'Theory296ConditionedHalo-v1','parent':pin('theory295-conditioned-halo.json'),
      'baseline':pin('theory296-baseline.json'),'source':pin('theory296-conditioned-halo.md'),
      'prefrontier':pin('theory296-blind-halo.md'),'clients':clients,'fresh_blind_claim':True,
      'corpus':pin('theory296-corpus.json'),'all_fifteen_hard_gates_remain_open':True,
      'hard_obligations_discharged':0,'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'new_scoped_discharge':'relative rational existence and marked integral saturation; broad obligations unchanged',
      'automatic_promotions':0}
    install('theory296-conditioned-halo.json',json_data(halo))
    cards=parent['conditioned_obligation_cards'];assert len(cards)==15 and all(c['status']=='open' for c in cards)
    install('halo-deltas/theory296/manifest.json',json_data({'schema':'Theory296HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory295/manifest.json'),
      'conditioned_receipt':pin('theory296-conditioned-halo.json'),
      'packets':[pin('theory296-blind-halo.json'),pin('theory296-corpus.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    spec=read('theory296-publication-spec.json');trajectories=[]
    for family in ('relative','integral','solid','work2','circulation','coherence'):
        comp=next(c for c in spec['components'] if c[0]==family)
        actions=[name for name,path in spec['works'] if path==comp[2]]
        steps=[]
        for i,action in enumerate(actions):
            state={'receiver':comp[1],'completed_prefix':actions[:i+1],'residual':comp[5],'native_source_binding':False}
            steps.append({'action':action,'state':state,'state_hash':digest_value(state),
              'depends_on':[] if i==0 else [i-1],'checker_calls':None})
        trajectories.append({'family':family,'origin_family':'octic-geometry' if family in ('relative','integral') else family,
          'steps':steps,'proof':pin(comp[2]),'receipt':pin(comp[3]),'curated_after_outcomes':True,
          'historical_execution_log':False,'companion_only':family=='integral','automatic_promotions':0})
    install('theory296-policy.json',json_data({'schema':'Theory296Policy-v1','source':pin('theory296-policy.md'),
      'trajectories':trajectories,'family_records':6,'origin_family_count':5,
      'effective_independent_sample_size':None,'companions_not_independent':True,
      'training_enabled':False,'weights_written':False,'readiness':'closed',
      'temporal_holdout':False,'whole_lineage_holdout':False,'learned_hostile_abstention':None,
      'equal_checker_learned_gain':None,'return_conditioning_enabled':False,'reinforcement_learning_enabled':False,
      'leakage_audit':'post-outcome-curated; group all geometry/receipt companions and hold out verdicts',
      'actual_supplied_probe_events':2,'source_question_count':5,'proof_shape_sketches':4,
      'native_source_bindings':0,'native_probes':pin('theory296-native-probes-v2.json'),
      'source_probes':pin('theory296-source-probes.json'),'sketch':pin('theory296-sketch.json'),
      'automatic_promotions':0}))
    install('theory296-ac.json',json_data({'schema':'Theory296ACDisposition-v1','source':pin('theory296-ac.md'),
      'prior':pin('theory295-ac.json'),'new_native_mechanism':False,'new_panel_run':False,
      'reason':'new integral SDR/formal log tools have no ordinary AC expansion',
      'reopen':'different literal paid native mechanism or predeclared resource/deduplication policy','automatic_promotions':0}))
    print('PASS recurrent lanes and grouped trajectories')
if __name__=='__main__':build()
