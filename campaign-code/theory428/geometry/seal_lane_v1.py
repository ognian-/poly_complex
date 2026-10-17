from pathlib import Path
import json,gzip,hashlib,datetime
D=Path(__file__).parent

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 p=Path(p);return json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
def save(n,x):(D/n).write_text(json.dumps(x,indent=2)+'\n')
checks=[]
for kind in ['support','octic']:
 for case in ['positive','changed','hostile']:
  version=2 if(kind,case)==('octic','changed')else 1
  p=D/f'{kind}-service-{case}-output-v{version}.json';r=read(p);assert r['status']==('REJECT'if case=='hostile'else'PASS');checks.append(dict(kind=kind,case=case,result=pin(p)))
assert read(D/'conductor-integrability-changed-m5-output-v1.json')['status']=='PASS'
assert json.loads((D/'conductor-integrability-hostile-char3-run-v1.log').read_text())['status']=='REJECT'
C=read(D/'continuity-coverage-v1.json');assert[C[k]for k in['tests','literal_bindings','source_consumers','discovery_consumers','current_discussion_consumers','completed_operands','current_qualifications']]==[26,1028,773,2857,38,75,879]
flip=read(D/'support-all-sheetflip-output-v1.json');assert flip['new_missing132_solved']==12 and flip['new_outside_current_catalogue_and132']==54
mixed=read(D/'mixed-full-component-preview-v1.json');assert mixed['generators']==9472 and mixed['multiples']==151552 and len(mixed['components'])==128 and mixed['largest']==1200
newqs=read(D/'new-persistent-questions-v1.json');assert len(newqs['rows'])==14 and all(x['status']=='pending'for x in newqs['rows'])
services=[]
for name,kind in [('original-support-deck-checked','sheetflip'),('octic-marked-class-membership-checked','octic-class')]:
 typ='support'if kind=='sheetflip'else'octic';services.append(dict(id='t428-'+name+'-v1',script=pin(D/'geometry_checked_service_v1.py'),invocation='bash campaign-code/theory361/run-python.sh campaign-code/theory428/geometry/geometry_checked_service_v1.py INPUT.json',request_kind=kind,positive_request=pin(D/f'requests/{typ}-positive-v1.json'),changed_request=pin(D/f'requests/{typ}-changed-v1.json'),hostile_request=pin(D/f'requests/{typ}-hostile-v1.json'),check_results=[x for x in checks if x['kind']==typ],native_composable=False,root_registration_required=True,automatic_promotions=0))
save('service-proposals-v1.json',dict(services=services,conductor_cli='bash campaign-code/theory361/run-python.sh campaign-code/theory428/geometry/probe_conductor_integrability_v1.py --m 5 --output NAME.json',automatic_promotions=0))
save('append-only-guard-qualifications-v1.json',dict(rows=[dict(record='octic-higher-jets-output-v1.json',historical_guard_scope='Thefinitejetmatricesalone do notproveallorders oralgebraicity.',qualification='SeparatefinitegroupedPochhammerproof establishesconstant10allorders; actualquotient/correspondenceproof establishesalgebraicity. Do notdeletefiniteguard.',proof=pin(D/'octic-constant-algebraicity-derivation-v1.md')),dict(record='moment-arity9-output-v1.json',historical_guard_scope='Afinitearity9tablealone doesnotproveallarity.',qualification='Separatereceiverobstructioncohomologyvanishing givesallarityoverQ(g); integral/g0/cyclic/Floer remainopen.',proof=pin(D/'geometry-derivations-v1.md')),dict(record='conic54-72-output-v1.json,conic69-80-output-v1.json',historical_guard_scope='Copiedlocalremainingprose maymentionanothernamedphasepair.',qualification='Togetherwith427pair49/65,thetwochanged428outputscompleteallthree namedpairs. Full14pencil/periodmarking remainsopen.'),dict(record='source-execution-manifest-v1.json',historical_guard_scope='Sourcehypotheses remainliteral.',qualification='Seven pinnedsourceapplications, onefreshcorpuspaper35071, twochangedreusedcorpuspapers23527/23941, threefresh externalprimarysources andone reusedStackscriterion. Noautomaticpromotion; applications are mathematicalfamilies, notconsumercounts.')],history_rewritten=False,automatic_promotions=0))
validation=dict(schema='Theory428GeometryAdvisoryValidation-v1',status='PASS',coverage=pin(D/'continuity-coverage-v1.json'),strict_service_checks=checks,conductor_changed=pin(D/'conductor-integrability-changed-m5-output-v1.json'),conductor_hostile=pin(D/'conductor-integrability-hostile-char3-run-v1.log'),new132_supports=12,remaining132_supports=120,full_mixed_components=128,new_broad_parent_closures=0,automatic_promotions=0)
save('validation-v1.json',validation)
# Every proposed-record and consumer evidence pin is checked, not merely counted.
def pins(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=pin(x['path']);assert all(p[k]==x[k]for k in['path','bytes','sha256']),x['path']
  else:
   for z in x.values():pins(z)
 elif isinstance(x,list):
  for z in x:pins(z)
for name in['family-results-v1.json','proposed-records-v1.json','source-execution-manifest-v1.json','service-proposals-v1.json','question-proposal-probe-feedback-v1.json','validation-v1.json']:
 pins(read(D/name))
files=[p for p in D.rglob('*')if p.is_file()and'__pycache__'not in p.parts and p.name not in['advisory-packet-v1.json','sealed-manifest-v1.json','seal-run-v1.log']];assert all(p.stat().st_size<100_000_000 for p in files)
save('sealed-manifest-v1.json',dict(schema='Theory428GeometrySealedAdvisoryFiles-v1',files=[pin(p)for p in sorted(files)],all_files_under100MB=True,automatic_promotions=0))
save('advisory-packet-v1.json',dict(schema='Theory428GeometryAdvisoryPacket-v1',status='SEALED-READY-FOR-INDEPENDENT-REVIEW',scope='All26assignedtests plusshared79/88, exact1028literalbindings,773source,2857discovery,38discussionconsumers;75completedoperands and879qualifications preserved.',proposed_records=pin(D/'proposed-records-v1.json'),full_proofs=[pin(D/'geometry-derivations-v1.md'),pin(D/'octic-constant-algebraicity-derivation-v1.md')],coverage=pin(D/'continuity-coverage-v1.json'),sources=pin(D/'source-execution-manifest-v1.json'),effort=pin(D/'effort-ledger-v1.json'),feedback=pin(D/'question-proposal-probe-feedback-v1.json'),persistent_successors=pin(D/'new-persistent-questions-v1.json'),services=pin(D/'service-proposals-v1.json'),validation=pin(D/'validation-v1.json'),guard_qualifications=pin(D/'append-only-guard-qualifications-v1.json'),file_manifest=pin(D/'sealed-manifest-v1.json'),mathematical_families=14,own_independent_families=13,peer_shared_family='prym consumesrootC49; noindependentexecutioncredit',strongest='Actual36classspan hasconstant10algebraic andcurved12=10+V2;12named132supportequations;allarityoverQ(g);everylocalconductortangentintegrates.',bounded_failures=['ExactQQbar9torsion pointevaluationunfinishedafterrationalrigidifier; no9invariantbasis.','Fullmixed128componentkernelrank notyetcomputed.','NoactualglobalCechtrace/all16directions, wholecyclic/integralFloer adapter, arbitraryfilteredcrystalline map, ororiginalmarking bridge.'],automatic_promotions=0,root_adjudicated=False,native_ports_added=0,root_integration_only=True))
print('SEALED',len(files),'files;14families(13own+1peer),26tests+79/88;12of132actualsupports')
