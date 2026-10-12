"""Freeze the independent runtime review and prospective deterministic cases."""
from pathlib import Path
from hashlib import sha256
import ast, copy, json, subprocess
R=Path(__file__).resolve().parents[3]
D=Path('campaign-code/theory389/review-runtime')
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p.relative_to(R) if p.is_absolute() else p;b=(R/p).read_bytes()
 return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,v):
 p=R/D/p;p.parent.mkdir(parents=True,exist_ok=True);b=(json.dumps(v,sort_keys=True,indent=2,allow_nan=False)+'\n').encode()
 if p.exists():assert p.read_bytes()==b,('append-only collision',p)
 else:p.write_bytes(b)
 return pin(p)
def closure(implementation,declared):
 """Conservative repository-local import closure plus literal run_path targets.

 stdlib/Sage are environmental dependencies, not claimed repository pins.
 Import paths resolve from caller, declared dependency parents, and apoly.
 """
 roots=[(R/implementation).parent,*sorted({(R/p).parent for p in declared}),R/'apoly']
 seen=set();stack=[implementation];edges=[]
 while stack:
  p=stack.pop()
  if p in seen:continue
  seen.add(p)
  tree=ast.parse((R/p).read_text())
  names=[];literals=[]
  for node in ast.walk(tree):
   if isinstance(node,ast.Import):names.extend(n.name for n in node.names)
   if isinstance(node,ast.ImportFrom) and node.module:names.append(node.module)
   if isinstance(node,ast.Constant) and isinstance(node.value,str) and node.value.endswith('.py'):
    q=R/node.value
    if q.is_file():literals.append(str(q.relative_to(R)))
  for name in names:
   rel=Path(*name.split('.')).with_suffix('.py')
   hits=[q/rel for q in [(R/p).parent,*roots] if (q/rel).is_file()]
   if hits:literals.append(str(hits[0].relative_to(R)))
  for q in sorted(set(literals)):
   edges.append([p,q]);stack.append(q)
 return sorted(seen),edges
if __name__=='__main__':
 candidates=read('campaign-code/theory389/root/service-candidates-v1.json')
 prior_path='atlas-deltas/theory388/checked-source-services-v1.json';prior=read(prior_path)
 rows=copy.deepcopy(candidates['services']);audits=[]
 for row in rows:
  implementation=row['implementation']['path'];declared=[x['path']for x in row['dependencies']]
  files,edges=closure(implementation,declared)
  missing=sorted(set(files)-set(declared)-{implementation})
  row['dependencies']=[pin(p)for p in sorted(set(declared)|set(missing))]
  audits.append(dict(service=row['id'],implementation=pin(implementation),reachable_repository_files=[pin(p)for p in files],import_edges=edges,added_dependency_pins=missing,environmental_dependencies='Python standard library; Sage environment where declared; shell launchers separately pinned.'))
 proposal=dict(schema='CheckedSourceServiceRegistry-v2',services=prior['services']+rows,previous_registry=pin(prior_path),inherited_services=155,new_services=10,receiver_qualifications=prior['receiver_qualifications'],required_qualification_service_ids=prior['required_qualification_service_ids'],root_adjudicated=False,adjudicated_by='independent-runtime-review-advisory',automatic_promotions=0)
 assert len(proposal['services'])==165 and proposal['services'][:155]==prior['services']
 freeze('proposed-registry-v1.json',proposal);freeze('dependency-closure-v1.json',dict(schema='Theory389ServiceDependencyClosure-v1',rows=audits,automatic_promotions=0))
 cfg=read('campaign-code/theory389/root/native-probes/configuration-v1.json')
 versions=[pin('search-current.json'),pin('AGENTS.md'),pin('atlas-trajectory-synthesis-protocol.md'),pin('SETUP.md'),pin(prior_path),pin('campaign-code/theory389/root/service-candidates-v1.json'),pin('campaign-code/theory389/root/native-composition-admission-v1.json'),pin('campaign-code/theory389/root/native-probes/configuration-v1.json')]
 for p in cfg['data'].values():versions.append(pin(p))
 freeze('baseline-v1.json',dict(schema='Theory389IndependentRuntimeBaseline-v1',commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),pins=versions,inherited_source_rules=427,inherited_source_interfaces=439,current_entrypoint_union=[430,440],automatic_promotions=0,scope='Actual new Euler CLI, ten candidate separately callable transports, prospective symbolic trajectory evaluation; no publication or mathematical admission.'))
 # These cases differ from the supplied positive fixtures and are frozen before
 # running the evaluation. The complete evaluator sees them: no blind claim.
 given=read('campaign-code/theory389/root/native-probes/positive-given-v1.json')
 e=copy.deepcopy(given);e[0]['value'].update(a='7/521',b='4/7',n=64,bits=128,budget=3000)
 c={'schema':'RetainedCantorChainInput-v1','depth':4,'coefficient':'Q','retained_detail':True}
 chain={'schema':'ChainCompositionCorrectionInput-v1','degrees':[0,0],'small_degrees':[0],'boundary':[['0','0'],['0','0']],'small_boundary':[['0']],'metric':[['3','1'],['1','2']],'projection':[['1','0']],'feasible_section':[['1'],['2']]}
 carry={'schema':'RetainedCarryEntropyInput-v1','depth':3,'bit_probability':'2/7','law':'two-independent-iid-bit-words'}
 cases=[]
 def add(cid,family,route,data,expected,budget=3):cases.append(dict(id=cid,family=family,route=route,literal_input=data,expected_terminal=expected,checker_budget=budget))
 add('euler-new-shapes','Euler-enclosure','Euler389',e,'validated')
 add('euler-partial-two','Euler-enclosure','Euler389',e,'useful-partial',2)
 bad=copy.deepcopy(e);bad[0]['value']['a']='0';add('euler-zero-shape','Euler-enclosure','Euler389',bad,'invalid')
 add('cantor-new-depth','retained-scale','t389-retained-cantor-chain',c,'validated',1)
 add('cantor-integral-near-match','retained-scale','t389-retained-cantor-chain',dict(c,coefficient='Z'),'invalid',1)
 add('chain-new-metric','chain-normalization','t389-chain-composition-correction',chain,'validated',1)
 bad=copy.deepcopy(chain);bad['feasible_section'][0][0]='2';add('chain-infeasible','chain-normalization','t389-chain-composition-correction',bad,'invalid',1)
 add('carry-new-law-parameter','carry-law','t389-retained-carry-entropy',carry,'validated',1)
 add('carry-undeclared-correlation','carry-law','t389-retained-carry-entropy',dict(carry,law='correlated'),'invalid',1)
 add('missing-physical-producer','physical-itinerary','missing-physical-itinerary',dict(schema='PhysicalItineraryRequest-v1',receiver='unsupplied'),'bounded-no-path',1)
 freeze('trajectory/prospective-cases-v1.json',dict(schema='Theory389ProspectiveTypedEvaluationCases-v1',cases=cases,policies=['typed-overlap','shortest-known-route'],checker_budget_per_policy=sum(c['checker_budget']for c in cases),construction_visibility='Euler explicit three-rule chain; exact literal service schemas for Cantor, chain and carry; no physical itinerary producer',blindness=False,training_performed=False,automatic_promotions=0,authority='Prospective evaluation fixtures, not manual mathematical adjudication.'))
 print(json.dumps({'status':'FROZEN','services':len(rows),'missing_dependencies':{a['service']:a['added_dependency_pins']for a in audits},'trajectory_cases':len(cases)}))
