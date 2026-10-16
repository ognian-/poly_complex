from pathlib import Path
from hashlib import sha256
import sys,json,copy,importlib
ROOT=Path(__file__).resolve().parents[3];OWN=ROOT/'campaign-code/theory425/review-publication'
sys.path.insert(0,str(ROOT/'campaign-code/theory425/publication-engineering'))
import common_v1 as c
import materialize_successor_v1 as m
out=[]
def reject(name,f):
 try:f()
 except (ValueError,KeyError,IndexError,TypeError)as e:out.append(dict(name=name,status='PASS',rejected=type(e).__name__,reason=str(e)));return
 raise AssertionError(name+' unexpectedly accepted')
fixture=OWN/'guard-fixture-v1.json';fixture.write_text('{"rows":[{"ordinal":1,"field":"original"},{"ordinal":2,"field":"second"}]}\n');relative=str(fixture.relative_to(ROOT));p=c.pin(relative)
assert c.Store().resolve(c.ref(p,'/rows/0'))['field']=='original';out.append(dict(name='exact contained object resolves',status='PASS'))
reject('duplicate JSON member',lambda:c.parse(b'{"x":1,"x":2}'))
reject('nonfinite JSON number',lambda:c.parse(b'{"x":NaN}'))
reject('parent path escape',lambda:c.location('../outside'))
reject('absolute path escape',lambda:c.location('/tmp/outside'))
link=OWN/'guard-symlink-v1';link.symlink_to(fixture.name)
reject('symlink input',lambda:c.location(str(link.relative_to(ROOT))));link.unlink()
q=dict(p,sha256='0'*64);reject('changed digest',lambda:c.Store().checked(q))
reject('negative index',lambda:c.Store().resolve(c.ref(p,'/rows/-1')))
reject('noncanonical zero prefix index',lambda:c.Store().resolve(c.ref(p,'/rows/01')))
reject('missing field',lambda:c.Store().resolve(c.ref(p,'/missing')))
reject('missing leading slash',lambda:c.Store().resolve(c.ref(p,'rows/0')))
portfolio=dict(schema='Theory425ReferencedSuccessorPortfolio-v1',test_occurrences=[dict(exact_inherited_test=c.ref(p,'/rows/'+str(i)),overrides=dict(ordinal=i+1,field='current'))for i in range(2)])
actual=m.materialize_tests(portfolio);assert actual[0]['field']=='current'and actual[0]['source']==c.ref(p,'/rows/0');out.append(dict(name='explicit current overlay and exact inherited source',status='PASS'))
q=copy.deepcopy(portfolio);q['test_occurrences'][1]['overrides']['ordinal']=1;reject('duplicate resulting ordinal',lambda:m.materialize_tests(q))
q=copy.deepcopy(portfolio);q['schema']='unknown';reject('unknown compact schema',lambda:m.materialize_tests(q))
s=c.Store();s.checked(p);fixture.write_text('{"changed":true}\n');reject('changed file during invocation',s.finish);fixture.write_text('{"rows":[{"ordinal":1,"field":"original"},{"ordinal":2,"field":"second"}]}\n')
result=dict(schema='Theory425PublicationGuardChecks-v1',status='PASS',checks=out,implementation_pins=[c.pin('campaign-code/theory425/publication-engineering/'+f)for f in ['common_v1.py','materialize_successor_v1.py']],automatic_promotions=0,source_execution_credit=0,scope='Reader, reference and materializer guards only; no stage installation or mathematical promotion.')
(OWN/'guard-checks-v1.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(dict(status='PASS',checks=len(out))))
