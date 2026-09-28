"""Main-owned recurrent receipts, grouped trajectories and selective formal proof."""
import json, subprocess
from copy import deepcopy
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p): return json.loads((ROOT/p).read_text())
def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    old=read('theory298-conditioned-halo.json')
    parent=read('halo-deltas/theory298/manifest.json')
    changes={
      'classical-hodge':('Actual nonTate32 cycles and index4 integral cohomology gluing; cycle halves and graph calibration unpaid.', ['theory299-hodge.md','theory299-review-hodge.md']),
      'condensed-perfectoid':('Strict right-K closure, infinite second-layer products and continuous Heisenberg receiver; no native solid binding.', ['theory299-native.md','theory299-review-native.md']),
      'discrete-lie':('Actual compact Heisenberg higher-product receiver and addressed metric response; no ambient extension.', ['theory299-native.md','theory299-transport.md']),
      'categorical-kahler':('Full-gauge image classification, original-equivariance separator and varying gauge strata; Conjecture5.8 unpaid.', ['theory299-transport.md','theory299-review-operators.md'])}
    clients=deepcopy(old['clients'])
    for row in clients:
        spec=read('benchmark-clients/'+row['client_id']+'-v31.json')
        assert row['obligations']==spec['hard_obligations']
        delta,paths=changes[row['client_id']]
        row.pop('unchanged_receipt',None)
        row.update(delta=delta,residual_before=deepcopy(spec['normalized_residuals']),residual_after=delta,
          receiver_residual_after='Specified local receivers improved; all15 broad hard gates remain open.',
          standing_residual_ASTs=deepcopy(spec['normalized_residuals']),standing_residual_after=deepcopy(spec['normalized_residuals']),
          frontier_evidence=[pin(p) for p in paths],route_change_scope='named receiver only; no general benchmark proof',
          route_change_class='main-reviewed scoped advance or exact separator',conditioned_deep_attack=row['client_id']!='discrete-lie',
          standing_obligation_ASTs_unchanged=True,hard_gate_status='unchanged-open',
          authority='written arguments with inherited premises and exact computational checks')
    halo={'schema':'Theory299ConditionedHalo-v1','parent':pin('theory298-conditioned-halo.json'),
      'baseline':pin('theory299-baseline.json'),'source':pin('theory299-conditioned-halo.md'),
      'prefrontier':pin('theory299-halo-blind.json'),'clients':clients,'fresh_blind_claim':True,
      'corpus':pin('theory299-corpus.json'),'all_fifteen_hard_gates_remain_open':True,
      'hard_obligations_discharged':0,'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'new_scoped_discharge':'nonTate32 cycles, index4 integral gluing, guarded metric reconstruction and native second-layer products',
      'automatic_promotions':0}
    install('theory299-conditioned-halo.json',json_data(halo))
    cards=deepcopy(parent['conditioned_obligation_cards'])
    assert len(cards)==15 and all(c['status']=='open' for c in cards)
    install('halo-deltas/theory299/manifest.json',json_data({'schema':'Theory299HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory298/manifest.json'),
      'conditioned_receipt':pin('theory299-conditioned-halo.json'),
      'packets':[pin('theory299-halo-blind.json'),pin('theory299-corpus.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    spec=read('theory299-publication-spec.json');trajectories=[]
    groups={'Hodge':['theory299-hodge.md'],
      'metric':['theory299-metric.md','theory299-conditioning.md','theory299-transport.md'],
      'native':['theory299-native.md']}
    # Transport and gauge share a proof and are conservatively grouped here;
    # the prose policy splits their conceptual roles, not independent evidence.
    for family,paths in groups.items():
      actions=[title for title,path in spec['works'] if path in paths]
      trajectories.append({'family':family,'origin_family':family,'proofs':[pin(p) for p in paths],
        'steps':[{'action':a,'completed_prefix':actions[:i+1],'checker_calls':None} for i,a in enumerate(actions)],
        'curated_after_outcomes':True,'historical_execution_log':False,'automatic_promotions':0})
    install('theory299-policy.json',json_data({'schema':'Theory299Policy-v1','source':pin('theory299-policy.md'),
      'trajectories':trajectories,'family_records':3,'origin_family_count':3,
      'grouping_note':'Metric and gauge transport conservatively one source family; four conceptual roles do not mean four independent samples.',
      'effective_independent_sample_size':None,'companions_not_independent':True,
      'training_enabled':False,'weights_written':False,'readiness':'closed',
      'temporal_holdout':False,'whole_lineage_holdout':False,'learned_hostile_abstention':None,
      'equal_checker_learned_gain':None,'return_conditioning_enabled':False,'reinforcement_learning_enabled':False,
      'leakage_audit':'post-outcome-curated; group source and receipt companions and hold out verdicts',
      'actual_supplied_probe_events':3,'source_question_count':9,'proof_shape_sketches':len(read('theory299-sketch.json')['results']),
      'native_source_bindings':0,'native_probes':pin('theory299-native-probes.json'),
      'source_probes':pin('theory299-source-probes.json'),'sketch':pin('theory299-sketch.json'),'automatic_promotions':0}))
    install('theory299-ac.json',json_data({'schema':'Theory299ACDisposition-v1','source':pin('theory299-ac.md'),
      'prior':pin('theory298-ac.json'),'new_native_mechanism':False,'new_panel_run':False,
      'reason':'projection, chain and regulator tools do not expand into ordinary AC moves',
      'reopen':'distinct paid native move mechanism or predeclared exploration policy','automatic_promotions':0}))
    fp='theory299-formal.json'
    if not (ROOT/fp).exists():
        cmd=[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory299Core.lean']
        p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
        assert p.returncode==0,(p.stdout,p.stderr)
        assert 'sorryAx' not in p.stdout
        install(fp,json_data({'schema':'Theory299Formal-v1',
          'compile':{'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr},
          'source':pin('env-lean/EnvLean/Theory299Core.lean'),
          'theorems':['half_radius_relation','triangle_gram_det','triangle_energy_split','positive_square_energy_zero'],
          'not_formalized':['analytic functional calculus','geometric cycles','native regulator','solid comparison'],
          'automatic_promotions':0}))
    else: assert read(fp)['source']==pin('env-lean/EnvLean/Theory299Core.lean')
    print('PASS recurring lanes, grouped trajectories and selective Lean',flush=True)

if __name__=='__main__': build()
