"""Append fifteen bounded service proposals; no root registry mutation."""
from pathlib import Path
from hashlib import sha256
import ast,json,re,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
A='campaign-code/theory427/analytic/';I='campaign-code/theory427/integral-history/';G='campaign-code/theory427/root/';U=str(D.relative_to(R))+'/'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;p=p.resolve();b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_text())
def put(name,value):
 p=D/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(value,indent=2)+'\n');return pin(p)
def local_import_closure(paths):
 todo=[R/p for p in paths if p.endswith('.py')];seen=set()
 while todo:
  path=todo.pop().resolve()
  if path in seen:continue
  seen.add(path)
  for n in ast.walk(ast.parse(path.read_text())):
   modules=[x.name for x in n.names]if isinstance(n,ast.Import)else([n.module]if isinstance(n,ast.ImportFrom)and n.module else[])
   for name in modules:
    relative=Path(*name.split('.')).with_suffix('.py')
    candidates=[path.parent/relative,R/'apoly'/relative]
    for child in candidates:
     if child.is_file()and child.resolve().is_relative_to(R):todo.append(child);break
 return [str(p.relative_to(R))for p in sorted(seen)]
runners=['campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh'];specs={}
def add(key,sid,child,env,positive,changed,deps,scope,evidence,maxbytes=32768,statuses=None):
 req=read(positive);codepaths=local_import_closure([child,*deps]);allpaths=list(dict.fromkeys([child,*deps,*codepaths,*(runners if env=='sage'else[])]))
 output_schema=None
 if child.startswith(A):
  output_schema={'af-energy':'Theory427AFEnergeticOutput-v1','entropy-domain':'Theory427EntropyDomainOutput-v1','gamma-prefix-cost':'Theory427GammaPrefixCostOutput-v1','octic-continuation':'Theory427OcticContinuationOutput-v1','pd-choice-map':'Theory427PDChoiceMapOutput-v1','selected-normalizer':'Theory427SelectedNormalizerOutput-v1'}[key]
 elif child.startswith(G):output_schema={'expanded-c49-observer':'Theory427ExpandedObserverResponse-v1','projected-octic-cycles':'Theory427ProjectedOcticResponse-v1','octic-signed-norm':'Theory427SignedNormResponse-v1'}[key]
 elif key=='c49-conditional-composition':output_schema='Theory427ConditionalCompositionResponse-v1'
 specs[key]=dict(id=sid,child=child,environment=env,input_schema=req['schema'],receiver=req['receiver'],child_output_schema=output_schema,max_input_bytes=maxbytes,child_timeout_seconds=190 if key=='c49-conditional-composition'else 90,accepted_child_statuses=statuses or['PASS','CHECKED-INSTANCE'],dependencies=[pin(p)for p in allpaths],scope=scope,positive=pin(positive),changed=pin(changed),evidence=[pin(p)for p in evidence],dependency_coverage='Manual runtime data/dynamic-read enumeration plus transitive local Python imports. External Python/Sage system packages are environmental dependencies, not repository mathematical evidence.')
c49deps=[G+'c49_expanded_observer_v1.py','campaign-code/theory426/root/c49_period_coordinates_v1.py','campaign-code/theory425/root/c49_old_loop_service_v1.py','campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json','campaign-code/theory425/root/ns-old-loop-saturation-output-v1.json','campaign-code/theory426/root/prym-period-A2-output-v4.json','campaign-code/theory426/root/prym-period-B54-output-v4.json',G+'expanded-prym-lattice-output-v1.json',G+'prym-even-B54-output-v1.json']
rootrows=read(G+'candidate-contracts-v1.json')['contracts']
for c in rootrows:
 key=c['id'].removeprefix('t427-').removesuffix('-checked-v1')
 deps,scope,maxb=({'expanded-c49-observer':(c49deps,'Actual saturated eight-cycle lattice, exact elliptic pushforward and three named periods. Inverse is conditional uniqueness only, existence_certified=false; no full98 operator, arbitrary enclosure provenance or original marking.',24000),'projected-octic-cycles':([G+'octic-projected-ideals-output-v1.json'],'Actual central-octic rational projected-seed fundamental cycles and full primitive polynomials. No curved-branch equations, individual-support reduction or original24/Pham comparison.',4000),'octic-signed-norm':([G+'octic-signed-norm-output-v1.json','campaign-code/theory425/root/octic-target-integral-output-v1.json'],'Literal homological A7 tensor-four rank300 target signed norm with integral preimages. No automatic cohomological basis identification, projective cover/Gysin, fourfold Smith factors or original24/Pham comparison.',12000)})[key]
 add(key,c['id'],c['code']['path'],'python',c['request']['path'],c['changed_request']['path'],deps,scope,[c['validation']['path']],maxb,['CHECKED-INSTANCE','UNIQUE-CONDITIONAL-CANDIDATE']if key=='expanded-c49-observer'else['CHECKED-INSTANCE'])
analytic_scopes={
 'af-energy':'Declared Haar-Lip seminorm versus actual81 PF/UHF Gamma-Haar/DX energy on bounded literal words. Retain form/operator-domain guards; no original geometric, Work2 or cable metric identification.',
 'entropy-domain':'Actual invariant head-diagonal centralizer with finite trace and finite tracial ancillary algebra, bounded density and L2 generator-domain log-trace hypothesis. Finite entropy/form energy alone does not imply operator-domain membership; noncentral/typeIII and physical comparisons remain.',
 'gamma-prefix-cost':'Literal retained fair-bit Gamma quantile mesh prefix and certified finite CDF comparisons; source-bit expectation only. REFINE is a useful finite-prefix partial, not rejection or nonexistence. Joint/stopped arithmetic cost and physical clock remain.',
 'octic-continuation':'Actual selected two-sheet octic period with certified one-step Taylor tail and strict derivative-observer defect. No full marked Gauss-Manin, original24/Pham or Gamma-Haar connection.',
 'pd-choice-map':'Actual F3[t,d]/d27 with J=(d9), polynomial gamma3 choice degree<=12 and invertible affine/scaling map satisfying exact operation-intertwining identity. No original95, Witt/Nygaard, filtration/polarization or singular-A comparison inferred.',
 'selected-normalizer':'Original k1,r2,b3/4 Gamma-Thorin selected law with selection shape1/2, certified positive integral and finite-cutoff tail. Other shapes, unbounded precision, complex/Fox-H continuation and physical clock remain.'}
for c in read(A+'candidate-contracts-v1.json')['contracts']:
 key=c['id'].removeprefix('t427-').removesuffix('-checked-v1');child=pin(c['code']['path'])['path'];deps=[A+'service_common_v1.py']
 if key in ['af-energy','entropy-domain']:deps+=['campaign-code/theory416/analytic/quantum_haar_v1.py']
 if key=='af-energy':deps+=[A+'entropy_domain_v1.py']
 if key=='gamma-prefix-cost':deps+=['campaign-code/theory423/analytic/gamma_quantile_v1.py']
 add(key,c['id'],child,'sage',pin(c['request']['path'])['path'],pin(c['changed_request']['path'])['path'],deps,analytic_scopes[key],[pin(c['validation']['path'])['path']],statuses=['PASS','REFINE']if key=='gamma-prefix-cost'else['PASS'])
# Changed literal integral inputs. Existing lane evidence remains byte-exact.
q=read(I+'requests/q8-changed.json');q.update(choice=-2,compact_cycle=[2,0,-1,3]);q8pos=put('unified-requests-v2/q8-original-new.json',q)['path']
q=read(I+'requests/cable-changed.json');q.update(a=[0,1],b=[0,1]);cablepos=put('unified-requests-v2/cable-zero-phase.json',q)['path']
q=read(I+'requests/boundary-mixed.json');q.update(word=['g','l','h-','g-','l'],point=[3,2,1]);boundarychanged=put('unified-requests-v2/boundary-second-word.json',q)['path']
add('signed23-filler','t427-signed23-filler-checked-v1',I+'signed23_service_v1.py','python',I+'requests/signed-0-7.json',I+'requests/signed-3-19.json',[I+'signed23-service-pins-v1.json','campaign-code/theory426/integral-history/unit_elimination_v1.py',*[I+p for p in read(I+'signed23-service-pins-v1.json')]],'Literal fixed internal23 signed-Moore homology degrees0..3; checked integral boundary filler only. No uniform module-linear homotopy, all-strand/natural/global affine or attachment comparison.',[I+'public-service-checks-v1.json'],200000)
add('original-q8-map','t427-original-q8-map-checked-v1',I+'original_q8_map_v1.py','sage',q8pos,I+'requests/q8-changed.json',['campaign-code/theory426/integral-history/q8_metric_transport_v1.py','campaign-code/theory424/integral-history/q8-integral-projection-v1.json','campaign-code/theory424/integral-history/q8-complementary-source-v1.json','campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'],'Literal punctured coordinateT4→retainedQ8T8 continuous map and compactH3 lattice retraction; all81 punctureH3 images zero. Retained metric only, no originalWork2 isometry, C49 transfer, arithmetic action or tether/175Vattachment comparison.',[I+'public-service-checks-v1.json'],4096)
add('work2-cable-map','t427-work2-cable-map-checked-v1',I+'work2_cable_map_v1.py','sage',cablepos,I+'requests/cable-changed.json',['campaign-code/theory386/integral-history/work2_metric_v1.py','campaign-code/theory384/integral-history/work2_offdiagonal_v1.py','campaign-code/theory373/integral-history/work2_generic_v1.py','campaign-code/theory414/analytic/cable-labels-output-v1.json','campaign-code/theory426/integral-history/cable-actual-potential-output-v1.json',I+'work2-two-parameter-output-v1.json'],'Actual original Work2 certified two-parameter phase cochains→fullHplus quartic-bubble domain vectors, with exact85 readout and weighted norm isometry. Retain actual potential1, endpoint domain and strictly positive orthogonal generator defect; no full generator/clock/PF-state intertwiner.',[I+'public-service-checks-v1.json'],4096)
add('postnikov-next','t427-postnikov-next-checked-v1',I+'postnikov_next_v1.py','python',I+'requests/pi4-reflect.json',I+'requests/pi4-translate.json',['apoly/theory348_integral.py'],'Finite support operations on same-X pi4 F2[Z4]^81 with actual reflection seam and translation. Written topology supplies pi4 identification/nonzero sphere restriction; checker does not construct full global5cocycle, next tower, pi5 or original V/arithmetic transfer.',[I+'public-service-checks-v1.json'],20000)
add('building-cocycle','t427-building-cocycle-checked-v1',I+'building_cocycle_v1.py','python',I+'requests/boundary-mixed.json',boundarychanged,[],'Actual unsuspended P2(Q2) original ordered g,h,l word and rational projective point, exact finite Radon-Nikodym coefficient. No invariant normal state, AF amenability transfer,373panel/fullbuilding comparison or word-order suppression.',[I+'public-service-checks-v1.json'],4096)
add('c49-conditional-composition','t427-c49-conditional-composition-checked-v1',U+'conditional_composition_v1.py','python',U+'requests/c49-new-roundtrip.json',U+'requests/c49-changed-class.json',c49deps,'Exactly two declared C49 forward/inverse nodes with exact receiver, acyclic dependencies and output/input bindings. Inverse uniqueness remains conditional and existence_certified=false; preserve all period provenance/original marking debts. No generic composition AST or native Source port.',[U+'boundary-controls-v1.json'],24000,['CHECKED-CONDITIONAL-COMPOSITION'])
assert len(specs)==15
lock=put('dependency-lock-v2.json',dict(schema='Theory427ServiceDependencies-v2',services=specs,automatic_promotions=0))
p=D/'checked_candidates_v2.py';s=p.read_text();s=re.sub("LOCK_SHA='[^']+'","LOCK_SHA='"+lock['sha256']+"'",s);p.write_text(s);impl=pin(p)
rows=[]
for key,s in specs.items():
 evidence=list(s['evidence'])
 if(D/'wrapper-guard-controls-v2.json').exists():evidence.append(pin(D/'wrapper-guard-controls-v2.json'))
 if(D/'candidate-service-checks-v2.json').exists():evidence.append(pin(D/'candidate-service-checks-v2.json'))
 rows.append(dict(id=s['id'],name='Theory427 '+key,family=key,capability='checked-instance',arguments=[key,'{input}'],implementation=impl,dependencies=[lock,*s['dependencies']],evidence=evidence,environment='python',input_schema=s['input_schema'],output_schema='Theory427CheckedCandidateResponse-v2',max_input_bytes=s['max_input_bytes'],timeout_seconds=220 if key=='c49-conditional-composition'else 120,positive=s['positive'],changed=s['changed'],guards=[s['scope'],'Exact caller schema and literal receiver; finite byte/parameter bounds, strict duplicate/nonfinite input rejection.','Declared repository dependencies and caller bytes checked before and after child execution. This is not an atomic package snapshot or A-B-A mutation-history guarantee.','Full child output, residual and guards retained. root_admission_pending is child provenance; exact root registry admission determines callable authority.'],native_source_port=False,native_composable=False,root_adjudicated=False,automatic_promotions=0))
proposal=put('candidate-service-contract-proposals-v2.json',dict(schema='Theory427CandidateServiceContracts-v2',previous_runtime_proposal=pin(D/'candidate-service-contract-proposals-v1.json'),services=rows,inherited_services_preserved=325,proposed_cumulative_services=340,additions=15,native_ports_added=0,root_adjudicated=False,automatic_promotions=0))
print(json.dumps(dict(status='CANDIDATE-ONLY',services=len(rows),lock=lock,proposal=proposal,dependency_counts={k:len(s['dependencies'])for k,s in specs.items()})))
