"""Build an advisory registry preserving the actual current exact prefix."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def write(n,x):(D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
cfg=read('search-current.json');basepath=cfg['checked_source_services']['manifest']['path'];assert basepath=='atlas-deltas/theory387/checked-source-services-v1.json'
base=read(basepath);assert len(base['services'])==134 and base['schema']=='CheckedSourceServiceRegistry-v2'
assert cfg['checked_source_services']['manifest']==pin(basepath)
rows=[];launch=[pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh')]
impl=pin('campaign-code/theory388/review-runtime/checked_adapter_v1.py')
deps={r['service']:r['files']for r in read(str((D/'dependency-closure-v1.json').relative_to(R)))['services']}
def row(sid,name,schema,pos,changed,hostile,guards,evidence,budget=4000000):
 return dict(id=sid,name=name,input_schema=schema,output_schema='Theory388ReviewedCheckedServiceResult-v1',implementation=impl,arguments=['--service',sid,'--input','{input}'],environment='sage',environment_requirements=['SageMath exact rationals/matrices and MPFI320/Arb320 intervals; SymPy where declared'],dependencies=[p for p in deps[sid]if p['path']!=impl['path']]+launch,evidence=[pin(p)for p in evidence],positive_example=pin(pos),changed_example=pin(changed),hostile_example=pin(hostile),max_input_bytes=budget,timeout_seconds=300,source_mechanisms=[name],guards=guards+['Checked invocation preserves useful partials and unresolved original receivers; no native global installation or automatic promotion.'],native_source_port=False,native_composable=False,automatic_promotions=0,capability='checked-instance',command='python3 apoly/checked_source_service_qualified.py execute '+sid+' --input PATH.json',authority='PROPOSED independently reviewed finite checked-instance contract; root admission required.')
ad={r['id']:r for r in read('campaign-code/theory388/review-analytic/service-admissions-v1.json')['services']}
for c in read('campaign-code/theory388/analytic/callable-contracts-v1.json')['contracts']:
 sid=c['id'];suffix=sid.removeprefix('t388-analytic-');a=ad[sid]
 rows.append(row(sid,'Reviewed '+suffix+' bounded receiver',c['input_sort'],c['input_example']['path'],'campaign-code/theory388/review-analytic/'+suffix+'-changed-input-v1.json','campaign-code/theory388/review-analytic/'+suffix+'-hostile-input-v1.json',[a['scope'],a['exact_domain_and_cost_guards'],a['public_limitation']],[ 'campaign-code/theory388/review-analytic/service-admissions-v1.json','campaign-code/theory388/analytic/primary-proofs-v1.md','campaign-code/theory388/review-runtime/dependency-closure-v1.json']))
rows.append(row('t388-checked-schreyer','Strict left Schreyer bounded degree3 over Q','Theory388LeftSchreyer-v1','campaign-code/theory388/review-integral/schreyer-fresh-positive-input.json','campaign-code/theory388/review-integral/schreyer-fresh-changed-input.json','campaign-code/theory388/review-integral/schreyer-hostile-boolean-coefficient-input.json',['Two independent literal integer xy/xz relations; square_ideal literal true, odd_sign integer -1, field Q; coefficients at most256bits.','Bounded degree3 Q lifts only; integral Smith/Tor comparison and higher resolutions remain separate.'],['campaign-code/theory388/review-integral/schreyer-strict-contract-review-v1.json'],100000))
rows.append(row('t388-cm11-integral-pairing','Actual CM11 norm divisor and curve pairing adapter','theory388-CM11-marked-request-v1','campaign-code/theory388/review-geometry/service-positive-input-v1.json','campaign-code/theory388/review-geometry/service-changed-input-v1.json','campaign-code/theory388/geometry/service-hostile-metric-input-v1.json',['Both actual order/curve and norm/divisor producers authenticated by digest; caller supplies the literal norm producer hash.','1..25 rows of25 literal integer coefficients bounded by1000; dependent rows return singular PSD Gram with rank.','Declared actual integral lattices only; no whole NS saturation, new geometric producer, Chow descent or native global composition.'],['campaign-code/theory388/review-geometry/service-admissions-v1.json','campaign-code/theory388/geometry/service-contract-v1.json'],100000))
for path in ['campaign-code/theory388/root/metric-service-proposals-v1.json','campaign-code/theory388/root/nilmanifold-service-proposal-v1.json']:
 for r in read(path)['services']:
  r=copy.deepcopy(r);r['evidence'].append(pin('campaign-code/theory388/review-integral/'+('nilmanifold-review-v1.json'if 'heisenberg'in r['id']else 'service-contract-review-v1.json')));rows.append(r)
for r in rows:
 r['dependencies']=list({p['path']:p for p in r['dependencies']}.values())
 for p in [r['implementation'],*r['dependencies'],*r['evidence'],r['positive_example'],r['changed_example'],r['hostile_example']]:assert p==pin(p['path']),p
x=copy.deepcopy(base);x.update(previous_registry=pin(basepath),inherited_services=134,new_services=len(rows),services=base['services']+rows)
assert len(rows)==21 and len(x['services'])==len({r['id']for r in x['services']})==155
assert x['services'][:134]==base['services'] and x['receiver_qualifications']==base['receiver_qualifications'] and x['required_qualification_service_ids']==base['required_qualification_service_ids']
write('proposed-checked-service-registry-v1.json',x)
write('registry-proposal-metadata-v1.json',dict(schema='Theory388ProposedRegistry-v1',status='PROPOSED-NOT-ADMITTED',registry=pin(str((D/'proposed-checked-service-registry-v1.json').relative_to(R))),inherited_exact_prefix=pin(basepath),inherited_services=134,new_services=len(rows),total_services=len(x['services']),new_service_ids=[r['id']for r in rows],inherited_receiver_qualifications=x['receiver_qualifications'],inherited_required_qualification_ids_exact=True,root_adjudicated=False,automatic_promotions=0,native_rules_added=0,native_interfaces_added=0))
print(json.dumps(dict(status='PROPOSED-NOT-ADMITTED',inherited=134,new=len(rows),total=len(x['services']))))
