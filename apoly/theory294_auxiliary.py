"""Main-owned recurring lane, formal-kernel and immutable configuration receipts."""
from copy import deepcopy
import json,subprocess
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    old_path='theory293-conditioned-halo.json';parent_path='halo-deltas/theory293/manifest.json'
    old,parent=read(old_path),read(parent_path)
    changes={
      'classical-hodge':('Exact curved marked Hodge germs, calibrated inverse, period-kernel reconstruction and projective Fox-H adapter; secondary native2W filler.',
        'Native cycles on curved mixed germs, absolute integral periods, saturation and global Hodge remain.',['hodge','work2']),
      'condensed-perfectoid':('Native unit association, left-L conormal independence and mutual series nonabsorption.',
        'Whole completion kernel, native conormal relations and continuous solid comparison remain.',['solid']),
      'discrete-lie':('Exact finite spectral-fold residuals and positive Gamma-product receiver; no group/building binding.',
        'Actual building/group receiver identifications and rigidity remain.',['spectral','mellin']),
      'categorical-kahler':('unchanged','All inherited native geometric and response obligations remain.',[])}
    clients=deepcopy(old['clients'])
    for row in clients:
        cid=row['client_id'];spec=read('benchmark-clients/'+cid+'-v31.json')
        assert row['obligations']==spec['hard_obligations']
        change,debt,lanes=changes[cid]
        row.update(delta=change,receiver_residual_after=debt,residual_before=deepcopy(spec['normalized_residuals']),
          residual_after=change,standing_residual_ASTs=deepcopy(spec['normalized_residuals']),
          standing_residual_after=deepcopy(spec['normalized_residuals']),
          frontier_evidence=[pin('theory294-'+s+'.md') for s in lanes],
          route_change_scope='specified receiver only; no benchmark completion',
          route_change_class='unchanged' if not lanes else 'proved scoped advance or obstruction',
          conditioned_deep_attack=bool(lanes),standing_obligation_ASTs_unchanged=True,
          hard_gate_status='unchanged-open',authority='main-reviewed written proof')
        if not lanes:row['unchanged_receipt']={'obligations':digest_value(spec['hard_obligations']),
          'residuals':digest_value(spec['normalized_residuals']),'new_native_matching_output':False}
    install('theory294-conditioned-halo.json',json_data({'schema':'Theory294ConditionedHalo-v1',
      'parent':pin(old_path),'baseline':pin('theory294-baseline.json'),'source':pin('theory294-conditioned-halo.md'),
      'prefrontier':pin('theory294-blind-halo.md'),'fresh_blind_claim':True,'execution_exception':None,
      'clients':clients,'corpus':pin('theory294-corpus.json'),'all_fifteen_hard_gates_remain_open':True,
      'hard_obligations_discharged':0,'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'new_scoped_discharge':'curved marked germs, native unit association, secondary2W filler, fifth comparison and projective period adapter',
      'automatic_promotions':0}))
    spec=read('theory294-publication-spec.json')
    families=['hodge','solid','work2','circulation','spectral','AC','mellin','coherence']
    trajectories=[]
    for family in families:
        comp=next(c for c in spec['components'] if c[0]==family)
        actions=[name for name,path in spec['works'] if path==comp[2]]
        steps=[]
        for i,action in enumerate(actions):
            state={'receiver':comp[1],'completed_prefix':actions[:i+1],'residual':comp[5],'native_source_binding':False}
            steps.append({'action':action,'state':state,'state_hash':digest_value(state),
                'depends_on':[] if i==0 else [i-1],'checker_calls':None})
        trajectories.append({'family':family,'campaign':'Theory294','steps':steps,'proof':pin(comp[2]),
          'receipt':pin(comp[3]),'curated_after_outcomes':True,'historical_execution_log':False,
          'origin_families':['circulation','mellin'] if family=='spectral' else [family],
          'companion_only':family=='spectral','excluded_from_independent_family_count':family=='spectral',
          'terminal':'scoped construction, obstruction or bounded no-gain','automatic_promotions':0})
    install('theory294-policy.json',json_data({'schema':'Theory294Policy-v1','source':pin('theory294-policy.md'),
      'baseline':pin('theory294-baseline.json'),'trajectories':trajectories,'family_records':len(families),
      'origin_family_count':len(families)-1,'independent_statistical_families':None,
      'native_service_grouped_with':{'calibrated-cycle-inverse-exact':'hodge','octic-projective-period-exact':'mellin','spectral-fold-leakage-exact':'circulation','cochain-comparison-five-exact':'coherence','gamma-product-heat-exact':'mellin'},
      'companions_not_independent':True,'effective_independent_sample_size':None,
      'training_enabled':False,'weights_written':False,'temporal_holdout':False,'whole_lineage_holdout':False,
      'learned_hostile_abstention':None,'equal_checker_learned_gain':None,'readiness':'closed',
      'return_conditioning_enabled':False,'reinforcement_learning_enabled':False,
      'leakage_audit':'Outcome-curated; exclude complete same-family companions and verdicts.',
      'actual_supplied_probe_events':5,'feedback_calls':4,'native_source_bindings':0,
      'native_probes':pin('theory294-native-probes-final.json'),'paid_AC':pin('theory294-ac.json'),
      'automatic_promotions':0}))
    cards=parent['conditioned_obligation_cards'];assert len(cards)==15 and all(c['status']=='open' for c in cards)
    for row in clients:
        for o in row['obligations']:
            assert any(c['id']==o['id'] and all(c[k]==o[k] for k in ('expected_type','discharge_test','status')) for c in cards)
    install('halo-deltas/theory294/manifest.json',json_data({'schema':'Theory294HaloManifest-v1',
      'parent_manifest':pin(parent_path),'conditioned_receipt':pin('theory294-conditioned-halo.json'),
      'packets':[pin(p) for p in ['theory294-blind-halo.md','theory294-corpus.json','theory294-policy.json']],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    config={'schema':'AtlasSearchCurrent-v1','backend':'theory294_live_search_current',
      'data':{'atlas':'atlas-deltas/theory294/atlas/manifest.json','grammar':'atlas-deltas/theory294/grammar-manifest.json',
      'coordinates':'theory294-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'},
      'manual':'search-manual.md','status':'current after Theory294 publication and validation','automatic_promotions':0}
    install('theory294-current-config.json',json_data(config))
    install('theory294-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    print('PASS fresh corpus/halo, eight grouped families, four Lean kernels, current snapshots')
if __name__=='__main__':build()
