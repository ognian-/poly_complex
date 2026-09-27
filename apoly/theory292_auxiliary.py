"""Main-owned recurring lane, formal-kernel and immutable configuration receipts."""
from copy import deepcopy
import json,subprocess
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    old_path='theory291-conditioned-halo.json';parent_path='halo-deltas/theory291/manifest.json'
    old,parent=read(old_path),read(parent_path)
    changes={
      'classical-hodge':('Actual rank22 complement and limiting flag; very-general e-Hodge rank2; exact order2 hexagon and repaired chains.',
        'Special-fibre Hodge classes, integral saturation, explicit even fillers and global E11 map remain.',['hodge','hodge-corollary','native-cycles','work2']),
      'condensed-perfectoid':('Compatible ordinary native pro-receiver and faithful one-variable formal series; topology distinction.',
        'Native whole-algebra separation, full conormal relations and continuous solid/perfectoid comparison remain.',['solid']),
      'discrete-lie':('Certified-noise support recovery with paid failed acquisitions and explicit frame-error allowance.',
        'Certificate acquisition, family validation, unbounded variable frames and rigidity remain.',['spectral']),
      'categorical-kahler':('unchanged','All inherited native geometric and response obligations remain.',[])}
    clients=deepcopy(old['clients'])
    for row in clients:
        cid=row['client_id'];spec=read('benchmark-clients/'+cid+'-v31.json')
        assert row['obligations']==spec['hard_obligations']
        change,debt,lanes=changes[cid]
        row.update(delta=change,receiver_residual_after=debt,residual_before=deepcopy(spec['normalized_residuals']),
          residual_after=change,standing_residual_ASTs=deepcopy(spec['normalized_residuals']),
          standing_residual_after=deepcopy(spec['normalized_residuals']),
          frontier_evidence=[pin('theory292-'+s+'.md') for s in lanes],
          route_change_scope='specified receiver only; no benchmark completion',
          route_change_class='unchanged' if not lanes else 'proved scoped advance or obstruction',
          conditioned_deep_attack=bool(lanes),standing_obligation_ASTs_unchanged=True,
          hard_gate_status='unchanged-open',authority='main-reviewed written proof')
        if not lanes:row['unchanged_receipt']={'obligations':digest_value(spec['hard_obligations']),
          'residuals':digest_value(spec['normalized_residuals']),'new_native_matching_output':False}
    install('theory292-conditioned-halo.json',json_data({'schema':'Theory292ConditionedHalo-v1',
      'parent':pin(old_path),'baseline':pin('theory292-baseline.json'),'source':pin('theory292-conditioned-halo.md'),
      'prefrontier':pin('theory292-blind-halo.md'),'fresh_blind_claim':True,'execution_exception':None,
      'clients':clients,'corpus':pin('theory292-corpus.json'),'all_fifteen_hard_gates_remain_open':True,
      'hard_obligations_discharged':0,'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'new_scoped_discharge':'very-general e-Hodge generation, limiting flag and actual complement; compatible ordinary tower; exact order2 hexagon and native chain repairs',
      'automatic_promotions':0}))
    spec=read('theory292-publication-spec.json')
    families=['hodge','cycles','solid','work2','spectral','AC','mellin','coherence','etp']
    trajectories=[]
    for family in families:
        comp=next(c for c in spec['components'] if c[0]==family)
        actions=[name for name,path in spec['works'] if path==comp[2]]
        steps=[]
        for i,action in enumerate(actions):
            state={'receiver':comp[1],'completed_prefix':actions[:i+1],'residual':comp[5],'native_source_binding':False}
            steps.append({'action':action,'state':state,'state_hash':digest_value(state),
                'depends_on':[] if i==0 else [i-1],'checker_calls':None})
        trajectories.append({'family':family,'campaign':'Theory292','steps':steps,'proof':pin(comp[2]),
          'receipt':pin(comp[3]),'curated_after_outcomes':True,'historical_execution_log':False,
          'terminal':'scoped construction, obstruction or bounded no-gain','automatic_promotions':0})
    install('theory292-policy.json',json_data({'schema':'Theory292Policy-v1','source':pin('theory292-policy.md'),
      'baseline':pin('theory292-baseline.json'),'trajectories':trajectories,'families':len(families),
      'native_service_grouped_with':{'unequal-slope-gamma-exact':'mellin','octic-orthogonal-projection-exact':'hodge',
        'cochain-comparison-three-exact':'etp','glued-transfer-five-exact':'coherence'},
      'companions_not_independent':True,'effective_independent_sample_size':None,
      'training_enabled':False,'weights_written':False,'temporal_holdout':False,'whole_lineage_holdout':False,
      'learned_hostile_abstention':None,'equal_checker_learned_gain':None,'readiness':'closed',
      'return_conditioning_enabled':False,'reinforcement_learning_enabled':False,
      'leakage_audit':'Outcome-curated; exclude complete same-family companions and verdicts.',
      'actual_supplied_probe_events':4,'feedback_calls':3,'native_source_bindings':0,
      'native_probes':pin('theory292-native-probes.json'),'paid_AC':pin('theory292-ac.json'),
      'automatic_promotions':0}))
    cards=parent['conditioned_obligation_cards'];assert len(cards)==15 and all(c['status']=='open' for c in cards)
    for row in clients:
        for o in row['obligations']:
            assert any(c['id']==o['id'] and all(c[k]==o[k] for k in ('expected_type','discharge_test','status')) for c in cards)
    install('halo-deltas/theory292/manifest.json',json_data({'schema':'Theory292HaloManifest-v1',
      'parent_manifest':pin(parent_path),'conditioned_receipt':pin('theory292-conditioned-halo.json'),
      'packets':[pin(p) for p in ['theory292-blind-halo.md','theory292-corpus.json','theory292-policy.json']],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    cmd=['./lean-env.sh','lake','env','lean','EnvLean/Theory292Core.lean']
    proc=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True)
    assert proc.returncode==0 and 'sorryAx' not in proc.stdout,proc.stdout+proc.stderr
    install('theory292-formal.json',json_data({'schema':'Theory292Formal-v1','source':pin('env-lean/EnvLean/Theory292Core.lean'),
      'command':cmd,'exit_code':proc.returncode,'stdout':proc.stdout,'stderr':proc.stderr,
      'theorems':['projection_residual','projection_split_unique','odd_detector_nontrivial'],
      'deep_geometric_or_analytic_formalization':False,'automatic_promotions':0}))
    config={'schema':'AtlasSearchCurrent-v1','backend':'theory292_live_search_current',
      'data':{'atlas':'atlas-deltas/theory292/atlas/manifest.json','grammar':'atlas-deltas/theory292/grammar-manifest.json',
      'coordinates':'theory292-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'},
      'manual':'search-manual.md','status':'current after Theory292 publication and validation','automatic_promotions':0}
    install('theory292-current-config.json',json_data(config))
    install('theory292-search-manual-snapshot.md',(ROOT/'search-manual.md').read_bytes())
    print('PASS fresh corpus/halo, nine grouped families, three Lean kernels, current snapshots')
if __name__=='__main__':build()
