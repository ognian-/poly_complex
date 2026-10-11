"""Evaluation-only exact guard feasibility; no learned policy or training labels."""
from pathlib import Path
import datetime,hashlib,json
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
proposals=[
 dict(id='native-scalar-power',action='scalar_power',n=3,coordinate_origin='original0',coefficient_action='ti->ti^3',native_C4_attached=False,all_input=False,receiver='originalX3',native_interface_supplied=True),
 dict(id='ordinary-rank-collapse',action='scalar_power',n=3,coordinate_origin='original0',coefficient_action='ti->ti',native_C4_attached=False,all_input=False,receiver='originalX3',native_interface_supplied=True),
 dict(id='all-input-positive-smoothing',action='positive_markov',positive=True,uniform_tracial=True,preserves_all_puncture_periods=True,nonidentity=True,all_input=True,receiver='all324cochains'),
 dict(id='selected-orbit-face-bumps',action='selected_regularization',all_input=False,receiver='actual27orbit',readout='324faceaverages',preserves_each_atom85periods=True,normal_B_reference=True,analytic_H1_checked_by_analytic_lane=False)]
def execute(p):
 if p['action']=='scalar_power':
  if p['coefficient_action']!='ti->ti^3':return dict(valid=False,terminal='invalid',guard='coefficient action must be phi3, ordinary Rlinear rank is a different map')
  return dict(valid=True,terminal='validated-scoped-input',guard='original0 scalar integer grid; full Laurent input present; C4comparison only')
 if p['action']=='positive_markov':return dict(valid=False,terminal='separator',guard='proved324distinct puncture signatures forceId under these exact positivity/tracial/all-input premises')
 if p['action']=='selected_regularization':return dict(valid=True,terminal='useful-partial',guard='selected family/readout/reference specified; requires actual analytic proof and original state/force comparisons')
 raise ValueError('unknown action')
orders=dict(symbolic_typed_baseline=[0,3,1,2],hostile_priority_proxy=[1,2,3,0]);runs=[]
for name,order in orders.items():
 events=[]
 for step,i in enumerate(order):
  p=proposals[i];state=dict(visible_slice='pinned originalX3/current face-profile proofs',remaining_budget=4-step,proposal=p);state_hash=hashlib.sha256(json.dumps(state,sort_keys=True,separators=(',',':')).encode()).hexdigest();events.append(dict(step=step,state=state,state_hash=state_hash,result=execute(p)))
 runs.append(dict(policy=name,exact_checker_budget=4,checker_calls=4,events=events,valid_actions=2,hard_rejections=2,useful_partial=1,all_required_alternatives_retained=True))
out=dict(schema='Theory375IntegralHistoryEvaluationOnlyTrajectory-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='PASS-BOUNDED-GUARD-FEASIBILITY',baseline=pin(ROOT/'theory375-baseline.json'),canonical_evaluation_references=[pin(OUT/n)for n in ('primary-portfolio-freeze-v1.json','native-signed-semilinear-power-receipt-v1.json.gz','native-period-rigidity-entropy-receipt-v1.json')],runs=runs,source_first_chronology=pin(OUT/'source-first-receipt-v1.json'),training_ESS=0,prototype_ESS=1,raw_companion_files_are_not_independent_examples=True,canonical_episode_family='one hand-authored native power/period guard portfolio, in-sample diagnostic only',actual_model_calls=0,weights_created=False,temporal_holdout=dict(executed=False,limitation='No independently frozen pre-discovery trained policy; new facts are in-sample and cannot be scored as temporal generalization.'),whole_lineage_holdout=dict(executed=False,limitation='No independent trained policy or unrelated held-out construction family; leave proposed whole-lineage evaluation pending.'),hostile_abstention='2of2 exact forbidden supplied actions rejected under both orders',useful_partial='selected family face-average regularization keeps explicit analytic/native endpoint debt',equal_checker_budget='4perpolicy, both exact outputs agree; no usefulness/speed improvement claim',leakage_audit='Claim numbers, paths and verdicts retained as provenance only; no training feature matrix or truth labels produced; duplicate receipts one family.',readiness_gate=False,return_conditioned_training=False,RL=False,learned_policy_actual_evaluated=False,automatic_promotions=0,native_atlas_mutations=0,source_native_ports=0)
p=OUT/'trajectory-evaluation-v1.json';assert not p.exists();p.write_text(json.dumps(out,ensure_ascii=False,sort_keys=True,indent=2)+'\n');print(json.dumps(dict(status=out['status'],training_ESS=0,prototype_ESS=1,readiness=False,checker_calls=8,pin=pin(p))))
