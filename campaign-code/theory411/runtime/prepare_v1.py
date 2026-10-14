from pathlib import Path
from hashlib import sha256
import ast,json,copy
D=Path(__file__).resolve().parent; ROOT=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def dump(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def load(p):return json.loads((ROOT/p).read_bytes())
I='campaign-code/theory411/integral-history/'; A='campaign-code/theory411/analytic/'; G='campaign-code/theory411/root/marking/'
common=[I+'partition_dispatcher_v1.py','campaign-code/theory403/root-cantor/integer_filter_v1.py','campaign-code/theory402/root/positive-retained-work2-output-v1.json','campaign-code/theory398/root/marked-flux-metric-v1.json']
seen=set();todo=['theory345_overlap']
while todo:
 n=todo.pop();p=ROOT/'apoly'/(n+'.py')
 if n in seen or not p.exists():continue
 seen.add(n)
 for x in ast.walk(ast.parse(p.read_text())):
  if isinstance(x,ast.Import):todo.extend(y.name for y in x.names)
  elif isinstance(x,ast.ImportFrom)and x.module:todo.append(x.module)
cupdeps=common+['apoly/'+n+'.py'for n in sorted(seen)]
root_candidate=load(G+'service-candidate-v1.json')
specs=[dict(family='partition',id='t411-arbitrary-partition-recorder',name='Arbitrary canonical81 partition finite recorder',entrypoint=I+'partition_recorder_v1.py',function='execute',input_schema='Theory411PartitionRecorderRequest-v1',output_schema='Theory411PartitionSevenRuleResponse-v1',max_input_bytes=16384,environment='python',dependencies=common+['campaign-code/theory407/integral-history/radix_geometry_v1.py'],positive=I+'partition-valid-0-v1.json',changed=I+'partition-valid-3-v1.json',evidence=[I+'service-candidates-v1.json',I+'derivations-v1.md'],guards=['Canonical exhaustive disjoint ordered partition of the fixed81 vertices; count0..1e6, history1..8, positive observed history or valid projection-DPP condition.','One fixed huge finite intensional machine. No unbounded arithmetic, native source action, or prescribed physical force/clock.']),dict(family='cup',id='t411-retained-cup',name='Retained-pair cubical cup and differential',entrypoint=I+'retained_cup_service_v1.py',function='execute',input_schema='Theory411RetainedCupRequest-v1',output_schema='Theory411RetainedCupResponse-v1',max_input_bytes=100000,environment='python',dependencies=cupdeps,positive=I+'retained-cup-valid-v1.json',changed=None,evidence=[I+'service-candidates-v1.json',I+'derivations-v1.md'],guards=['Actual original cubical3-skeleton only; exact imE directsum kerE pair and Q or transported-Z lattice; degrees0..3.','Scalar text length at most128; CLI bounds do not weaken the written algebraic transferred-product claim. No implicit four-cell or geometric Hodge cochain comparison.']),dict(family='normalizer',id='t411-original-selected-normalizer',name='Certified original-clock selected normalizer',entrypoint=A+'selected_normalizer_v1.py',function='evaluate',input_schema='Theory411SelectedNormalizerRequest-v1',output_schema='Theory411SelectedNormalizerOutput-v1',max_input_bytes=4096,environment='sage',dependencies=[],positive=A+'normalizer-positive-input-v1.json',changed=A+'normalizer-changed-input-v1.json',evidence=[A+'service-candidate-v1.json',A+'primary-proofs-v1.md'],guards=['Original k1,r2 clock; canonical rational2<=u<=12,0<a<=8,error1e-7..1e-2; cutoff<=4096; strict positivity and enclosure required.','The all-u,a analytic theorem is distinct from this bounded evaluator, which may reject mathematically valid inputs at its work limit.']),dict(family='principal',id=root_candidate['id'],name=root_candidate['name'],entrypoint=root_candidate['implementation']['path'],function='construct',input_schema=root_candidate['input_schema'],output_schema=root_candidate['output_schema'],max_input_bytes=20000,environment='python',dependencies=[x['path']for x in root_candidate['dependencies']],positive=root_candidate['positive_example']['path'],changed=root_candidate['changed_example']['path'],evidence=[G+'service-candidate-v1.json',G+'derivations-v1.md'],guards=root_candidate['guards'])]
for s in specs:
 s['dependencies']=[pin(p)for p in dict.fromkeys([s['entrypoint'],*s['dependencies']])]
 s['evidence']=[pin(p)for p in s['evidence']]
 dump(s['family']+'-dependencies-v1.json',{k:v for k,v in s.items()if k in['family','entrypoint','function','input_schema','output_schema','max_input_bytes','dependencies']})
 manifest=pin(D/(s['family']+'-dependencies-v1.json'))
 (D/(s['family']+'_service_v1.py')).write_text('from strict_adapter_v1 import main\nif __name__ == "__main__":\n    raise SystemExit(main('+repr(manifest['path'])+','+repr(manifest['sha256'])+'))\n')
 if s['changed'] is None:
  z=load(s['positive']);z['operation']='differential';z['right']=None;dump('requests/cup-changed-v1.json',z);s['changed']=str((D/'requests/cup-changed-v1.json').relative_to(ROOT))
 s['positive']=pin(s['positive']);s['changed']=pin(s['changed'])
 dump('requests/'+s['family']+'-positive-v1.json',json.loads((ROOT/s['positive']['path']).read_bytes()))
 dump('requests/'+s['family']+'-changed-v1.json',json.loads((ROOT/s['changed']['path']).read_bytes()))
 z=json.loads((ROOT/s['positive']['path']).read_bytes())
 if s['family']=='partition':z['partition'][0][0]=True
 elif s['family']=='cup':z['left']['pair']['coarse'][0]=True
 elif s['family']=='normalizer':z['a']='0'
 else:z['receiver']='wrong-geometric-receiver'
 dump('requests/'+s['family']+'-hostile-v1.json',z)
 s['hostile']=pin(D/('requests/'+s['family']+'-hostile-v1.json'))
 s['implementation']=pin(D/(s['family']+'_service_v1.py'));s['dependency_manifest']=manifest
 s['dependencies']=[pin(D/'strict_adapter_v1.py'),manifest,*s['dependencies']]
 s.update(capability='checked-instance',arguments=['--input','{input}'],timeout_seconds=300 if s['family']in['partition','normalizer']else 45,native_composable=False,native_source_port=False,automatic_promotions=0)
 s['guards'].extend(['Detached adapter parses request and executes entrypoint from checked bytes; transitive imports are checked before and after, without an atomic live multi-file or ABA guarantee.','Runtime verification is separate from mathematical review and root admission; no automatic promotion.'])
dump('candidate-service-contract-proposals-v1.json',dict(schema='Theory411CandidateServiceContracts-v1',automatic_promotions=0,root_adjudicated=False,mathematics_changed=False,services=specs))
dump('baseline-pins-v1.json',dict(schema='Theory411RuntimeBaseline-v1',baseline_commit='a5ae3ea7523f20d86274eebd76cefad3e62d6563',frozen_opening_commit='f1e76cd82',automatic_promotions=0,pins=[pin(p)for p in ['theory411-baseline.json','theory410-search-current-v3.json','theory410-search-manual-v3.md','campaign-code/theory411/root/execution-test-portfolio-v1.json','campaign-code/theory411/opening-continuity/root-runtime-portfolio-v1.json','campaign-code/theory410/root/reviewed-record-receiver-qualifications-v1.json']]))
print('prepared four detached services; cup import closure',len(seen))
