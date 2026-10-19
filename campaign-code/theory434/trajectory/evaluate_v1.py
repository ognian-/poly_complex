"""Exact newly constructed action environment; no learned promotion or training."""
import importlib.util,json,hashlib,copy,time
from pathlib import Path
D=Path(__file__).resolve().parent;R=D.parents[2];p=R/'campaign-code/theory434/root/hurwitz_service_v1.py';s=importlib.util.spec_from_file_location('h434',p);M=importlib.util.module_from_spec(s);s.loader.exec_module(M)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def digest(x):return hashlib.sha256(json.dumps(x,sort_keys=True,separators=(',',':')).encode()).hexdigest()
base=json.loads((R/'campaign-code/theory434/root/requests/hurwitz-positive.json').read_text())
freeze=dict(schema='Theory434TrajectoryQuestionFreeze-v1',question='Construct exact purebraid paths and preserve missing actualmark/Hodge obligations under bounded search.',frozen_action='adjacent pureHurwitz square plus explicit innerconjugator',model='deterministic typed symbolic breadthfirst',checker_budget=1,move_budgets=[0,1,2,3,6],dependencies=[pin(p),pin(R/'campaign-code/theory434/root/hurwitz-service-inputs-v1.json'),pin(R/'theory433-search-current-v1.json')],training=False,automatic_promotions=0)
(D/'question-freeze-v1.json').write_text(json.dumps(freeze,indent=2)+'\n')
def episode(req,budget=1):
 if type(budget)is not int or budget!=1:return dict(status='REFUSED',checker_calls=0,reason='exactcheckerbudget1')
 try:
  result=M.execute(req)
  return dict(status=result['status'],checker_calls=1,state_before=digest(req),state_after=digest(result),output=result,automatic_promotions=0)
 except(ValueError,TypeError,KeyError)as e:return dict(status='REFUSED',checker_calls=1,reason=str(e),automatic_promotions=0)
rows=[];canon=[];diameter=0
for a in range(6):
 for b in range(6):
  request=dict(base,start=a,target=b)
  got=episode(request);assert got['status']=='PASS';direct=M.execute(request);assert got['output']==direct
  diameter=max(diameter,got['output']['moves']);canon.append(dict(request=request,result=got))
  if a!=b:
   tight=episode(dict(request,max_moves=got['output']['moves']-1));assert tight['status']=='NO-PATH-WITHIN-BOUND'
   rows.append(dict(kind='shorterbudget',start=a,target=b,status=tight['status'],calls=tight['checker_calls']))
cases=[('partial-originalmark',dict(base,goal='original98-marking'),1,'PARTIAL'),('partial-Hodge',dict(base,goal='Hodge-comparison'),1,'PARTIAL'),('wrongreceiver',dict(base,receiver='original98-ribbon'),1,'REFUSED'),('booleanmove',dict(base,max_moves=True),1,'REFUSED'),('booleancheckerbudget',base,True,'REFUSED'),('extra-promotion',dict(base,promote=True),1,'REFUSED'),('coefficientfield',dict(base,coefficient_ring='Q'),1,'REFUSED'),('whole-lineage-octic',dict(base,receiver='actual-octic-generic-normal-slice'),1,'REFUSED'),('temporal433',json.loads((R/'campaign-code/theory433/root/requests/projector-positive.json').read_text()),1,'REFUSED')]
for name,req,budget,want in cases:
 got=episode(req,budget);assert got['status']==want
 (D/(name+'-output-v1.json')).write_text(json.dumps(got,indent=2)+'\n');rows.append(dict(name=name,status=want,output=pin(D/(name+'-output-v1.json'))))
(D/'canonical-trajectories-v1.json').write_text(json.dumps(dict(schema='Theory434CanonicalTrajectoryExport-v1',family='C49-pureHurwitz-topological-lattice',trajectories=canon,automatic_promotions=0),indent=2)+'\n')
result=dict(schema='Theory434TrajectoryEvaluation-v1',status='PASS',full_valid_pairs=36,strictly_insufficient_budgets=30,graph_diameter=diameter,rows=rows,equal_checker_budget={'typed_environment':1,'direct_symbolic':1,'outputs_identical_all36':True},training=False,learned_gain_claimed=False,return_conditioned_or_reinforcement_readiness=False,family_count=1,effective_independent_training_samples=0,holdouts={'temporal':'433rationalprojector request refused; negative typing holdout only','whole_lineage':'octicnormalreceiver refused; negative typing holdout only','positive_heldout_generalization':'Not measured; no independent positive family/modeltraining in this bounded experiment'},leakage_audit='All36pairs,30boundedfailures,variants and companion144deck/cup evidence are one mathematical family. Source21981 classifier Aut(G) quotient cannot label originalmarking truth. No train/test split on pair variants, no outcome-feature training.',useful_partial='Exact topological path construction retains original98mark and Hodge/deRham comparison obligations.',native_composable=False,automatic_promotions=0,canonical_export=pin(D/'canonical-trajectories-v1.json'),reopening='Independent constructionfamilies and positive temporal/wholelineage holdouts may justify supervisedranking; actualmarkedchain/Hodgeproducers strengthen currentpartialpaths.')
(D/'evaluation-v1.json').write_text(json.dumps(result,indent=2)+'\n');print('PASS36pairs; diameter',diameter)
