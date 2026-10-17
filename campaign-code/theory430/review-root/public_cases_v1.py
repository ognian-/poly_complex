"""Reviewer-created changed inputs and public boundary checks, no producer edits."""
from pathlib import Path
from fractions import Fraction as F
import subprocess,json,hashlib,itertools,math
D=Path(__file__).resolve().parent;ROOT=D.parents[2];records=[]
def mm(A,B):return [[sum(x*y for x,y in zip(a,b))for b in zip(*B)]for a in A]
def tr(A):return list(map(list,zip(*A)))
def call(label,program,obj,expect):
 p=D/(label+'-request-v1.json');p.write_text(json.dumps(obj,indent=2)+'\n')
 r=subprocess.run(['python',str(ROOT/program),str(p)],capture_output=True,text=True)
 (D/(label+'-stdout-v1.json')).write_text(r.stdout);(D/(label+'-stderr-v1.txt')).write_text(r.stderr)
 try:z=json.loads(r.stdout)
 except Exception:raise AssertionError((label,r.returncode,r.stdout,r.stderr))
 assert z['status']==expect,(label,z)
 records.append(dict(label=label,status=z['status'],exit_code=r.returncode,request_path=str(p.relative_to(ROOT)),program=program));return z
MFILE=ROOT/'campaign-code/theory430/root/cm3-curve-maps-output-v1.json';m=json.loads(MFILE.read_bytes());T=[[int(a)for a in r]for r in m['curve_transfer']];U=[[1,1,-1,-1],[0,1,1,3],[0,-1,-2,-6],[0,1,1,4]];N=[[0,1],[-1,0]]
CM='campaign-code/theory430/root/cm3_h1_service_v1.py'
for i,coefs in enumerate([[0,1,0,0],[2,0,0,0],[1,1,2,-1],[1,-1,2,3]]):
 a,b,c,d=coefs;A=mm([[a,-b],[b,a+b]],U[:2]);B=mm([[c,-d],[d,c+d]],U[2:]);Q=[[x+y for x,y in zip(ar,br)]for ar,br in zip(A,B)];E=mm(N,Q);M=mm(T,E)
 o=call('cm-changed-%d'%i,CM,dict(schema='Theory430CM3H1Input-v1',receiver='original-CM3-to-C15-elliptic-factor',coefficients=coefs),'PASS')
 assert o['original_H1_to_JacC15']==M and o['cohomology_pullback']==tr(M)
 if i in [1,2]:assert o['elliptic_lattice_image_index']==([4,3][i-1])
for i,coefs in enumerate([[False,1,0,0],[1001,0,0,0],[0,0,0,0]]):
 call('cm-hostile-%d'%i,CM,dict(schema='Theory430CM3H1Input-v1',receiver='original-CM3-to-C15-elliptic-factor',coefficients=coefs),'REJECT')
call('cm-primitive-hostile',CM,dict(schema='Theory430CM3H1Input-v1',receiver='original-CM3-to-C15-primitive-fourfold',coefficients=[1,0,0,0]),'REJECT')
a=[1,-1,0,0,0,0,0,0];b=[1,0,-1,0,0,0,0,0];c=[1,0,0,0,0,0,0,-1]
w=[a[i]*b[j]*c[k]for i,j,k in itertools.product(range(8),repeat=3)];q=[str(64*z)for z in w]
base=dict(schema='Theory430PlanePairingInput-v1',receiver='ordered512-plane-generated-rational-class-module',s='1/3',t='-2/5',target_pairings=q)
PL='campaign-code/theory430/root/plane_pairing_inverse_v1.py'
o=call('plane-new-tensor',PL,base,'PASS');assert o['primitive'] and o['self_intersection']=='512' and len(o['cycle_terms'])==8
mixed=dict(base,target_pairings=[str(F(1,5)+F(192,7)*z)for z in w]);o=call('plane-new-mixed',PL,mixed,'PASS');assert not o['primitive'] and o['ambient_h_squared_coefficient']=='1/5' and F(o['self_intersection'])==F(8,25)+F(4608,49)
outside=dict(base,target_pairings=['1']+['0']*511);call('plane-new-outside',PL,outside,'REJECT')
call('plane-singular-domain',PL,dict(base,s='2'),'REJECT')
PIPE='campaign-code/theory430/trajectory/plane_pipeline_v1.py';pipe=dict(base,schema='Theory430PlanePipelineInput-v1',action_kind='fiber-automorphism',word=['r-invert','q-i'],checker_budget=2)
o=call('pipeline-new-fiber',PIPE,pipe,'PASS');assert o['checker_calls']==2 and o['output']['self_intersection']=='512'
o=call('pipeline-new-field',PIPE,dict(pipe,action_kind='root-field-monodromy',word=['r-i','q-invert']),'PASS');assert o['output']['self_intersection']=='512' and o['output']['full_parameter_path_certified'] is False
partial=dict(pipe,target_pairings=mixed['target_pairings']);o=call('pipeline-useful-partial-boundary',PIPE,partial,'REFUSED');assert 'children'not in o
call('pipeline-budget-hostile',PIPE,dict(pipe,checker_budget=True),'REFUSED')
out=dict(schema='Theory430IndependentPublicCases-v1',status='PASS',cases=records,count=len(records),useful_partial_qualification='The pipeline REFUSED output does not carry first-stage artifacts. The first-stage constructor is separately callable and was accepted for the same mixed input; any retained useful partial is an evaluator fallback receipt, not the pipeline return object.',automatic_promotions=0,native_authority=False)
(D/'public-cases-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(records),'reviewer-created public inputs')
