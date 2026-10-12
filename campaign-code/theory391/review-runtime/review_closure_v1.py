from pathlib import Path
from hashlib import sha256
import ast,copy,json,subprocess,tempfile
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
P=R/'campaign-code/theory391/root/proposed-closure-v1.py'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def need(ok,why):
 if not ok:raise ValueError(why)
def zero(d,label):need(type(d.get('automatic_promotions'))is int and d['automatic_promotions']==0,label)
nodes=ast.parse(P.read_text()).body
ns=dict(need=need,zero=zero)
exec(compile(ast.Module(body=[x for x in nodes if isinstance(x,ast.FunctionDef)and x.name=='source_growth_contract'],type_ignores=[]),str(P),'exec'),ns)
f=ns['source_growth_contract'];checks=[]
def record(name,fn,reject=False):
 try:fn()
 except (ValueError,KeyError,TypeError)as e:
  if not reject:raise
  checks.append(dict(name=name,status='PASS',rejection=str(e)))
 else:
  if reject:raise ValueError('hostile admitted: '+name)
  checks.append(dict(name=name,status='PASS'))
old=dict(source_actions=[dict(ordinal=i,literal='fixed source'+str(i))for i in range(1,47)],additional_source_followups=[dict(id='old-'+str(i),literal='preserve')for i in range(9)])
new=copy.deepcopy(old);new['additional_source_followups'].append(dict(id='new-Qprocess',literal='exact-source'))
o=pin('campaign-code/theory391/root/proposed-closure-amendment-v1.json');n=pin('campaign-code/theory391/root/proposed-closure-v1.py')
a=dict(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,old_sources=o,new_sources=n,accepted=[dict(id='new-Qprocess',record_id='qprocess',successor_test_id='test70',evidence=[n])]);tests=[dict(id='test70',consumes_record_ids=['qprocess'])]
def call(O=old,N=new,A=a,OR=o,NR=n,I=['qprocess'],T=tests):return f(O,N,A,OR,NR,I,T)
record('valid exact46 and supplemental9to10 append',lambda:need(len(call())==1,'one append'))
record('unchanged supplemental prefix permitted without admission',lambda:need(f(old,copy.deepcopy(old),None,o,o,[],[])==[],'no growth'))
for field,change in [('drop literal',lambda d:d['source_actions'].pop()),('rewrite literal',lambda d:d['source_actions'][0].update(literal='changed')),('reorder literal',lambda d:d['source_actions'].reverse()),('drop supplemental',lambda d:d['additional_source_followups'].pop(0)),('rewrite supplemental',lambda d:d['additional_source_followups'][0].update(literal='changed')),('reorder supplemental',lambda d:d['additional_source_followups'].reverse()),('duplicate source identity',lambda d:d['additional_source_followups'][-1].update(id='old-0')),('empty source identity',lambda d:d['additional_source_followups'][-1].update(id=''))]:
 z=copy.deepcopy(new);change(z);record(field,lambda z=z:call(N=z),True)
for label,change in [('missing root',lambda d:d.pop('root_adjudicated')),('wrong root',lambda d:d.update(adjudicated_by='agent')),('bool promotion',lambda d:d.update(automatic_promotions=False)),('nonzero promotion',lambda d:d.update(automatic_promotions=1)),('old pin changed',lambda d:d['old_sources'].update(sha256='0'*64)),('new pin changed',lambda d:d['new_sources'].update(bytes=1)),('unadmitted source',lambda d:d.update(accepted=[])),('wrong admission source',lambda d:d['accepted'][0].update(id='other')),('unknown current record',lambda d:d['accepted'][0].update(record_id='missing')),('unknown successor',lambda d:d['accepted'][0].update(successor_test_id='missing')),('missing evidence',lambda d:d['accepted'][0].update(evidence=[])),('unpinned evidence',lambda d:d['accepted'][0].update(evidence=[{'path':'x'}]))]:
 z=copy.deepcopy(a);change(z);record(label,lambda z=z:call(A=z),True)
record('unconsumed current result',lambda:call(T=[dict(id='test70',consumes_record_ids=[])]),True)
# Pin verification happens in validate_source_growth and is retained literally.
validate=next(x for x in nodes if isinstance(x,ast.FunctionDef)and x.name=='validate_source_growth')
record('growth wrapper always verifies accepted pin tree',lambda:need('if rows:checked_pin_tree(admission)'in ast.get_source_segment(P.read_text(),validate),'pin boundary'))
# Run extracted checked_pin_tree against a genuine pin and a tampered one.
ns2=dict(R=R,sha256=sha256,pin=lambda p:pin(p),need=need)
exec(compile(ast.Module(body=[x for x in nodes if isinstance(x,ast.FunctionDef)and x.name=='checked_pin_tree'],type_ignores=[]),str(P),'exec'),ns2)
record('actual evidence digest accepted',lambda:ns2['checked_pin_tree'](a))
bad=copy.deepcopy(a);bad['accepted'][0]['evidence'][0]['sha256']='0'*64
record('changed evidence bytes rejected',lambda:ns2['checked_pin_tree'](bad),True)
# Compare clean inventory implementation exactly to independently exercised engine proposal.
other=R/'campaign-code/theory390-394/engineering/proposed-engine-v2/theory391/campaign-code/theory391/closure-prep/finish_campaign_v3.py'
def func(path,name):return ast.dump(next(x for x in ast.parse(path.read_text()).body if isinstance(x,ast.FunctionDef)and x.name==name),include_attributes=False)
record('clean inventory matches38-hostile-reviewed proposal exactly',lambda:need(func(P,'artifact_sizes')==func(other,'artifact_sizes'),'changed optimized inventory'))
report=dict(schema='Theory391ClosureAmendmentIndependentReview-v1',status='PASS',checks=checks,count=len(checks),proposal=pin(P),original=pin('campaign-code/theory391/closure-prep/finish_campaign_v3.py'),clean_inventory_prior_checks=pin('campaign-code/theory390-394/engineering/selfcheck-inventory-v2.json'),authority='Independent pure guard and exact-byte review; root adoption remains required.',root_adopted=False,automatic_promotions=0)
(D/'closure-amendment-review-v1.json').write_text(json.dumps(report,indent=2,sort_keys=True)+'\n');print(json.dumps(dict(status='PASS',checks=len(checks))))
