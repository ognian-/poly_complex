"""Recurrent lanes, review resolution and honest selective formal authority."""
import json,subprocess
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from atlas_delta_adapter import digest_value

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def formal():
    source='env-lean/EnvLean/Theory305Core.lean'
    command=[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory305Core.lean']
    result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    assert result.returncode==0 and 'sorryAx' not in result.stdout+result.stderr
    install('theory305-formal.json',json_data({'schema':'Theory305Formal-v1','source':pin(source),
      'compile':{'command':command,'exit_code':result.returncode,'stdout':result.stdout,'stderr':result.stderr},
      'theorems':['inverse_commutator','first_second_moment','ordered_massey_cocycle','ordered_massey_scaling'],
      'formal_scope':['inverse curvature identity','finite first/second moment inequality',
        'ordered Heisenberg polynomial cocycle','exact scaling coboundary formula'],
      'not_formalized':['octic geometry and source norm bound','native localization faithfulness',
        'sampled enclosure theorem','K7 spectral reduction theorem','K(pi,1)/Gysin comparison',
        'Prym source theorem','general Hodge or benchmark conjectures'],
      'automatic_promotions':0}))

def build():
    old=read('theory304-conditioned-halo.json');parent=read('halo-deltas/theory304/manifest.json')
    changes={
      'classical-hodge':('Actual finite quadratic form, complete isotropy count and integral cycle components; scoped smooth Prym source client, not saturation or general Hodge.', ['theory305-integral.md','theory305-quadratic-quotient.md','theory305-family.md','theory305-corpus-agent.md']),
      'condensed-perfectoid':('Actual Laurent and separate-univariate completion with persistent scoped section obstruction; no solid receiver identification.', ['theory305-native.md']),
      'discrete-lie':('Ordered integral Massey triple, full ambiguity and native period comparison; no ambient extension.', ['theory305-massey.md']),
      'categorical-kahler':('Same-carrier volume/canonical separator and bounded-complexity estimate; no native nonlinear moment comparison.', ['theory305-discrepancy.md','theory305-corpus-agent.md'])}
    clients=deepcopy(old['clients'])
    for row in clients:
        spec=read('benchmark-clients/'+row['client_id']+'-v31.json')
        assert row['obligations']==spec['hard_obligations']
        delta,paths=changes[row['client_id']]
        row.update(delta=delta,residual_before=deepcopy(spec['normalized_residuals']),residual_after=delta,
          receiver_residual_after='Scoped advances; all15 broad gates remain open.',
          standing_residual_ASTs=deepcopy(spec['normalized_residuals']),standing_residual_after=deepcopy(spec['normalized_residuals']),
          frontier_evidence=[pin(p) for p in paths],route_change_scope='named receiver only',
          route_change_class='scoped advance or sharpened separator',conditioned_deep_attack=True,
          standing_obligation_ASTs_unchanged=True,hard_gate_status='unchanged-open',
          authority='main-reviewed written proofs and computations; source deep results remain source-scoped')
    install('theory305-conditioned-halo.json',json_data({'schema':'Theory305ConditionedHalo-v1',
      'parent':pin('theory304-conditioned-halo.json'),'baseline':pin('theory305-baseline.json'),
      'source':pin('theory305-conditioned-halo.md'),'prefrontier':pin('theory305-blind-agent.json'),
      'clients':clients,'fresh_blind_claim':True,'corpus':pin('theory305-corpus-agent.json'),
      'all_fifteen_hard_gates_remain_open':True,'hard_obligations_discharged':0,
      'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'automatic_promotions':0}))
    cards=deepcopy(parent['conditioned_obligation_cards'])
    assert len(cards)==15 and all(c['status']=='open' for c in cards)
    install('halo-deltas/theory305/manifest.json',json_data({'schema':'Theory305HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory304/manifest.json'),'conditioned_receipt':pin('theory305-conditioned-halo.json'),
      'packets':[pin('theory305-blind-agent.json'),pin('theory305-corpus-agent.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    families={'integral':['theory305-integral.md'],'quadratic':['theory305-quadratic-quotient.md'],
      'cycle-wall':['theory305-family.md'],'native':['theory305-native.md'],'metric':['theory305-metric.md'],
      'refinement':['theory305-refinement.md'],'Massey':['theory305-massey.md'],
      'source-native':['theory305-discrepancy.md','theory305-corpus-agent.md']}
    spec=read('theory305-publication-spec.json');trajectories=[]
    for family,paths in families.items():
        actions=[t for t,p in spec['works'] if p in paths]
        assert actions
        trajectories.append({'family':family,'origin_family':family,'proofs':[pin(p) for p in paths],
          'steps':[{'action':a,'completed_prefix':actions[:i+1],'checker_calls':None} for i,a in enumerate(actions)],
          'curated_after_outcomes':True,'historical_execution_log':False,'canonical_training_export_complete':False,
          'automatic_promotions':0})
    install('theory305-policy.json',json_data({'schema':'Theory305Policy-v1','source':pin('theory305-policy.md'),
      'baseline':pin('theory305-baseline.json'),'trajectories':trajectories,'origin_family_count':len(families),
      'effective_independent_sample_size':None,'companions_not_independent':True,'training_enabled':False,
      'weights_written':False,'readiness':'closed','temporal_holdout':False,'whole_lineage_holdout':False,
      'learned_hostile_abstention':None,'equal_checker_learned_gain':None,'return_conditioning_enabled':False,
      'reinforcement_learning_enabled':False,'leakage_audit':'post-outcome authored groups; keep whole families together',
      'actual_supplied_probe_events':len(read('theory305-native-probes.json')['events']),
      'source_question_count':len(read('theory305-source-probes.json')['queries']),
      'proof_shape_sketches':len(read('theory305-sketch.json')['results']),
      'native_source_bindings':0,'native_probes':pin('theory305-native-probes.json'),
      'source_probes':pin('theory305-source-probes.json'),'sketch':pin('theory305-sketch.json'),'automatic_promotions':0}))
    install('theory305-ac.json',json_data({'schema':'Theory305AC-v1','source':pin('theory305-ac.md'),
      'prior':pin('theory304-ac.json'),'new_native_mechanism':False,'new_panel_run':False,
      'reason':'no expansion into permitted AC moves','reopen':'native legal-move constructor','automatic_promotions':0}))
    formal()
    print('PASS recurring lanes and formal kernels',flush=True)

if __name__=='__main__':build()
