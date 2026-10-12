"""Freeze conditioned questions before root-admitted public execution."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
def pin(p):
 p=Path(p);p=p if p.is_absolute()else ROOT/p;b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def read(p):
 if isinstance(p,dict):assert pin(p['path'])==p;p=p['path']
 return json.loads((ROOT/p).read_text())
def write(p,d):
 assert not p.exists(),p;p.parent.mkdir(exist_ok=True,parents=True);p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
groups={
 't383-erlang':('original-Gamma-diffusion','Integer shape unequal rate Gamma Erlang fair bit rejection Fisher observer'),
 't383-angular':('original-RDIC-angular','Original angular finite amplitude RDIC entropy production quotient'),
 't383-higher':('original-Gamma-diffusion','Stationary CIR fraction higher degree memory hypergeometric coefficient'),
 't383-thorin':('original-Thorin-law','Original continuous Thorin u2 Stieltjes cut density central Mellin'),
 't383-independent':('original-Thorin-law','Original independent Thorin finite prefix rejection Stein observer'),
 't383-exterior-second':('integral-exterior-syzygies','Second integral exterior syzygy kernel scalar power chain comparison'),
 't383-fiveary':('cubical-coherence','Fifth ordered integral cubical coalgebra power comparison'),
 't383-building-chains':('SL3-index-seven','Seven coset SL3 integral induced coefficient building chain transport'),
 't383-eml-projective':('EML-source376-projective','Original cubic polynomial EML terms projective pair arithmetic'),
 't383-source376-branch':('EML-source376-projective','Source376 complete stack prefix projective branch inverse Jacobian'),
 't383-bar3':('CM11-retained-local','Degree three integral normalized binomial cobar scalar pullback'),
 't383-k3-product':('K3-six-line-product','Six line K3 product of curves correspondence character dimension'),
 't383-supported-rees':('supported-Rees','Pointed elliptic Weierstrass pole Rees flat family full log boundary'),
 'CM-Nygaard-inverse-Frobenius-divisors':('supersingular-Nygaard','Integral CM companion inverse Frobenius symbolic Nygaard divisors')}
paths=['review-analytic/reviewed-service-contracts-v1.json','review-integral/reviewed-service-contracts-v1.json','review-geometry/proposed-checked-services-reviewed-v1.json','review-prismatic/service-review-v1.json']
families=[];cases=[];sources=[]
for p in paths:
 p='campaign-code/theory383/'+p;d=read(p);sources.append(pin(p))
 for s in d.get('services',[d.get('contract',{})]):
  key=s.get('id',s.get('service_id'));group,desc=groups[key]
  families.append(dict(id=key,canonical_family=group,description=desc,input_schema=s['input_schema'],output_schema=s['output_schema'],prospective_implementation=s['implementation']))
  for role in ['positive','changed','hostile']:
   ref=s.get(role+'_input',s.get(role+'_example'));data=read(ref);out=HERE/'inputs'/(key+'--'+role+'.json');write(out,data)
   cases.append(dict(id=key+'--'+role,service=key,canonical_family=group,role=role,question=desc+' on the literal '+role+' receiver',input=pin(out),inherited_fixture=ref,expected_status='guard-rejected'if role=='hostile'else'checked',expected_terminal='invalid'if role=='hostile'else'validated'))
def extra(key,role,data,terminal='useful-partial'):
 out=HERE/'inputs'/(key+'--'+role+'.json');write(out,data);group,desc=groups[key]
 cases.append(dict(id=key+'--'+role,service=key,canonical_family=group,role=role,question=desc+' with retained finite approximation budget',input=pin(out),expected_status='checked',expected_terminal=terminal))
def positive(k):return read(next(c['input']for c in cases if c['service']==k and c['role']=='positive'))
d=positive('t383-erlang');d['attempts']=1;d['prefixes']=[[0]*(sum(d['shapes'])+1)];extra('t383-erlang','prefix-stop',d)
d=positive('t383-angular');d['q']=1;extra('t383-angular','low-q-partial',d)
d=positive('t383-higher');d.update(shape='1/2',degree=12,time='1/1000',terms=1);extra('t383-higher','tail-stop',d)
d=positive('t383-independent');d['attempts']=1;d['left_prefixes']=[[0,0,0]];d['right_prefixes']=[[0,0,0]];extra('t383-independent','both-prefix-stops',d)
d=positive('t383-higher');d['time']=0;extra('t383-higher','time-zero-control',d,'validated')
out=HERE/'inputs/missing-native-producer--hostile.json';write(out,dict(schema='UnsuppliedNativeGeometricH1Source-v1',source_maps=None,target='four rational geometric H1 factors'))
cases.append(dict(id='missing-native-producer--hostile',service=None,canonical_family='missing-native-producer-control',role='hostile-native',question='Construct missing rational geometric H1 maps with native composition',input=pin(out),expected_status='bounded-no-path',expected_terminal='bounded-no-path'))
b=read('theory383-baseline.json')
write(HERE/'case-freeze-v1.json',dict(schema='Theory383RuntimeProspectiveCases-v1',status='FROZEN-BEFORE-ADMITTED-PUBLIC-EXECUTION',repository_commit=b['repository_commit'],baseline=pin('theory383-baseline.json'),atlas=b['written_atlas'],grammar=b['written_grammar'],coordinates=b['coordinates'],inherited_registry=b['checked_services'],reviewed_contracts=sources,families=families,cases=cases,policies=['typed-schema-then-id','lexical-overlap-then-id'],checker_budget_per_question=2,mathematical_family_count=len(set(x['canonical_family']for x in families)),training=False,learned_model=False,automatic_promotions=0,blindness=False,fixture_independence_claimed=False,root_admission_required=True,authority_limits=['Literal prefixes do not establish physical random-source provenance.','Projective pair quotient is external; source376 allowed instruction-table membership is assumed.','Finite symbolic CM Nygaard arithmetic constructs no period-ring element or geometric adapter.','Written CP quotient is not a finite Dirac realization and has no new service.','Unchanged public canonicalizer uses last duplicate key; partial child statuses need not map to outer checked-partial.']))
write(HERE/'attack-plan-v1.json',dict(schema='Theory383RuntimeAttackPlan-v1',status='PROSPECTIVE',case_freeze=pin(HERE/'case-freeze-v1.json'),public_execute_authorization='Await root admitted configuration and selected/assembly pins',per_new_service=['positive','changed','hostile','wrong schema','unknown field','original byte budget overflow'],cross_service_transport=['malformed JSON','bool integer','floating integer','duplicate schema invalid then valid','duplicate schema valid then invalid','nonfinite number','1500-level nested array','1500-level nested valid-schema field'],partial_controls=['Erlang exhausted prefix budget','RDIC low q unresolved descent','higher-memory unresolved tail','independent Thorin both legs stopped'],timeout_control='Isolated TimeoutExpired injection only if needed; no fake elapsed-time claim.',dependency_checks=['41 inherited registry objects exact prefix','all admitted implementation/evidence/dependency hashes','launcher chain and runpy imports included','dispatcher/native policy files unchanged'],trajectory=['canonical literal receiver equivalence','conservative mathematical family grouping','two equal-checker-budget symbolic policies','actual public CLI execution','temporal and whole-lineage learned holdouts UNSCORED','training ESS0; no model or RL'],automatic_promotions=0))
print(json.dumps(dict(cases=len(cases),services=len(families),mathematical_families=len(set(x['canonical_family']for x in families)))))
