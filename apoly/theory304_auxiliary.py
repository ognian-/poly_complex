"""Recurrent lanes, review resolution and honest selective formal authority."""
import json,subprocess
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha
from atlas_delta_adapter import digest_value

def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def formal():
    source='env-lean/EnvLean/Theory304Core.lean'
    command=[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory304Core.lean']
    result=subprocess.run(command,cwd=ROOT,capture_output=True,text=True)
    assert result.returncode==0 and 'sorryAx' not in result.stdout+result.stderr
    install('theory304-formal.json',json_data({'schema':'Theory304Formal-v1','source':pin(source),
      'compile':{'command':command,'exit_code':result.returncode,'stdout':result.stdout,'stderr':result.stderr},
      'theorems':['no_divisible_square','boundary_iff','quadratic_intertwiner','cubic_geometric_inverse'],
      'formal_scope':['square-bound primitive inference','boundary membership under injective refinement',
        'noncommutative quadratic intertwining identity','two-sided cubic geometric inverse'],
      'not_formalized':['Voisin surface theorem','integral cycle Gram/geometry','sample-to-metric inverse',
        'native Ore faithfulness and completion','Massey/deRham comparison','source deep theorems'],
      'automatic_promotions':0}))

def build():
    old=read('theory303-conditioned-halo.json');parent=read('halo-deltas/theory303/manifest.json')
    changes={
      'classical-hodge':('Actual integral rank176 presentation, primitive divisor and relative family action; no full saturation or general Hodge.', ['theory304-hodge.md','theory304-integral-lattice.md']),
      'condensed-perfectoid':('Faithful polynomial curved completion and all-quadratic-lift section obstruction within V; solid realization unpaid.', ['theory304-native.md']),
      'discrete-lie':('Full Heisenberg Massey and fixed-J map guard; source profinite real-form separator, no ambient extension.', ['theory304-massey.md','theory304-corpus-agent.md']),
      'categorical-kahler':('Explicit nonspecial Fujita sequence and guarded relative Chow mechanisms; no moment correspondence.', ['theory304-source-receivers.md','theory304-corpus-agent.md'])}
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
    install('theory304-conditioned-halo.json',json_data({'schema':'Theory304ConditionedHalo-v1',
      'parent':pin('theory303-conditioned-halo.json'),'baseline':pin('theory304-baseline.json'),
      'source':pin('theory304-conditioned-halo.md'),'prefrontier':pin('theory304-blind-agent.json'),
      'clients':clients,'fresh_blind_claim':True,'corpus':pin('theory304-corpus-agent.json'),
      'all_fifteen_hard_gates_remain_open':True,'hard_obligations_discharged':0,
      'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'automatic_promotions':0}))
    cards=deepcopy(parent['conditioned_obligation_cards'])
    assert len(cards)==15 and all(c['status']=='open' for c in cards)
    install('halo-deltas/theory304/manifest.json',json_data({'schema':'Theory304HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory303/manifest.json'),'conditioned_receipt':pin('theory304-conditioned-halo.json'),
      'packets':[pin('theory304-blind-agent.json'),pin('theory304-corpus-agent.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    families={'Hodge':['theory304-hodge.md','theory304-integral-lattice.md'],
      'metric':['theory304-metric.md'],'native':['theory304-native.md'],
      'quotient':['theory304-quotient.md'],'Massey':['theory304-massey.md'],
      'source-native':['theory304-source-receivers.md']}
    spec=read('theory304-publication-spec.json');trajectories=[]
    for family,paths in families.items():
        actions=[t for t,p in spec['works'] if p in paths]
        assert actions
        trajectories.append({'family':family,'origin_family':family,'proofs':[pin(p) for p in paths],
          'steps':[{'action':a,'completed_prefix':actions[:i+1],'checker_calls':None} for i,a in enumerate(actions)],
          'curated_after_outcomes':True,'historical_execution_log':False,'canonical_training_export_complete':False,
          'automatic_promotions':0})
    install('theory304-policy.json',json_data({'schema':'Theory304Policy-v1','source':pin('theory304-policy.md'),
      'baseline':pin('theory304-baseline.json'),'trajectories':trajectories,'origin_family_count':len(families),
      'effective_independent_sample_size':None,'companions_not_independent':True,'training_enabled':False,
      'weights_written':False,'readiness':'closed','temporal_holdout':False,'whole_lineage_holdout':False,
      'learned_hostile_abstention':None,'equal_checker_learned_gain':None,'return_conditioning_enabled':False,
      'reinforcement_learning_enabled':False,'leakage_audit':'post-outcome authored groups; keep whole families together',
      'actual_supplied_probe_events':len(read('theory304-native-probes.json')['events']),
      'source_question_count':len(read('theory304-source-probes.json')['queries']),
      'proof_shape_sketches':len(read('theory304-sketch.json')['results']),
      'native_source_bindings':0,'native_probes':pin('theory304-native-probes.json'),
      'source_probes':pin('theory304-source-probes.json'),'sketch':pin('theory304-sketch.json'),'automatic_promotions':0}))
    install('theory304-ac.json',json_data({'schema':'Theory304AC-v1','source':pin('theory304-ac.md'),
      'prior':pin('theory303-ac.json'),'new_native_mechanism':False,'new_panel_run':False,
      'reason':'no expansion into permitted AC moves','reopen':'native legal-move constructor','automatic_promotions':0}))
    r=read('theory304-review-quotient.json');archives=[]
    for path,archive in [('apoly/theory304_quotient.py','apoly-theory304_quotient.py'),('apoly/test_theory304_quotient.py','test_theory304_quotient.py')]:
        ap='development-evidence/theory304-pre-domain-guard/'+archive
        assert file_sha(ROOT/ap)==r['reviewed_files'][path]
        archives.append({'original':path,'historical_sha256':r['reviewed_files'][path],'archived':pin(ap),'current':pin(path)})
    install('theory304-review-resolution.json',json_data({'schema':'Theory304ReviewResolution-v1',
      'review':pin('theory304-review-quotient.json'),'historical_files':archives,
      'amendments':['public refine validates every coefficient as exact Q','safe literal integer/fraction parser for JSON construct'],
      'additional_test':'test_json_rational_and_core_entry_guard','all_findings_resolved':True,
      'mathematical_theorem_unchanged':True,'automatic_promotions':0}))
    formal()
    print('PASS recurring lanes and formal kernels',flush=True)

if __name__=='__main__':build()
