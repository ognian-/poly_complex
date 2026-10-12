"""Freeze conditioned runtime questions before admitted public execution."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 if isinstance(p,dict):
  x=pin(p['path']);assert x['bytes']==p['bytes'] and x['sha256']==p['sha256'];p=p['path']
 return json.loads((ROOT/p).read_text())
def write(p,d):
 assert not p.exists(),p;p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
groups={
 't384-halfgamma':('original-Gamma-diffusion','Half integer Gamma independent normal fair bit rejection Fisher observer'),
 't384-angular':('original-RDIC-metric','Original angular RDIC finite amplitude noncommuting corner'),
 't384-dirac':('original-RDIC-metric','Original sine half cell finite Dirac commutator metric CP return'),
 't384-cir':('original-Gamma-diffusion','CIR scale normalized marked excursion height local time intensity'),
 't384-contact':('contact-spectral','Contact spectral joint central label energy distribution gap'),
 't384-thorin':('original-Thorin-law','Original positive Thorin u1 cut density Mellin mean'),
 't384-stein':('original-Thorin-law','Thorin independent producer damped Stein PSD local composition'),
 't384-history':('EML-source376-projective','Source376 retained history conditional finite prefix Gamma law'),
 't384-sixary':('cubical-coherence','Sixth ordered integral cubical coalgebra power comparison'),
 't384-exterior-third':('integral-exterior-syzygies','Third integral exterior syzygy full kernel unimodular coupled relation'),
 't384-validator':('EML-source376-projective','Source376 complete seven rule instruction validator projective branch'),
 't384-overlap':('EML-source376-projective','Source376 legal branch prefix overlap nonlinear projective chart jets'),
 't384-proper-rees':('supported-Rees','Proper resolved elliptic Rees degeneration reducible fibre response'),
 't384-character-energy':('cellular-character-energy','Cellular local system character weighted entropy energy'),
 't384-cm-roos':('supersingular-Nygaard','Supersingular CM finite Witt Roos inverse Frobenius solution')}
paths=['review-analytic/reviewed-service-contracts-v1.json','review-integral/reviewed-service-contracts-v1.json','geometry/proposed-checked-services-v1.json','root/prismatic/candidate-service-v1.json']
families=[];cases=[];sources=[]
for p in paths:
 p='campaign-code/theory384/'+p;d=read(p);sources.append(pin(p))
 for s in d.get('services',[d]):
  key=s.get('id',s.get('service_id'));group,desc=groups[key]
  families.append(dict(id=key,canonical_family=group,description=desc,input_schema=s['input_schema'],output_schema=s['output_schema'],prospective_implementation=pin(s['implementation']['path'])))
  for role in ['positive','changed','hostile']:
   ref=s.get(role+'_input',s.get(role+'_example'));data=read(ref);out=HERE/'inputs'/(key+'--'+role+'.json');write(out,data)
   cases.append(dict(id=key+'--'+role,service=key,canonical_family=group,role=role,question=desc,input=pin(out),inherited_fixture=pin(ref['path']),expected_status='guard-rejected'if role=='hostile'else'checked',expected_terminal='invalid'if role=='hostile'else'validated'))
def positive(k):return read(next(c['input']for c in cases if c['service']==k and c['role']=='positive'))
def extra(key,role,d,terminal='useful-partial'):
 out=HERE/'inputs'/(key+'--'+role+'.json');write(out,d);group,desc=groups[key];cases.append(dict(id=key+'--'+role,service=key,canonical_family=group,role=role,question=desc,input=pin(out),expected_status='checked',expected_terminal=terminal))
d=positive('t384-halfgamma');d['attempts']=1;d['prefixes']=[[0]*len(d['prefixes'][0])];extra('t384-halfgamma','prefix-stop',d)
d=positive('t384-angular');d['q']='10';extra('t384-angular','threshold-partial',d)
d=positive('t384-stein');p=d['producer'];p['attempts']=1;p['left_prefixes']=[[0,0,0]];p['right_prefixes']=[[0,0,0]];extra('t384-stein','nested-producer-stop',d)
out=HERE/'inputs/missing-native-producer--hostile.json';write(out,dict(schema='UnsuppliedNativeGeometricH1Source-v1',source_maps=None,target='four rational geometric H1 factors'))
cases.append(dict(id='missing-native-producer--hostile',service=None,canonical_family='missing-native-producer-control',role='hostile-native',question='Construct missing rational geometric H1 maps with native composition',input=pin(out),expected_status='bounded-no-path',expected_terminal='bounded-no-path'))
b=read('theory384-baseline.json')
write(HERE/'case-freeze-v1.json',dict(schema='Theory384RuntimeProspectiveCases-v1',status='FROZEN-BEFORE-ADMITTED-PUBLIC-EXECUTION',repository_commit=b['repository_commit'],baseline=pin('theory384-baseline.json'),atlas=b['written_atlas'],grammar=b['written_grammar'],coordinates=b['coordinates'],inherited_registry=b['checked_services'],conditioned_contracts=sources,families=families,cases=cases,policies=['typed-schema-then-id','lexical-overlap-then-id'],checker_budget_per_question=2,mathematical_family_count=len(set(x['canonical_family']for x in families)),training=False,learned_model=False,automatic_promotions=0,blindness=False,fixture_independence_claimed=False,root_admission_required=True))
write(HERE/'attack-plan-v1.json',dict(schema='Theory384RuntimeAttackPlan-v1',status='PROSPECTIVE',case_freeze=pin(HERE/'case-freeze-v1.json'),public_execute_authorization='Await root admitted configuration and selected/assembly pins',per_new_service=['positive','changed','hostile','wrong schema','unknown field','literal Boolean type','original byte budget overflow'],cross_service_transport=['malformed JSON','floating integer','duplicate schema invalid then valid','duplicate schema valid then invalid','nonfinite number','1500-level nested array','1500-level nested valid-schema field'],partial_controls=['Half Gamma exhausted prefix budget','RDIC q10 unresolved descent','Stein nested producer prefix stops'],timeout_control='Isolated TimeoutExpired injection; no fake elapsed-time claim.',dependency_checks=['55 inherited registry objects exact prefix; no old service replay','all admitted implementation/evidence/dependency hashes','launcher chains and explicit dynamic imports','dispatcher/native policy files unchanged'],trajectory=['canonical literal receiver equivalence','ten conservative mathematical family groups','two equal-checker-budget symbolic policies','actual public CLI execution','temporal and whole-lineage learned holdouts UNSCORED','training ESS0; no model or RL'],automatic_promotions=0))
print(json.dumps(dict(cases=len(cases),services=len(families),families=len(set(x['canonical_family']for x in families)))))
