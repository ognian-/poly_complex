"""Prospective semantic receiver cases; no public call or authority mutation."""
from pathlib import Path
from datetime import datetime, timezone
import hashlib, json, subprocess
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent;C=HERE.parent

def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def write(p,x):
 assert not p.exists(),p;p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
def load(p):return json.loads((ROOT/p).read_text())
def fixture(ref):return load(ref['path'])
contracts=[]
for f in ['review-geometry/proposed-checked-services-reviewed-v1.json','review-analytic/reviewed-service-contracts-v1.json']:
 contracts.extend(load(C/f)['services'])
contracts.append(load(C/'root/nygaard/candidate-service-v1.json'))
for s,hostile in zip(load(C/'integral-history/public-services-v1.json')['services'],['fourary-hostile-power-input-v1.json','exterior-hostile-zero-input-v1.json','building-hostile-subgroup-input-v1.json']):
 contracts.append(dict(id=s['id'],name=s['scope'],input_schema=s['input_schema'],implementation=s['script_pin'],positive_example=s['positive_pin'],changed_example=s['changed_pin'],hostile_example=pin(C/'integral-history'/hostile)))
groups={'CM11-square-codim2-lattice':'CM11-retained-local','CM11-stable-etale-quotient':'CM11-retained-local','unequal-rate-Gamma':'original-Gamma-diffusion','Gamma-radial-correlation':'original-Gamma-diffusion','original-two-leg-Stein':'original-Thorin-Stein','supersingular-elliptic-Nygaard':'supersingular-Nygaard','t382-cubical-fourary':'cubical-coherence','t382-exterior-two-relation':'integral-exterior-syzygies','t382-SL3-Q2-building':'SL3-index-seven'}
families=[];cases=[]
def add(s,role,data,status='checked',terminal=None,question=None):
 p=HERE/'inputs'/(s['id']+'--'+role+'.json');write(p,data)
 cases.append(dict(id=s['id']+'--'+role,service=s['id'],canonical_family=groups.get(s['id'],'missing-native-control'),role=role,question=question or s.get('name',s['id']),input=pin(p),expected_status=status,expected_terminal=terminal or ('invalid' if status=='guard-rejected' else 'validated')))
for s in sorted(contracts,key=lambda x:x['id']):
 families.append(dict(id=s['id'],input_schema=s['input_schema'],canonical_family=groups[s['id']],description=s.get('name',s['id']),prospective_implementation=pin(s['implementation']['path'])))
 for role in ['positive','changed','hostile']:add(s,role,fixture(s[role+'_example']),'guard-rejected' if role=='hostile' else 'checked')
u=next(s for s in contracts if s['id']=='unequal-rate-Gamma');d=fixture(u['positive_example'])
partial=dict(d,shapes=['1','1'],rates=['1','9'],total='1',order=4,proposal_intervals=None,uniform_interval=None)
add(u,'partial',partial,'checked-partial','useful-partial','Preserve the exact Taylor normalizer enclosure when its positive denominator is unresolved')
add(u,'hostile-before-partial',dict(partial,proposal_intervals='malformed'),'guard-rejected',question='Reject malformed proposal even when Taylor denominator would stop early')
add(u,'refine',dict(d,uniform_interval=['0','1']),question='Retain acceptance enclosure when supplied uniform interval needs refinement')
add(u,'equal-rate',dict(d,rates=['2']*len(d['rates'])),question='Check exact tied-rate normalizer and unshifted smooth covariance Hessian')
r=next(s for s in contracts if s['id']=='Gamma-radial-correlation');d=fixture(r['positive_example'])
for a in ['1','2']:add(r,'threshold-'+a,dict(d,shape=a),question='Compare positive correlation series with exact threshold closed form')
n=dict(id='missing-native-producer',name='Construct unsupplied native Hodge H1 map')
add(n,'hostile',dict(schema='UnavailableNativeGeometricSource-v1',request='Actual Hodge surface H1 map and native composition'),'bounded-no-path','bounded-no-path')
b=load('theory382-baseline.json')
write(HERE/'case-freeze-v1.json',dict(schema='Theory382RuntimeQuestionFreeze-v1',status='FROZEN-BEFORE-PUBLIC-EXECUTION',frozen_at_utc=datetime.now(timezone.utc).isoformat(),repository_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),campaign_baseline=pin('theory382-baseline.json'),current_search=b['current_search'],inherited_registry=b['checked_services'],atlas=b['written_atlas'],grammar=b['written_grammar'],coordinates=b['coordinates'],families=families,cases=cases,policies=['typed-schema-then-id','lexical-overlap-then-id'],checker_budget_per_question=2,automatic_promotions=0,model=None,training=False,canonical_family_count=len(set(groups.values())),limitations=['Conditioned semantic fixtures; no test blindness claimed.','Two CM11 services share one family; unequal-rate and radial Gamma services conservatively share one family.','Exact schemas uniquely select a service; symbolic ordering cannot demonstrate learned ranking gain.','Direct checker duplicate rejection differs from unchanged public JSON transport.'],evaluator=pin(Path(__file__))))
print(json.dumps(dict(status='FROZEN',services=len(families),cases=len(cases),families=len(set(groups.values())))))
