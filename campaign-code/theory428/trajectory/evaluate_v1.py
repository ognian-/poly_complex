from pathlib import Path
from hashlib import sha256
import copy,json,subprocess,sys,importlib.util
D=Path(__file__).resolve().parent;R=D.parents[2]
D.joinpath('requests').mkdir(exist_ok=True)
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
rows=[]
def call(name,q,expect):
 p=D/'requests'/(name+'.json');p.write_text(json.dumps(q,indent=2)+'\n')
 c=subprocess.run([sys.executable,'-B',str(D/'actual_maps_v1.py'),str(p)],capture_output=True,text=True,check=True)
 op=D/'requests'/(name+'-output.json');op.write_text(c.stdout);x=json.loads(c.stdout)
 assert x['status']==expect,(name,x)
 rows.append(dict(id=name,expected=expect,result=x['status'],request=pin(p),output=pin(op),family='actual-C49-geometric-maps',independent_example=False));return x
base=dict(schema='Theory428ActualMapGraph-v1',receiver='actual-C49-positive-complex-integral98-Theory424',input_vector=['1']+['0']*97,nodes=[dict(id=0,action='project',source='input'),dict(id=1,action='push',source=0)],output=1,budget=dict(checker_calls=2,primitive_operations=9800),claim='evaluate-actual-map-composition')
a=call('project-push',base,'PASS')
sat=json.load(open(R/'campaign-code/theory427/root/expanded-prym-lattice-output-v1.json'))['saturated_basis']
b=copy.deepcopy(base);b['input_vector']=[str(x)for x in sat[0]];out=call('changed-observed-cycle',b,'PASS')
c=copy.deepcopy(base);c['nodes'].append(dict(id=2,action='transfer',source=1));c['output']=2;c['budget']=dict(checker_calls=3,primitive_operations=9996);call('retained-transfer',c,'PASS')
# Equal-child-checker/primitive-budget symbolic baseline, invoking actual children.
sp=importlib.util.spec_from_file_location('map428',R/'campaign-code/theory428/root/c49_geometric_maps_service_v1.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m)
def child(op,v):return m.execute(dict(schema='Theory428C49GeometricMapRequest-v1',receiver=base['receiver'],operation=op,vector=v,claim='evaluate-declared-geometric-map'))
p=child('algebraic-envelope-projector',base['input_vector']);z=child('elliptic-push',p['vector']);assert a['output']==z
baseline=dict(checker_calls=2,primitive_operations=9800,output=z,equals_typed_result=True,learned_ranking_used=False)
(D/'symbolic-baseline-v1.json').write_text(json.dumps(baseline,indent=2)+'\n')
attacks=[]
def add(name,fn):
 q=copy.deepcopy(base);fn(q);attacks.append((name,q))
add('wrong-original-receiver',lambda q:q.update(receiver='original-object84'))
add('wrong-H3-variance',lambda q:q.update(receiver='actual-C49-cohomology98'))
add('assert-existence',lambda q:q.update(claim='certify-inverse-existence'))
add('unknown-action',lambda q:q['nodes'][0].update(action='all-Hodge-cycles'))
add('cycle',lambda q:q['nodes'][0].update(source=1))
add('duplicate-node',lambda q:q['nodes'][1].update(id=0))
add('boolean-node',lambda q:q['nodes'][0].update(id=False))
add('boolean-source',lambda q:q['nodes'][1].update(source=False))
add('wrong-domain',lambda q:q['nodes'][0].update(action='transfer'))
add('undeclared-output',lambda q:q.update(output=3))
add('boolean-output',lambda q:q.update(output=True))
add('checker-budget',lambda q:q['budget'].update(checker_calls=1))
add('primitive-budget',lambda q:q['budget'].update(primitive_operations=9799))
add('boolean-budget',lambda q:q['budget'].update(checker_calls=True))
add('noncanonical-rational',lambda q:q['input_vector'].__setitem__(0,'2/2'))
add('boolean-coordinate',lambda q:q['input_vector'].__setitem__(0,True))
add('too-many-nodes',lambda q:q.update(nodes=q['nodes']*3))
add('missing-input',lambda q:q.pop('input_vector'))
add('extra-claim',lambda q:q.update(native=True))
for name,q in attacks:call(name,q,'REFUSED')
# Actual temporal request has another declared schema and an older action contract.
temporal_path=R/'campaign-code/theory427/root/service-requests/c49_expanded_observer-positive-request-v1.json'
call('temporal427-contract-not-inferred',json.load(open(temporal_path)),'REFUSED')
lineages=[('integral-original-affine-Q8',R/'campaign-code/theory428/integral-history/requests/affine-valid.json'),('analytic-selected-fractional-Gamma',R/'campaign-code/theory428/analytic/selected-fractional-request-v1.json')]
for family,p in lineages:
 call('whole-lineage-'+family,json.load(open(p)),'REFUSED')
 rows[-1]['family']=family;rows[-1]['independent_example']=False;rows[-1]['scope']='Outside this literal C49 action language; abstention is a type boundary, not demonstrated learned generalization.'
summary=dict(schema='Theory428ActualMapTrajectoryEvaluation-v1',status='PASS',proposal=pin(R/'campaign-code/theory428/root/trajectory-composition-proposal-v1.json'),implementation=pin(D/'actual_maps_v1.py'),pins=pin(D/'implementation-pins-v1.json'),trajectories=rows,symbolic_baseline=pin(D/'symbolic-baseline-v1.json'),new_mathematical_families=1,positive_variants=3,effective_training_sample_size=0,training=False,readiness_gate=False,learned_gain_claim=False,temporal_holdout='Prior427 same-lineage contract is retained and refused by this different literal interface; not an independent mathematical family.',whole_lineage_holdouts='Two actual non-C49 requests are rejected by receiver/type guards; no learned generalization claimed.',hostile_abstention=sum(r['result']=='REFUSED'for r in rows),useful_partial='C49 rank30 rational projector output can be retained before elliptic push; integrality flag and missing original marking remain.',leakage_audit='No training or ranking fitted. Three positive vectors/graphs are one C49 construction family, and frozen427 is the same lineage. Whole-lineage unsupported inputs are boundary controls, not positive independent training examples.',reopening='Add a reviewed actual receiver comparison before expanding action language; source proximity or matching dimensions cannot enable a step.',automatic_promotions=0,atlas_mutations=0,root_adjudicated=False)
(D/'evaluation-v1.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(dict(status='PASS',cases=len(rows),positive=3,refused=summary['hostile_abstention'])))
