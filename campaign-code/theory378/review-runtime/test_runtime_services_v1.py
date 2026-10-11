"""Independent bounded TEST-ONLY fixtures, not atlas service admissions."""
from pathlib import Path
import hashlib,importlib.util,json,subprocess,sys,time
R=Path(__file__).resolve().parents[3]; D=Path(__file__).resolve().parent
V=R.parent/'.poly-complex-theory378-reviewed-search'
def module(name,path):
 s=importlib.util.spec_from_file_location(name,path);m=importlib.util.module_from_spec(s);s.loader.exec_module(m);return m
p=module('policy',R/'apoly/policy_bound_search.py');s=module('service',R/'apoly/checked_source_service.py')
def pin(path):
 b=path.read_bytes();return {'path':str(path.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
rows=[]; before=[pin(R/x) for x in ('AGENTS.md','apoly/policy_bound_search.py','apoly/checked_source_service.py','work-124.md')]
def reject(label,f,needle=None):
 try:f()
 except (ValueError,KeyError,TypeError) as e:
  assert needle is None or needle in str(e),(label,str(e));rows.append({'test':label,'status':'PASS','reason':str(e)})
 else:raise AssertionError(label)
p.verify(V);rows.append({'test':'actual-unchanged-policy-config-launcher-pins','status':'PASS'})
reject('configuration-equals-override',lambda:p.run(V,['interfaces','--config=elsewhere']),'configuration belongs')
reject('live-root-view-location',lambda:p.location(R))
old=p.CURRENT_POLICY
try:
 p.CURRENT_POLICY='0'*64;reject('changed-required-live-policy',lambda:p.verify(V),'Current campaign policy changed')
finally:p.CURRENT_POLICY=old
# Alter only the in-memory expected manifest returned by JSON decoding; this
# checks all three rejection branches without changing shared files or inodes.
loads=p.json.loads
for key in ('configuration_sha256','native_entrypoint_sha256','launcher_sha256'):
 def altered(text,key=key):
  obj=loads(text);obj[key]='0'*64;return obj
 p.json.loads=altered
 try:reject('changed-expected-'+key,lambda:p.verify(V),'Changed view policy')
 finally:p.json.loads=loads
checker=D/'fixture_checker.py';checker.write_text('''import json,sys,time\nd=json.load(open(sys.argv[1]))\nmode=d.get("mode")\nif mode=="timeout": time.sleep(2)\nif mode=="guard":\n print(json.dumps(dict(status="guard-rejected",automatic_promotions=0)));raise SystemExit(2)\nprint(json.dumps(dict(schema="TEST-ONLY-Output-v1",automatic_promotions=1 if mode=="promotion" else 0,status="budget-stop-valid-enclosures" if mode=="partial" else "accepted",literal=d.get("literal"))))\n''')
row={'id':'TEST-ONLY-runtime-fixture','capability':'checked-instance','native_source_port':False,'automatic_promotions':0,'implementation':pin(checker),'evidence':[],'dependencies':[],'max_input_bytes':1024,'timeout_seconds':1,'arguments':['{input}'],'environment':'python','input_schema':'TEST-ONLY-Input-v1','output_schema':'TEST-ONLY-Output-v1'}
reg=D/'TEST-ONLY-registry.json';adm=D/'TEST-ONLY-admission.json';cfg=D/'TEST-ONLY-config.json'
def write_fixture(record=row,modify_admission=None):
 registry={'schema':'CheckedSourceServiceRegistry-v1','automatic_promotions':0,'TEST_ONLY':True,'services':[record]}
 decision={'schema':'CheckedSourceServiceAdmission-v1','adjudicated_by':'root','status':'ADMITTED-CHECKED-INSTANCES','automatic_promotions':0,'TEST_ONLY':True,'NOT_AN_AUTHORITATIVE_ADMISSION':True,'decisions':[{'id':record['id'],'record_sha256':hashlib.sha256(s.canonical(record)).hexdigest()}]}
 if modify_admission:modify_admission(decision)
 reg.write_text(json.dumps(registry));adm.write_text(json.dumps(decision));cfg.write_text(json.dumps({'checked_source_services':{'manifest':pin(reg),'admission':pin(adm),'automatic_promotions':0},'TEST_ONLY':True}))
write_fixture(); s.load(cfg)
def cli(label,input=None,service=row['id'],expect=0,status=None):
 if input is None:cmd=[sys.executable,'apoly/checked_source_service.py','--config',str(cfg),'list','--query','TEST-ONLY']
 else:
  path=D/(label+'-input.json');path.write_text(json.dumps(input));cmd=[sys.executable,'apoly/checked_source_service.py','--config',str(cfg),'execute',service,'--input',str(path)]
 res=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=5);(D/(label+'-stdout.json')).write_text(res.stdout);(D/(label+'-stderr.json')).write_text(res.stderr)
 assert res.returncode==expect,(label,res.returncode,res.stdout,res.stderr)
 output=json.loads(res.stdout or res.stderr)
 if status:assert output['status']==status,(label,output)
 rows.append({'test':label,'status':'PASS','exit_code':res.returncode,'reported_status':output.get('status'),'artifact':str((D/(label+'-stdout.json')).relative_to(R))})
 return output
base={'schema':row['input_schema'],'literal':7}
cli('fixture-discovery');cli('literal-positive',base,status='checked');cli('literal-changed',dict(base,literal=11),status='checked')
cli('wrong-schema',dict(base,schema='wrong'),expect=2,status='rejected')
cli('unknown-service',base,service='not-registered',expect=2,status='rejected')
cli('byte-budget',dict(base,literal='x'*2048),expect=2,status='rejected')
cli('checker-hostile',dict(base,mode='guard'),expect=2,status='guard-rejected')
cli('checker-timeout',dict(base,mode='timeout'),expect=3,status='budget-stop')
cli('checker-partial',dict(base,mode='partial'),status='checked-partial')
cli('checker-illicit-promotion',dict(base,mode='promotion'),expect=2,status='rejected')
original=checker.read_bytes();checker.write_bytes(original+b'\n# altered implementation\n')
cli('changed-checker-pin',base,expect=2,status='rejected');checker.write_bytes(original)
write_fixture(modify_admission=lambda a:a.update(adjudicated_by='advisory-agent'))
cli('nonroot-admission',base,expect=2,status='rejected')
write_fixture(dict(row,native_source_port=True));cli('native-port-promotion',base,expect=2,status='rejected')
write_fixture(dict(row,max_input_bytes=True));cli('boolean-budget',base,expect=2,status='rejected')
write_fixture()
# Independently reconstruct stored native evidence pins without another owner.
receipt=json.loads((R/'campaign-code/theory378/root/native-blind-repaired/receipt-v1.json').read_text())
assert receipt['selectors']==15 and receipt['native_checker_calls']==0
for q in receipt['receipts']:
 path=Path(q['path']);b=path.read_bytes();assert len(b)==q['bytes'] and hashlib.sha256(b).hexdigest()==q['sha256'];r=json.loads(b);assert r['result']['checker_calls']==0 and r['result']['automatic_promotions']==0
rows.append({'test':'all-15-native-repair-evidence-pins-and-zero-checkers','status':'PASS','bounded_interpretation':'empty supplied-input interface visibility, not theorem nonexistence'})
after=[pin(R/x['path']) for x in before];assert before==after
out={'schema':'Theory378IndependentRuntimeTests-v1','status':'PASS','tests':rows,'before':before,'after':after,'TEST_ONLY_fixture_authority':'fabricated isolated configs validate parser/admission checks; not actual root admission','no_view_link_or_source_mutation':True,'automatic_promotions':0}
(D/'tests-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':'PASS','tests':len(rows)}))
