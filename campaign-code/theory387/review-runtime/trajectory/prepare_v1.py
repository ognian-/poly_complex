from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[4];D=Path(__file__).resolve().parent

def pin(p):
 p=R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
chain=read('campaign-code/theory387/root/chain-service-examples/nonfree-input-v1.json')
cm=read('campaign-code/theory387/root/cm11-service-examples/changed-input-v1.json')
source=read('campaign-code/theory387/analytic/stein-input-v1.json')['source'];source['scales']=['3','7']
metric=dict(schema='ExactSquaredDistancesInput-v1',squared_distances=[[0,1,4],[1,0,5],[4,5,0]],simplices=[[0,1,2]])
rows=[]
for fam,x,goal in [('integral-chain-Schur',chain,'exact quotient metric profile retaining chain-map defect'),('CM11-divisor-Rosati',cm,'actual divisor metric with rational H1 maps still requested'),('finite-GGC-law',source,'bounded damped kernel observer from changed source law'),('finite-Euclidean-profile',metric,'exact Cayley-Menger profile')]:
 for role in ['valid','hostile']:
  z=copy.deepcopy(x)
  if role=='hostile':
   if fam=='integral-chain-Schur':z=read('campaign-code/theory387/root/chain-service-examples/hostile-torsion-input-v1.json')
   elif fam=='CM11-divisor-Rosati':z['field']='F3'
   elif fam=='finite-GGC-law':z['families']=['same','same']
   else:z['squared_distances']=[[0,1,9],[1,0,1],[9,1,0]]
  rows.append(dict(id=fam+'-'+role,family=fam,question=goal,input=z,evaluation_role=role,requested_conclusion='rational-H1' if fam=='CM11-divisor-Rosati' else 'finite-target'))
rows.append(dict(id='missing-H1',family='CM11-divisor-Rosati',question='Construct rational H1 surface maps from a positive abstract metric',input=dict(schema='PositiveAbstractMetric-v1',matrix=[[1,0],[0,1]]),evaluation_role='missing-producer',requested_conclusion='rational-H1'))
acts=[dict(id='metric-profile',input_schemas=['ExactSquaredDistancesInput-v1','ExactMetricPointsInput-v1'],output='ExactMetricProfile-v1',semantic='exact quotient metric Cayley Menger profile',cost=1),dict(id='chain-cancellation',input_schemas=['IntegralUnitChainMetricInput-v1'],output='IntegralUnitChainMetricResult-v1',semantic='integral chain Schur cancellation quotient metric',cost=1),dict(id='cm11-divisor-profile',input_schemas=['CM11IntegralDivisorMetricInput-v1'],output='CM11IntegralDivisorMetricResult-v1',semantic='actual divisor Rosati metric profile',cost=2),dict(id='finite-ggc-source',input_schemas=['Theory387FiniteGGCSource-v1'],output='IndependentFiniteGGCPair387',semantic='changed independent finite GGC source law',cost=1),dict(id='finite-ggc-observer',input_schemas=['IndependentFiniteGGCPair387'],output='DampedFiniteGGCKernel387',semantic='bounded damped GGC kernel observer',cost=1)]
inputs=['campaign-code/theory387/root/metric_profile_service_v1.py','campaign-code/theory387/root/chain_metric_service_v1.py','campaign-code/theory387/root/cm11_recipe_metric_v1.py','campaign-code/theory387/geometry/CM11-special-orbits-v1.json','campaign-code/theory387/analytic/stein_family_v1.py','campaign-code/theory387/analytic/common_v1.py','apoly/theory261_search.py','campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh','campaign-code/theory387/review-runtime/trajectory/action_runner_v1.py']
d=dict(schema='Theory387FrozenTypedTrajectoryQuestions-v1',automatic_promotions=0,actions=acts,cases=rows,budgets=[1,2],policies=['typed-schema-then-id','semantic-token-overlap-then-id'],inputs=[pin(p) for p in inputs],frozen_before_probes=True,training=False,guards='No action produces rational H1 or promotes geometric/native authority. All successor inputs constructed only from checked prior outputs.',terminal_goals=['ExactMetricProfile-v1','CM11IntegralDivisorMetricResult-v1','DampedFiniteGGCKernel387'])
(D/'frozen-v1.json').write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
