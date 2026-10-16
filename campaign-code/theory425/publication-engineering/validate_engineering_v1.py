"""Actual compact425 reconstruction and hostile administrative boundary checks."""
from common_v1 import *
from materialize_successor_v1 import materialize_tests
import ast,importlib.util
s=Store();report=s.read(OWN+'assembled-v4/assembly-report.json');need(not report['blockers'],'Structural assembly blocked')
selected=s.read(D+'root/selected-records-input-v2.json')['records'];portfolio=s.checked(report['outputs']['successor-test-portfolio']);tests=materialize_tests(portfolio,s);checks=[]
def test(name,condition):need(condition,name);checks.append(dict(name=name,passed=True))
test('all89 current tests',[r['ordinal']for r in tests]==list(range(1,90)))
for t,r,occ in zip(tests,selected,portfolio['test_occurrences']):
 test('current canonical fields '+str(t['ordinal']),t['actual_receiver']==r['actual_receiver']and t['next_exact_test']==r['next_exact_test']and t['current_exact_residuals']==[r['remaining_operand']]and t['current_qualified_guards']==r['guards'])
 old=s.resolve(occ['exact_inherited_test']);test('unmodified inherited fields '+str(t['ordinal']),all(t[k]==v for k,v in old.items()if k not in occ['overrides']and k!='source'))
 test('selected producer exact reference '+str(t['ordinal']),s.resolve(t['current_scoped_input_ref'])==r)
oldsrc=s.checked(s.read(D+'root/opening/inventory-v1.json')['complete_inputs']['source_followups']);news=s.checked(report['outputs']['source-followups'])
test('literal source prefix preserved',news['source_actions']==oldsrc['source_actions'])
test('supplemental source prefix preserved',news['additional_source_followups'][:len(oldsrc['additional_source_followups'])]==oldsrc['additional_source_followups'])
source=s.checked(report['outputs']['source-consumer-probes'])['rows'];keys=[(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])for r in source];test('all1501 source pairs unique',len(keys)==len(set(keys))==1501)
discovery=s.checked(report['outputs']['complete-discovery-handoff'])['questions'];test('all1260 discoveries unique',len(discovery)==len({q['id']for q in discovery})==1260);test('all7323 discovery consumers retained',sum(len(q['tests'])for q in discovery)==7323)
for p in Path(ROOT/OWN).glob('*.py'):ast.parse(p.read_text());checks.append(dict(name='AST '+p.name,passed=True))
def rejects(name,fn):
 try:fn()
 except (ValueError,KeyError,IndexError):checks.append(dict(name=name,passed=True));return
 raise ValueError('Hostile accepted: '+name)
pin0=pin(D+'root/selected-records-input-v2.json')
rejects('wrong digest',lambda:Store().checked(dict(pin0,sha256='0'*64)))
rejects('boolean byte count',lambda:Store().checked(dict(pin0,bytes=True)))
rejects('negative list pointer',lambda:s.resolve(ref(pin0,'/records/-1')))
rejects('invalid JSON pointer escape',lambda:s.resolve(ref(pin0,'/records~2')))
rejects('outside repository path',lambda:location('../poly-assist/unknown'))
from publish_admitted_v1 import validate_admission as publication_admission,install as install_publication
from close_segmented_v1 import validate_admission as closure_admission,install as install_closure
rejects('unadmitted publication template',lambda:publication_admission(s,OWN+'publication-admission-template-v3.json'))
rejects('unadmitted closure template',lambda:closure_admission(s,OWN+'closure-admission-template-v3.json'))
rejects('publication root-only guard',lambda:install_publication('missing','missing',False))
rejects('closure root-only guard',lambda:install_closure('missing','missing',False))
s.finish();out=dict(schema='Theory425PublicationEngineeringValidation-v1',status='PASS-STRUCTURAL-AND-HOSTILE-GUARDS',assembly=pin(OWN+'assembled-v4/assembly-report.json'),checks=checks,check_count=len(checks),independent_mathematical_review=False,root_adjudicated=False,automatic_promotions=0,live_publication_stage_executed=False,official_closure_executed=False,scope='Exact compact materialization/current precedence and guard rejection; actual admitted publication/closure/public frontend remain separate.')
print(json.dumps(write_owned(OWN+'engineering-validation-v1.json',out),indent=2))
