"""Main-owned recurrent receipts, grouped trajectories and selective formal proof."""
import json, subprocess
from copy import deepcopy
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha

def read(p): return json.loads((ROOT/p).read_text())
def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
    old=read('theory297-conditioned-halo.json')
    parent=read('halo-deltas/theory297/manifest.json')
    changes={
      'classical-hodge':('Saturated integral343-plane lattice, non-Tate8 projector, actual graph nonzero/spanning; no numeric graph columns.', ['theory298-geometry.md','theory298-review-geometry.md','theory298-native-work2.md']),
      'condensed-perfectoid':('Presented H[Y] conormal submodule and continuous real piecewise-smooth receiver, not a solid comparison.', ['theory298-native-solid.md','theory298-native-coherence.md']),
      'discrete-lie':('Nested compatible module losses and overlapping addressed finite spectral response; no new native group binding.', ['theory298-rdic.md','theory298-circulation.md']),
      'categorical-kahler':('Full-moment fixed commutant and dependency-preserving relative-gauge presentation, not full gauge or Conjecture5.8.', ['theory298-rdic.md'])}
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
    halo={'schema':'Theory298ConditionedHalo-v1','parent':pin('theory297-conditioned-halo.json'),
      'baseline':pin('theory298-baseline.json'),'source':pin('theory298-conditioned-halo.md'),
      'prefrontier':pin('theory298-blind-halo.json'),'clients':clients,'fresh_blind_claim':True,
      'corpus':pin('theory298-corpus.json'),'all_fifteen_hard_gates_remain_open':True,
      'hard_obligations_discharged':0,'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
      'new_scoped_discharge':'named saturated plane image, non-Tate8 cycles, native power parity and relative-gauge presentation',
      'automatic_promotions':0}
    install('theory298-conditioned-halo.json',json_data(halo))
    cards=deepcopy(parent['conditioned_obligation_cards'])
    assert len(cards)==15 and all(c['status']=='open' for c in cards)
    install('halo-deltas/theory298/manifest.json',json_data({'schema':'Theory298HaloManifest-v1',
      'parent_manifest':pin('halo-deltas/theory297/manifest.json'),
      'conditioned_receipt':pin('theory298-conditioned-halo.json'),
      'packets':[pin('theory298-blind-halo.json'),pin('theory298-corpus.json')],
      'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
      'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
      'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
    spec=read('theory298-publication-spec.json');trajectories=[]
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
    install('theory298-policy.json',json_data({'schema':'Theory298Policy-v1','source':pin('theory298-policy.md'),
      'trajectories':trajectories,'family_records':7,'origin_family_count':7,
      'grouping_note':'Plane refinement belongs to geometry; shared native JSON is not an independent sample.',
      'effective_independent_sample_size':None,'companions_not_independent':True,
      'training_enabled':False,'weights_written':False,'readiness':'closed',
      'temporal_holdout':False,'whole_lineage_holdout':False,'learned_hostile_abstention':None,
      'equal_checker_learned_gain':None,'return_conditioning_enabled':False,'reinforcement_learning_enabled':False,
      'leakage_audit':'post-outcome-curated; group source and receipt companions and hold out verdicts',
      'actual_supplied_probe_events':3,'source_question_count':8,'proof_shape_sketches':len(read('theory298-sketch.json')['results']),
      'native_source_bindings':0,'native_probes':pin('theory298-native-probes-reviewed.json'),
      'source_probes':pin('theory298-source-probes.json'),'sketch':pin('theory298-sketch.json'),'automatic_promotions':0}))
    install('theory298-ac.json',json_data({'schema':'Theory298ACDisposition-v1','source':pin('theory298-ac.md'),
      'prior':pin('theory297-ac.json'),'new_native_mechanism':False,'new_panel_run':False,
      'reason':'projection, chain and regulator tools do not expand into ordinary AC moves',
      'reopen':'distinct paid native move mechanism or predeclared exploration policy','automatic_promotions':0}))
    fp='theory298-formal.json'
    if not (ROOT/fp).exists():
        cmd=[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory298Core.lean']
        p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
        assert p.returncode==0,(p.stdout,p.stderr)
        assert 'sorryAx' not in p.stdout
        install(fp,json_data({'schema':'Theory298Formal-v1',
          'compile':{'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr},
          'source':pin('env-lean/EnvLean/Theory298Core.lean'),
          'theorems':['nested_loss','nested_projection','composed_curvature','left_inverse_image_idempotent'],
          'not_formalized':['analytic functional calculus','geometric cycles','native regulator','solid comparison'],
          'automatic_promotions':0}))
    else: assert read(fp)['source']==pin('env-lean/EnvLean/Theory298Core.lean')
    print('PASS recurring lanes, grouped trajectories and selective Lean',flush=True)

if __name__=='__main__': build()
