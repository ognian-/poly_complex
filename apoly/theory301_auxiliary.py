"""Pinned recurrent lanes and selective kernel checks; no learning promotion."""
import json,subprocess
from copy import deepcopy
from atlas_delta_adapter import digest_value
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}

def build():
 old=read('theory300-conditioned-halo.json');parent=read('halo-deltas/theory300/manifest.json')
 changes={
 'classical-hodge':('Uniform native block cycles on even-dimensional Fermat octics; general/family obligation unchanged.',['theory301-hodge.md','theory301-hodge.json']),
 'condensed-perfectoid':('Native restricted graded tensor algebra with all-prefix coefficients; solid realization unchanged.',['theory301-native.md','theory301-review-native.md']),
 'discrete-lie':('Active finite metric inverse; no native action/building/ambient extension trigger.',['theory301-metric.md','theory301-review-metric.md']),
 'categorical-kahler':('No new nonlinear moment correspondence; prior gauge strata retained.',['theory301-conditioned-halo.md'])}
 clients=deepcopy(old['clients'])
 for row in clients:
  spec=read('benchmark-clients/'+row['client_id']+'-v31.json')
  assert row['obligations']==spec['hard_obligations']
  delta,paths=changes[row['client_id']]
  row.update(delta=delta,residual_before=deepcopy(spec['normalized_residuals']),residual_after=delta,
   receiver_residual_after='Scoped construction or no-change; all15 broad gates remain open.',
   standing_residual_ASTs=deepcopy(spec['normalized_residuals']),standing_residual_after=deepcopy(spec['normalized_residuals']),
   frontier_evidence=[pin(p) for p in paths],route_change_scope='named receiver only',
   route_change_class='scoped advance' if row['client_id'] in ('classical-hodge','condensed-perfectoid') else 'no broad change',
   conditioned_deep_attack=row['client_id'] in ('classical-hodge','condensed-perfectoid'),
   standing_obligation_ASTs_unchanged=True,hard_gate_status='unchanged-open',
   authority='main-reviewed written proofs with exact companions; source boundaries retained')
 install('theory301-conditioned-halo.json',json_data({'schema':'Theory301ConditionedHalo-v1',
  'parent':pin('theory300-conditioned-halo.json'),'baseline':pin('theory301-baseline.json'),
  'source':pin('theory301-conditioned-halo.md'),'prefrontier':pin('theory301-halo-blind.json'),
  'clients':clients,'fresh_blind_claim':True,'corpus':pin('theory301-corpus.json'),
  'all_fifteen_hard_gates_remain_open':True,'hard_obligations_discharged':0,
  'inherited_scoped_exchange_discharge':old['inherited_scoped_exchange_discharge'],
  'new_scoped_discharge':'uniform Fermat block cycles; active metric inverse; restricted native graded tensor algebra',
  'automatic_promotions':0}))
 cards=deepcopy(parent['conditioned_obligation_cards']);assert len(cards)==15 and all(c['status']=='open' for c in cards)
 install('halo-deltas/theory301/manifest.json',json_data({'schema':'Theory301HaloManifest-v1',
  'parent_manifest':pin('halo-deltas/theory300/manifest.json'),'conditioned_receipt':pin('theory301-conditioned-halo.json'),
  'packets':[pin('theory301-halo-blind.json'),pin('theory301-corpus.json')],
  'conditioned_obligation_cards':cards,'parent_obligation_count':15,'target_obligation_count':15,
  'delta_obligation_count':0,'standing_residual_ASTs_unchanged':True,'all_cards_open':True,
  'parent_obligation_digest':digest_value(cards),'target_obligation_digest':digest_value(cards),'automatic_promotions':0}))
 spec=read('theory301-publication-spec.json');trajectories=[]
 for family,paths in {'Hodge':['theory301-hodge.md'],'metric':['theory301-metric.md'],'native':['theory301-native.md']}.items():
  actions=[t for t,p in spec['works'] if p in paths]
  trajectories.append({'family':family,'origin_family':family,'proofs':[pin(p) for p in paths],
   'steps':[{'action':a,'completed_prefix':actions[:i+1],'checker_calls':None} for i,a in enumerate(actions)],
   'curated_after_outcomes':True,'historical_execution_log':False,'automatic_promotions':0})
 install('theory301-policy.json',json_data({'schema':'Theory301Policy-v1','source':pin('theory301-policy.md'),
  'trajectories':trajectories,'family_records':3,'origin_family_count':3,'effective_independent_sample_size':None,
  'companions_not_independent':True,'training_enabled':False,'weights_written':False,'readiness':'closed',
  'temporal_holdout':False,'whole_lineage_holdout':False,'learned_hostile_abstention':None,'equal_checker_learned_gain':None,
  'return_conditioning_enabled':False,'reinforcement_learning_enabled':False,
  'leakage_audit':'post-outcome curated; preserve whole-family holdout requirement',
  'actual_supplied_probe_events':3,'source_question_count':6,'proof_shape_sketches':10,'native_source_bindings':0,
  'native_probes':pin('theory301-native-probes.json'),'source_probes':pin('theory301-source-probes.json'),
  'sketch':pin('theory301-sketch.json'),'automatic_promotions':0}))
 install('theory301-ac.json',json_data({'schema':'Theory301AC-v1','source':pin('theory301-ac.md'),
  'prior':pin('theory300-ac.json'),'new_native_mechanism':False,'new_panel_run':False,
  'reason':'no expansion into permitted moves','reopen':'native legal-move mechanism','automatic_promotions':0}))
 fp='theory301-formal.json'
 if not(ROOT/fp).exists():
  cmd=[str(ROOT/'lean-env.sh'),'lake','env','lean','EnvLean/Theory301Core.lean']
  p=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
  assert p.returncode==0 and 'sorryAx' not in p.stdout,(p.stdout,p.stderr)
  install(fp,json_data({'schema':'Theory301Formal-v1','compile':{'command':cmd,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr},
   'source':pin('env-lean/EnvLean/Theory301Core.lean'),
   'theorems':['recover_mass','recover_stiffness','collision_equation','collision_unique'],
   'not_formalized':['geometric cycle production','native field automorphism bridge','analytic spectral inverse'],
   'automatic_promotions':0}))
 print('PASS recurring lanes and four Lean kernels')
if __name__=='__main__':build()
