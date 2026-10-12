from pathlib import Path
import sys,json,copy,subprocess
from sage.all import matrix,QQ
O=Path(__file__).resolve().parent; R=O.parent/'root';sys.path.insert(0,str(R.resolve()))
from metric_profile_service_v1 import profile,encode
from chain_metric_service_v1 import cancellation
from chain_metric_profile_composition_v1 import compose
checks=[]
def test(name,fn,z,reject=False):
 try:r=fn(z)
 except (ValueError,TypeError,KeyError,IndexError,ZeroDivisionError)as e:
  assert reject,(name,str(e));checks.append(dict(name=name,status='guard-rejected-as-required',reason=str(e)));return
 assert not reject,name;checks.append(dict(name=name,status='checked',result=r));return r
p=dict(schema='ExactMetricPointsInput-v1',points=[[0,0],[2,1],[-1,3],[3,4]],metric=dict(kind='matrix',matrix=[[3,1],[1,2]]),simplices=[[0,1,2],[1,2,3],[0,1,2,3]])
r=test('fresh-nonorthogonal-rational-points',profile,p);assert r['affine_rank']==2 and r['simplices'][2]['degenerate']
T=matrix(QQ,[[1,2],[0,1]]);G=matrix(QQ,p['metric']['matrix']);U=matrix(QQ,p['points']);q=copy.deepcopy(p);q['points']=encode(U*T);q['metric']['matrix']=encode(T.inverse()*G*T.inverse().transpose());rr=test('fresh-unimodular-coordinate-change',profile,q);assert r['squared_distances']==rr['squared_distances']
test('fresh-distance-reconstruction',profile,dict(schema='ExactSquaredDistancesInput-v1',squared_distances=r['squared_distances'],simplices=p['simplices']))
for name,M in [('negative-pairing',[[0,1,1],[1,0,9],[1,9,0]]),('zero-distance-nonzero-pairing',[[0,0,1],[0,0,2],[1,2,0]]),('asymmetric',[[0,1],[2,0]])]:test(name,profile,dict(schema='ExactSquaredDistancesInput-v1',squared_distances=M,simplices=[[0,1]]),True)
for name,change in [('boolean-coordinate',lambda z:z['points'][1].__setitem__(0,True)),('float-coordinate',lambda z:z['points'][1].__setitem__(0,2.0)),('boolean-simplex',lambda z:z['simplices'][0].__setitem__(0,False)),('indefinite-fullmetric',lambda z:z['metric'].__setitem__('matrix',[[1,2],[2,1]])),('extra-authority',lambda z:z.__setitem__('native_composable',True)),('repeated-vertex',lambda z:z['simplices'].__setitem__(0,[0,0]))]:
 q=copy.deepcopy(p);change(q);test(name,profile,q,True)
D=[[0]*5 for _ in range(5)];D[0][3]=-1;D[1][3]=1;D[1][4]=-1;D[2][4]=1
c=dict(schema='IntegralUnitChainMetricInput-v1',degrees=[0,0,0,1,1],boundary=D,metric=[[str(i+1)if i==j else '0'for j in range(5)]for i in range(5)],pivot_high=3,pivot_low=1)
z=test('fresh-graded-path-unit-cancellation',cancellation,c);assert z['harmonic_dimension']==1
q=copy.deepcopy(c);q['pivot_low']=0;test('fresh-negative-pivot',cancellation,q)
cc=test('fresh-local-composition',compose,dict(schema='UnitChainMetricProfileInput-v1',chain=c,simplices=[[0,1,2],[0,1,2,3]]));assert cc['profile']['affine_rank']==3 and not cc['native_composable'];assert cc['profile']['simplices'][1]['squared_volume']==str(QQ(z['determinant_effective'])/36)
for name,change in [('nonunit-torsion',lambda z:z['boundary'][1].__setitem__(3,2)),('nonintegral-boundary',lambda z:z['boundary'][1].__setitem__(3,'1/2')),('wrong-grading',lambda z:z['degrees'].__setitem__(3,2)),('nonzero-d-square',lambda z:(z['degrees'].__setitem__(4,2),z['boundary'][1].__setitem__(4,0),z['boundary'][2].__setitem__(4,0),z['boundary'][3].__setitem__(4,1))),('cross-grade-metric',lambda z:(z['metric'][0].__setitem__(3,'1'),z['metric'][3].__setitem__(0,'1'))),('singular-metric',lambda z:z['metric'][0].__setitem__(0,'0'))]:
 q=copy.deepcopy(c);change(q);test(name,cancellation,q,True)
# CLI parser boundary has distinct coverage from mathematical functions.
cli=[('duplicate-json','{"schema":"ExactMetricPointsInput-v1","schema":"ExactMetricPointsInput-v1"}'),('nonfinite','{"schema":NaN}'),('bad-nesting','['*1100+'0'+']'*1100)]
for name,raw in cli:
 f=O/(name+'-input.json');f.write_text(raw);run=subprocess.run(['./campaign-code/theory361/run-python.sh',str(R/'metric_profile_service_v1.py'),'--input',str(f)],text=True,capture_output=True,timeout=190);assert run.returncode==2;res=json.loads(run.stdout);assert res['status']=='guard-rejected';checks.append(dict(name=name,status='guard-rejected-as-required',reason=res['reason']))
(O/'service-controls-v1.json').write_text(json.dumps(dict(schema='Theory387IndependentMetricServiceControls-v1',checks=checks,automatic_promotions=0,native_installs=0),indent=2)+'\n');print('PASS',len(checks))
