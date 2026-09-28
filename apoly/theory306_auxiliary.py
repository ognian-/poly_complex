"""Recurrent lanes, review resolution and honest selective formal authority."""
import json,subprocess
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from atlas_delta_adapter import digest_value

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def formal():
    source='env-lean/EnvLean/Theory306Core.lean'
    command=[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory306Core.lean']
    result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    assert result.returncode==0 and 'sorryAx' not in result.stdout+result.stderr
    install('theory306-formal.json',json_data({'schema':'Theory306Formal-v1','source':pin(source),
      'compile':{'command':command,'exit_code':result.returncode,'stdout':result.stdout,'stderr':result.stderr},
      'theorems':['no_correction','correction_transport','swap_mul','swap_involution'],
      'formal_scope':['cokernel-functional no-correction','split presentation transport','integral group swap multiplicativity','swap involution'],
      'not_formalized':['octic geometry','Prym moduli and projectors','spectral minimality','native localization','EML global domain proof','general Hodge'],
      'automatic_promotions':0}))

def build():
    old=read('theory305-conditioned-halo.json');parent=read('halo-deltas/theory305/manifest.json')
    changes={
      'classical-hodge':('Actual sixfold intersections, native integral S4 norm sidecar and all-base Prym guard certificate; no general Hodge.', ['theory306-integral.md','theory306-family.md','theory306-prym.md']),
      'condensed-perfectoid':('Actual bounded rational native parser; no unbounded/solid realization.', ['theory306-native.md']),
      'discrete-lie':('Native corrected involution and second independent ordered integral Massey class.', ['theory306-ordered.md']),
      'categorical-kahler':('All-base named good-Prym source application; general nonlinear moment unchanged.', ['theory306-prym.md'])}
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
    install('theory306-conditioned-halo.json',json_data({'schema':'Theory306ConditionedHalo-v1',
      'parent':pin('theory305-conditioned-halo.json'),'baseline':pin('theory306-baseline.json'),
      'source':pin('theory306-conditioned-halo.md'),'prefrontier':pin('theory306-blind-agent.json'),
      'clients':clients,'fresh_blind_claim':True,'corpus':pin('theory306-corpus-agent.json'),
      'all_fifteen_hard_gates_remain_open':True,'hard_obligations_discharged':0,
      'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'automatic_promotions':0}))
    cards=deepcopy(parent['conditioned_obligation_cards'])
    assert len(cards)==15 and all(c['status']=='open' for c in cards)
    install('halo-deltas/theory306/manifest.json',json_data({'schema':'Theory306HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory305/manifest.json'),'conditioned_receipt':pin('theory306-conditioned-halo.json'),
      'packets':[pin('theory306-blind-agent.json'),pin('theory306-corpus-agent.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    families={k:[f'theory306-{k}.md'] for k in ('integral','family','prym','native','ordered','metric','refinement','deformation','eml','construction','module')}
    spec=read('theory306-publication-spec-v2.json');trajectories=[]
    for family,paths in families.items():
        actions=[t for t,p in spec['works'] if p in paths]
        assert actions
        trajectories.append({'family':family,'origin_family':family,'proofs':[pin(p) for p in paths],
          'steps':[{'action':a,'completed_prefix':actions[:i+1],'checker_calls':None} for i,a in enumerate(actions)],
          'curated_after_outcomes':True,'historical_execution_log':False,'canonical_training_export_complete':False,
          'automatic_promotions':0})
    install('theory306-policy.json',json_data({'schema':'Theory306Policy-v1','source':pin('theory306-policy.md'),
      'baseline':pin('theory306-baseline.json'),'trajectories':trajectories,'origin_family_count':len(families),
      'effective_independent_sample_size':None,'companions_not_independent':True,'training_enabled':False,
      'weights_written':False,'readiness':'closed','temporal_holdout':False,'whole_lineage_holdout':False,
      'learned_hostile_abstention':None,'equal_checker_learned_gain':None,'return_conditioning_enabled':False,
      'reinforcement_learning_enabled':False,'leakage_audit':'post-outcome authored groups; keep whole families together',
      'actual_supplied_probe_events':len(read('theory306-native-probes.json')['events']),
      'source_question_count':len(read('theory306-source-probes.json')['queries']),
      'proof_shape_sketches':len(read('theory306-sketch.json')['results']),
      'native_source_bindings':0,'native_probes':pin('theory306-native-probes.json'),
      'source_probes':pin('theory306-source-probes.json'),'sketch':pin('theory306-sketch.json'),'automatic_promotions':0}))
    install('theory306-ac.json',json_data({'schema':'Theory306AC-v1','source':pin('theory306-ac.md'),
      'prior':pin('theory305-ac.json'),'new_native_mechanism':False,'new_panel_run':False,
      'reason':'no expansion into permitted AC moves','reopen':'native legal-move constructor','automatic_promotions':0}))
    formal()
    print('PASS recurring lanes and formal kernels',flush=True)

if __name__=='__main__':build()
