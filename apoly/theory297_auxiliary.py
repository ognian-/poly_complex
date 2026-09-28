"""Main-owned recurrent receipts, grouped trajectories and selective formal proof."""
import json, subprocess
from copy import deepcopy
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p): return json.loads((ROOT/p).read_text())
def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    old=read('theory296-conditioned-halo.json')
    parent=read('halo-deltas/theory296/manifest.json')
    changes={
      'classical-hodge':('Integral signed8ABCD cycles; rank3871 additional algebraicity receiver; explicit rational343-plane basis; actual normalized Work2 torsion.', ['theory297-geometry.md','theory297-review-geometry.md','theory297-native-work2.md']),
      'condensed-perfectoid':('Countable native left-L conormal independence and rational glued coefficient-adic receiver; no continuous solid comparison.', ['theory297-native-solid.md','theory297-native-coherence.md']),
      'discrete-lie':('Projection-resolving real trace-rank modules and actual finite cellular spectral reconstruction; no native group binding.', ['theory297-rdic.md','theory297-circulation.md']),
      'categorical-kahler':('Exact noncentral moment separator for operator-valued Parseval incidence; scalar-frame theorem unchanged.', ['theory297-kahler.md'])}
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
          route_change_class='main-reviewed scoped advance or exact separator',conditioned_deep_attack=True,
          standing_obligation_ASTs_unchanged=True,hard_gate_status='unchanged-open',
          authority='written arguments with inherited premises and exact computational checks')
    halo={'schema':'Theory297ConditionedHalo-v1','parent':pin('theory296-conditioned-halo.json'),
      'baseline':pin('theory297-baseline.json'),'source':pin('theory297-conditioned-halo.md'),
      'prefrontier':pin('theory297-blind-halo.json'),'clients':clients,'fresh_blind_claim':True,
      'corpus':pin('theory297-corpus.json'),'all_fifteen_hard_gates_remain_open':True,
      'hard_obligations_discharged':0,'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'new_scoped_discharge':'named integral-cycle image, zero-pair Hodge receiver, native tensor order two and projection compatibility',
      'automatic_promotions':0}
    install('theory297-conditioned-halo.json',json_data(halo))
    cards=deepcopy(parent['conditioned_obligation_cards'])
    assert len(cards)==15 and all(c['status']=='open' for c in cards)
    install('halo-deltas/theory297/manifest.json',json_data({'schema':'Theory297HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory296/manifest.json'),
      'conditioned_receipt':pin('theory297-conditioned-halo.json'),
      'packets':[pin('theory297-blind-halo.json'),pin('theory297-corpus.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    spec=read('theory297-publication-spec.json');trajectories=[]
    for family in ('geometry','work2','solid','coherence','rdic','circulation','kahler'):
        comp=next(c for c in spec['components'] if c[0]==family)
        actions=[name for name,path in spec['works'] if path==comp[2]]
        steps=[]
        for i,action in enumerate(actions):
            state={'receiver':comp[1],'completed_prefix':actions[:i+1],'residual':comp[5],'native_source_binding':False}
            steps.append({'action':action,'state':state,'state_hash':digest_value(state),
              'depends_on':[] if i==0 else [i-1],'checker_calls':None})
        trajectories.append({'family':family,'origin_family':family,'steps':steps,
          'proof':pin(comp[2]),'curated_after_outcomes':True,'historical_execution_log':False,
          'automatic_promotions':0})
    install('theory297-policy.json',json_data({'schema':'Theory297Policy-v1','source':pin('theory297-policy.md'),
      'trajectories':trajectories,'family_records':7,'origin_family_count':7,
      'grouping_note':'Plane refinement belongs to geometry; shared native JSON is not an independent sample.',
      'effective_independent_sample_size':None,'companions_not_independent':True,
      'training_enabled':False,'weights_written':False,'readiness':'closed',
      'temporal_holdout':False,'whole_lineage_holdout':False,'learned_hostile_abstention':None,
      'equal_checker_learned_gain':None,'return_conditioning_enabled':False,'reinforcement_learning_enabled':False,
      'leakage_audit':'post-outcome-curated; group source and receipt companions and hold out verdicts',
      'actual_supplied_probe_events':3,'source_question_count':6,'proof_shape_sketches':5,
      'native_source_bindings':0,'native_probes':pin('theory297-native-probes-reviewed.json'),
      'source_probes':pin('theory297-source-probes.json'),'sketch':pin('theory297-sketch.json'),'automatic_promotions':0}))
    install('theory297-ac.json',json_data({'schema':'Theory297ACDisposition-v1','source':pin('theory297-ac.md'),
      'prior':pin('theory296-ac.json'),'new_native_mechanism':False,'new_panel_run':False,
      'reason':'projection, chain and regulator tools do not expand into ordinary AC moves',
      'reopen':'distinct paid native move mechanism or predeclared exploration policy','automatic_promotions':0}))
    install('theory297-kahler.json',json_data({'schema':'Theory297MomentSeparator-v1',
      'argument':pin('theory297-kahler.md'),'independent_review':pin('theory297-review-operator.json'),
      'test':pin('tests/test_theory297_kahler.py'),'coefficient':'Q',
      'carrier':'M2(Q), c1=3X/5,c2=4Z/5,a=diag(1,0)',
      'two_sided_Parseval':True,'original_moment':[[0,0],[0,0]],
      'new_moment':[['-9/25',0],[0,'9/25']],'trace_residual':0,
      'scope':'operator-valued extension obstruction; old scalar theorem remains valid',
      'automatic_promotions':0}))
    fp='theory297-formal.json'
    if not (ROOT/fp).exists():
        cmd=[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory297Core.lean']
        p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
        assert p.returncode==0,(p.stdout,p.stderr)
        assert 'sorryAx' not in p.stdout
        install(fp,json_data({'schema':'Theory297Formal-v1',
          'compile':{'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr},
          'source':pin('env-lean/EnvLean/Theory297Core.lean'),
          'theorems':['coisometry_initial_idempotent','compression_boundary_defect',
            'intertwining_preserves_square_zero','rational_redundant_weights'],
          'not_formalized':['analytic functional calculus','geometric cycles','native regulator','solid comparison'],
          'automatic_promotions':0}))
    else: assert read(fp)['source']==pin('env-lean/EnvLean/Theory297Core.lean')
    print('PASS recurring lanes, grouped trajectories and selective Lean',flush=True)

if __name__=='__main__': build()
