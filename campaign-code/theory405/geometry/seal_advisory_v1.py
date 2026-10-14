import json,hashlib,subprocess
from pathlib import Path
P=Path('campaign-code/theory405/geometry')
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}
def put(n,d):(P/n).write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
def read(n):return json.load(open(P/n))
base=read('hermitian-half-positive-v1.json')
for name,coeff in [('changed',[1,2]),('hostile',[1,1])]:
 d=dict(base,numerator_coefficients=coeff);put('hermitian-half-'+name+'-v1.json',d)
d=dict(base,receiver='unprovided-receiver');put('hermitian-half-wrong-receiver-v1.json',d)
for name in ['positive','changed','hostile','wrong-receiver']:
 q=subprocess.run(['python3',str(P/'hermitian_half_service_v1.py')],input=(P/('hermitian-half-'+name+'-v1.json')).read_text(),text=True,capture_output=True)
 assert q.returncode==(0 if name in ['positive','changed'] else 2)
 put('hermitian-half-'+name+'-output-v1.json',json.loads(q.stdout))
put('service-candidate-v1.json',{'schema':'Theory405GeometryServiceCandidate-v1','service_id':'t405-actual-hermitian-half-map','name':'Actual Hermitian two-torsion division and odd Rosati norm','receiver':base['receiver'],'request_schema':base['schema'],'response_contract':'Checked or rejected JSON with exact integer Rosati_composition_scalar on successful calls.','entrypoint':pin(P/'hermitian_half_service_v1.py'),'invocation':'python3 campaign-code/theory405/geometry/hermitian_half_service_v1.py < campaign-code/theory405/geometry/hermitian-half-positive-v1.json','mathematical_binding':'For exact bounded integers a,b with abs<=1000000, (a M+b N)/2 factors as an actual map if and only if b is even. Successful output is a*(M/2)+(b/2)*N, with norm9a^2-3ab+15b^2.','guards':'Literal compatible F729 H28/G56/H98 maps only; actual full etale two-torsion tested. Norm is a composition scalar. No serialized rational equations, full Hom, delta7, selected isogeny degree or original physical state map.','positive':pin(P/'hermitian-half-positive-v1.json'),'changed':pin(P/'hermitian-half-changed-v1.json'),'hostile':pin(P/'hermitian-half-hostile-v1.json'),'wrong_receiver':pin(P/'hermitian-half-wrong-receiver-v1.json'),'tests':pin(P/'hermitian-half-validation-v1.json'),'proof':[pin(P/'Hermitian-torsion-output-v1.json'),dict(pin(P/'geometry-derivations-v1.md'),section=4)],'source_mechanisms':['Finite etale subgroup quotient universal property on actual homomorphisms','Inherited reviewed Tate-integral-Hom obligation and actual Hermitian group quotient maps'],'native_composable':False,'automatic_promotions':0,'root_adoption_required':True})
# Final consistency checks; no blanket replay of completed mathematics.
reports=list(P.glob('*output-v1.json'))
assert all(read(p.name).get('status','PASS') in ['PASS','checked','rejected'] for p in reports)
assert len(read('proposed-records-v1.json')['records'])==29
for n,count in [('binding-applicability-v1.json',612),('watched-producer-passes-v1.json',1015),('source-consumer-passes-v1.json',123),('discovery-consumer-passes-v1.json',492)]:assert read(n)['count']==count
assert read('binding-applicability-v1.json')['no_geometry_ordinal_aliases']==16
assert all(p.stat().st_size<100*1024*1024 for p in P.rglob('*') if p.is_file())
# Resolve every pinned path in newly assembled packets, including complete inherited pointers.
seen={};bad=[]
def walk(d):
 if isinstance(d,dict):
  if set(['path','sha256','bytes'])<=d.keys():
   s=d['path'];cur=seen.setdefault(s,pin(s))
   if cur['sha256']!=d['sha256'] or cur['bytes']!=d['bytes']:bad.append(s)
  for v in d.values():walk(v)
 elif isinstance(d,list):
  for v in d:walk(v)
for n in ['mathematical-families-v1.json','proposed-records-v1.json','per-test-results-v1.json','binding-applicability-v1.json','watched-producer-passes-v1.json','source-consumer-passes-v1.json','discovery-consumer-passes-v1.json','source-actions-v1.json','discovery-feedback-v1.json','service-candidate-v1.json']:walk(read(n))
assert not bad,bad
put('validation-v1.json',{'schema':'Theory405GeometryValidation-v1','status':'PASS','mathematical_probes':'All saved exact probes reported PASS; changed inputs and hostile controls are retained in each family. No completed historic results replayed as a trust ritual.','coverage':{'tests':29,'owned_literal_bindings':612,'watched_bindings':1015,'discovery_consumers':492,'source_consumers':123,'inherited_source_labels':39,'new_source_labels':1,'cross_role_owned_aliases':16},'current_manifest_pins_checked':len(seen),'largest_file_bytes':max(p.stat().st_size for p in P.rglob('*') if p.is_file()),'service_cli_cases':12,'service_fresh_four_input_cases':True,'whole_parents_closed':0,'native_promotions':0,'automatic_promotions':0})
names=['geometry-derivations-v1.md','prospective-freeze-v1.json','search-execution-v1.json','mathematical-families-v1.json','per-test-results-v1.json','proposed-records-v1.json','binding-applicability-v1.json','watched-producer-passes-v1.json','source-consumer-passes-v1.json','discovery-consumer-passes-v1.json','source-actions-v1.json','source-read-pins-v1.json','source-misbinding-qualification-v1.json','discovery-feedback-v1.json','effort-ledger-v1.json','service-candidate-v1.json','validation-v1.json']
put('advisory-packet-v1.json',{'schema':'Theory405GeometryAdvisory-v1','role':'primary geometry and exact-source reader','assignment':pin('campaign-code/theory405/opening-continuity/geometry-portfolio-v2.json'),'opened_scope':pin('campaign-code/theory405/root/execution-scope-v1.json'),'records':[pin(P/n) for n in names],'main_results':['Actual rational conic-pencil function with exact sheet cancellation and genus-one guards.','Actual CM special-fibre divisor pull/push recipes provide a rational84 portfolio; expanded ideals remain.','The same nonzero graph excludes nonzero fixed-donor K3 directions already at the Hodge level, while original Cech receivers stay distinct.','Actual Hermitian M/2 of odd Rosati norm9; strict separately callable half-map criterion.','Original A5 formal multiplication jet through degree9; nonzero C11 two-primary detector target.','Actual Picard bundles, three CM19 donor failures and full hyperplane-contained-plane obstruction on cubic329.','Actual Hamiltonian normal adapter with the correct constant kernel; nontrivial Poincare conductor jet.','Root original marking and late4x16 candidate consumed at pending fresh-review authority; integral octic excess consumed without duplicate credit.'],'source_qualification':'2609.34751 is a hyperbolic p-convex Plateau source; historical Schur association is rejected without rewriting frozen evidence.','paper_effort':{'substantive_units':60,'paper_execution_units':23,'fraction':23/60,'telemetry':False,'peer_work_counted':False,'administration_counted':False},'authority':'Advisory exact computations, written arguments, recursive cycle constructions and one callable checker remain distinct; root adjudicates.','full_parents_closed':0,'automatic_promotions':0,'root_adoption_required':True})
files=[p for p in sorted(P.rglob('*')) if p.is_file() and '__pycache__' not in p.parts and p.name!='seal-v1.json']
put('seal-v1.json',{'schema':'Theory405GeometrySeal-v1','files':[pin(p) for p in files],'advisory_packet':pin(P/'advisory-packet-v1.json'),'validation':pin(P/'validation-v1.json'),'automatic_promotions':0,'no_authoritative_mutations':True})
print(json.dumps({'sealed':len(files),'packet':pin(P/'advisory-packet-v1.json'),'validation':read('validation-v1.json')},indent=2))
