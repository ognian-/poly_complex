from pathlib import Path
import json,hashlib,subprocess,copy,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];Q=D/'requests';Q.mkdir(exist_ok=True)
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
deps=['campaign-code/theory432/root/pham_cycle_constructor_v1.py','campaign-code/theory430/root/plane_pairing_inverse_v1.py','campaign-code/theory432/root/pham-integral-constructor-v1.md']
(D/'implementation-pins-v1.json').write_text(json.dumps(dict(dependencies=list(map(pin,deps))),indent=2)+'\n')
base=dict(schema='Theory432PhamPipelineInput-v1',receiver='actual-central-octic-DS-Pham-fixed512',pham_input=json.loads((ROOT/'campaign-code/theory432/root/requests/pham-plane-origin-v1.json').read_bytes()),checker_budget=2,coefficient_requirement='signed')
cases=[('positive',base,'PASS')]
for n in ['plane-edge','signed-integral','rational']:
 o=copy.deepcopy(base);o['pham_input']=json.loads((ROOT/f'campaign-code/theory432/root/requests/pham-{n}-v1.json').read_bytes());cases.append((n,o,'PASS'))
for name,changes,want in [('partial-budget',dict(checker_budget=1),'REFINE'),('whole-lineage-CM15',dict(receiver='original-CM15-tensor'),'REFUSED'),('bool-budget',dict(checker_budget=True),'REFUSED'),('extra',dict(original24=True),'REFUSED')]:
 o=copy.deepcopy(base);o.update(changes);cases.append((name,o,want))
o=copy.deepcopy(cases[2][1]);o['coefficient_requirement']='effective';cases.append(('partial-effectivity',o,'REFINE'))
for name in ['outside-unsampled','degree-congruence','original24']:
 o=copy.deepcopy(base);o['pham_input']=json.loads((ROOT/f'campaign-code/theory432/root/requests/pham-hostile-{name}-v1.json').read_bytes());cases.append((name,o,'REFUSED'))
cases.append(('temporal431-DGR',json.loads((ROOT/'campaign-code/theory431/trajectory/requests/positive.json').read_bytes()),'REFUSED'))
rows=[]
for name,o,want in cases:
 p=Q/(name+'-v1.json');p.write_text(json.dumps(o)+'\n');start=time.monotonic()
 cp=subprocess.run(['python3',str(D/'pham_pipeline_v1.py'),str(p)],capture_output=True,text=True,timeout=60);assert cp.returncode==0,(name,cp.stderr)
 out=json.loads(cp.stdout);assert out['status']==want,(name,out.get('reason'));(D/(name+'-output-v1.json')).write_text(cp.stdout)
 rows.append(dict(name=name,status=want,checker_calls=out.get('checker_calls',0),seconds=time.monotonic()-start,request=pin(str(p.relative_to(ROOT)))))
# Actually invoke the same two children directly under an equal checker budget.
import sys
sys.path.insert(0,str(D));from pham_pipeline_v1 import load
a=load('directpham','campaign-code/theory432/root/pham_cycle_constructor_v1.py').execute(base['pham_input'])
positive=json.loads((D/'positive-output-v1.json').read_bytes())
b=load('directplane','campaign-code/theory430/root/plane_pairing_inverse_v1.py').execute(positive['children'][1]['request'])
assert a==positive['output']and b==positive['children'][1]['result']
out=dict(schema='Theory432TrajectoryEvaluation-v1',status='PASS',rows=rows,positive=4,useful_partial=2,hostile=7,equal_checker_budget=dict(typed=2,symbolic_direct=2,actual_outputs_equal=True,learned_gain_claimed=False),holdouts=dict(temporal='Frozen431 actualDGR request refused',whole_lineage='CM15 refused; no positive heldout generalization'),family_count=1,effective_independent_training_samples=0,training=False,reinforcement_learning_readiness=False,leakage_audit='All plane labels and coefficient variants are one mathematical family, no independent training examples.',reopening='Actual original24/Pham comparison, retained marked transport or an independently proved new cycle producer.',automatic_promotions=0,native_composable=False)
(D/'evaluation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(rows))
