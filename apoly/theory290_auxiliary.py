"""Main-owned recurring lane, formal-kernel and immutable configuration receipts."""
from copy import deepcopy
import json,subprocess
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    old_path='theory289-conditioned-halo.json';parent_path='halo-deltas/theory289/manifest.json'
    old,parent=read(old_path),read(parent_path)
    changes={
      'classical-hodge':('Full24 connection, rank7 cyclic subsystem, actual cycles and native cubical edges.',
        'Canonical extension, new e-sector cycles, higher fillers and global E11 map remain.',['hodge','native-cycles','coherence']),
      'condensed-perfectoid':('Actual A/I3 and W2/W3 presentations, necessary action corrections and coefficient-aware representation.',
        'Nonzero native second layer and solid/perfectoid comparison remain.',['solid']),
      'discrete-lie':('Conditional candidate-ball spectral reconstruction and deterministic addressed-query lower bound.',
        'Family validation, lazy/noisy acquisition, variable frames and rigidity remain.',['spectral']),
      'categorical-kahler':('unchanged','All inherited native geometric and response obligations remain.',[])}
    clients=deepcopy(old['clients'])
    for row in clients:
        cid=row['client_id'];spec=read('benchmark-clients/'+cid+'-v31.json')
        assert row['obligations']==spec['hard_obligations']
        change,debt,lanes=changes[cid]
        row.update(delta=change,receiver_residual_after=debt,residual_before=deepcopy(spec['normalized_residuals']),
          residual_after=change,standing_residual_ASTs=deepcopy(spec['normalized_residuals']),
          standing_residual_after=deepcopy(spec['normalized_residuals']),
          frontier_evidence=[pin('theory290-'+s+'.md') for s in lanes],
          route_change_scope='specified receiver only; no benchmark completion',
          route_change_class='unchanged' if not lanes else 'proved scoped advance or obstruction',
          conditioned_deep_attack=bool(lanes),standing_obligation_ASTs_unchanged=True,
          hard_gate_status='unchanged-open',authority='main-reviewed written proof')
        if not lanes:row['unchanged_receipt']={'obligations':digest_value(spec['hard_obligations']),
          'residuals':digest_value(spec['normalized_residuals']),'new_native_matching_output':False}
    install('theory290-conditioned-halo.json',json_data({'schema':'Theory290ConditionedHalo-v1',
      'parent':pin(old_path),'baseline':pin('theory290-baseline.json'),'source':pin('theory290-conditioned-halo.md'),
      'prefrontier':pin('theory290-blind-halo.md'),'fresh_blind_claim':True,'execution_exception':None,
      'clients':clients,'corpus':pin('theory290-corpus.json'),'all_fifteen_hard_gates_remain_open':True,
      'hard_obligations_discharged':0,'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'new_scoped_discharge':'full connection and native graph edges; native quotient and mixed obstruction',
      'automatic_promotions':0}))
    spec=read('theory290-publication-spec.json')
    families=['hodge','cycles','solid','spectral','AC','mellin','search','coherence','etp']
    trajectories=[]
    for family in families:
        comp=next(c for c in spec['components'] if c[0]==family)
        actions=[name for name,path in spec['works'] if path==comp[2]]
        steps=[]
        for i,action in enumerate(actions):
            state={'receiver':comp[1],'completed_prefix':actions[:i+1],'residual':comp[5],'native_source_binding':False}
            steps.append({'action':action,'state':state,'state_hash':digest_value(state),
                'depends_on':[] if i==0 else [i-1],'checker_calls':None})
        trajectories.append({'family':family,'campaign':'Theory290','steps':steps,'proof':pin(comp[2]),
          'receipt':pin(comp[3]),'curated_after_outcomes':True,'historical_execution_log':False,
          'terminal':'scoped construction, obstruction or bounded no-gain','automatic_promotions':0})
    install('theory290-policy.json',json_data({'schema':'Theory290Policy-v1','source':pin('theory290-policy.md'),
      'baseline':pin('theory290-baseline.json'),'trajectories':trajectories,'families':len(families),
      'native_service_grouped_with':{'multiwall-gamma-contour-exact':'mellin','filtered-order-two-exact':'search',
        'second-cocycle-solve-exact':'search','etp-pinned-query':'etp','integral-assembly-exact':'coherence'},
      'companions_not_independent':True,'effective_independent_sample_size':None,
      'training_enabled':False,'weights_written':False,'temporal_holdout':False,'whole_lineage_holdout':False,
      'learned_hostile_abstention':None,'equal_checker_learned_gain':None,'readiness':'closed',
      'return_conditioning_enabled':False,'reinforcement_learning_enabled':False,
      'leakage_audit':'Outcome-curated; exclude complete same-family companions and verdicts.',
      'actual_supplied_probe_events':5,'feedback_calls':3,'native_source_bindings':0,
      'native_probes':pin('theory290-native-probes.json'),'paid_AC':pin('theory290-ac.json'),
      'automatic_promotions':0}))
    cards=parent['conditioned_obligation_cards'];assert len(cards)==15 and all(c['status']=='open' for c in cards)
    for row in clients:
        for o in row['obligations']:
            assert any(c['id']==o['id'] and all(c[k]==o[k] for k in ('expected_type','discharge_test','status')) for c in cards)
    install('halo-deltas/theory290/manifest.json',json_data({'schema':'Theory290HaloManifest-v1',
      'parent_manifest':pin(parent_path),'conditioned_receipt':pin('theory290-conditioned-halo.json'),
      'packets':[pin(p) for p in ['theory290-blind-halo.md','theory290-corpus.json','theory290-policy.json']],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    cmd=['./lean-env.sh','lake','env','lean','EnvLean/Theory290Core.lean']
    proc=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
    assert proc.returncode==0 and 'sorryAx' not in proc.stdout,proc.stdout+proc.stderr
    install('theory290-formal.json',json_data({'schema':'Theory290Formal-v1','source':pin('env-lean/EnvLean/Theory290Core.lean'),
      'command':cmd,'exit_code':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr,
      'theorems':['projector_kills_fixed','linear_vanishes_on_generators','bilinear_vanishes_on_generators','transfer_composition'],
      'deep_geometric_or_analytic_formalization':False,'automatic_promotions':0}))
    config={'schema':'AtlasSearchCurrent-v1','backend':'theory290_live_search_current',
      'data':{'atlas':'atlas-deltas/theory290/atlas/manifest.json','grammar':'atlas-deltas/theory290/grammar-manifest.json',
      'coordinates':'theory290-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'},
      'manual':'search-manual.md','status':'current after Theory290 publication and validation','automatic_promotions':0}
    install('theory290-current-config.json',json_data(config))
    install('theory290-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    print('PASS fresh corpus/halo, nine grouped families, four Lean kernels, current snapshots')
if __name__=='__main__':build()
