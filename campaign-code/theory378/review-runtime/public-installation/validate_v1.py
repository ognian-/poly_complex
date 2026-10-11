"""Independent actual public dispatcher installation checks (no admission edits)."""
from pathlib import Path
import json,hashlib,subprocess,sys,time,concurrent.futures
R=Path(__file__).resolve().parents[4];D=Path(__file__).resolve().parent;C=R/'campaign-code/theory378'
CFG='campaign-code/theory378/root/checked-service-test-config-v1.json'
REG='atlas-deltas/theory378/checked-source-services-v1.json'
def pin(path):
 p=Path(path);p=p if p.is_absolute()else R/p;b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def checkpin(ref):assert pin(ref['path'])==ref,ref
registry=json.loads((R/REG).read_text());services=registry['services'];assert len(services)==8
reviews={};reviewpins=[]
def walk(v):
 if isinstance(v,dict):
  if all(k in v for k in ('path','sha256','bytes')):reviews[v['path']]=v
  for x in v.values():walk(x)
 elif isinstance(v,list):
  for x in v:walk(x)
for p in ['review-integral/advisory-v1.json','review-geometry/review-v1.json','review-analytic/review-v1.json']:
 reviewpins.append(pin(C/p));walk(json.loads((C/p).read_text()))
for row in services:
 assert row['implementation']==reviews[row['implementation']['path']],row['id']
 for ref in [row['implementation'],*row['dependencies'],*row['evidence'],row['positive_example'],row['changed_example']]:checkpin(ref)
 if row['environment']=='sage':assert {x['path']for x in row['dependencies']} >= {'campaign-code/theory361/run-python.sh','campaign-code/theory358/run-python.sh'}
 if row['id']=='positive-rational-Gamma-Beta-enclosure':assert row['dependencies']==[reviews['campaign-code/theory378/analytic/analytic_receivers_v1.py']]
base=[sys.executable,'apoly/checked_source_service.py','--config',CFG]
def invoke(label,args,expected_status=None,expected_code=0):
 t=time.monotonic();argv=base+args;r=subprocess.run(argv,cwd=R,text=True,capture_output=True,timeout=150);elapsed=time.monotonic()-t
 stdout=D/(label+'-stdout.json');stderr=D/(label+'-stderr.txt');stdout.write_text(r.stdout);stderr.write_text(r.stderr)
 assert r.returncode==expected_code,(label,r.returncode,r.stdout,r.stderr)
 data=json.loads(r.stdout or r.stderr)
 if expected_status:assert data['status']in expected_status,(label,data)
 assert data['automatic_promotions']==0
 receipt={'label':label,'argv':argv,'cwd':str(R),'exit_code':r.returncode,'elapsed_seconds':elapsed,'status':data.get('status'),'stdout':pin(stdout),'stderr':pin(stderr),'automatic_promotions':0}
 if args[0]=='execute':
  assert data['native_source_port'] is False and data['capability']=='checked-instance'
  receipt.update(service=args[1],input=pin(args[-1]),child_status=data['output'].get('status'),output_schema=data['output'].get('schema'))
 return receipt,data
results=[]
row,data=invoke('list-all',['list']);assert len(data['matches'])==8;results.append(row)
for term,expected in [('exterior','finite-rational-exterior-kernel'),('Hodge','marked-rational-Hodge-fourcup'),('specialization','finite-horizontal-specialization'),('Gamma Beta','positive-rational-Gamma-Beta-enclosure')]:
 row,data=invoke('query-'+term.replace(' ','-'),['list','--query',term]);assert expected in [x['id']for x in data['matches']];results.append(row)
hostiles={
 'finite-integral-cochain-correction':'review-integral/correction-hostile-filling-input.json',
 'finite-rational-exterior-kernel':'integral-history/exterior-hostile-input-v1.json',
 'finite-horizontal-specialization':'review-integral/specialization-hostile-vertical-factor-input.json',
 'marked-rational-Hodge-fourcup':'geometry/hodge-nonhodge-v1.json',
 'supplied-cycle-Gram':'geometry/gram-hostile-singular-v1.json',
 'retained-Gamma-and-finite-entropy':'analytic/bridge-hostile-input-v1.json',
 'changed-cusp-clipped-CDF':'analytic/cdf-hostile-input-v1.json',
 'positive-rational-Gamma-Beta-enclosure':'analytic/gamma-beta-hostile-input-v1.json'}
jobs=[]
for service in services:
 for kind in ['positive','changed']:
  expected={'checked','checked-partial'}
  if service['id']=='changed-cusp-clipped-CDF' and kind=='positive':expected={'checked-partial'}
  jobs.append((service['id']+'--'+kind,['execute',service['id'],'--input',service[kind+'_example']['path']],expected,0))
 jobs.append((service['id']+'--hostile',['execute',service['id'],'--input',str((C/hostiles[service['id']]).relative_to(R))],{'guard-rejected'},2))
for mode in ['entropy','matrix-entropy']:
 for kind in ['positive','changed','hostile']:
  filename=mode+('-input-v1.json' if kind=='positive'else '-'+kind+'-input-v1.json')
  jobs.append((mode+'--'+kind,['execute','retained-Gamma-and-finite-entropy','--input',str((C/'analytic'/filename).relative_to(R))],{'guard-rejected'}if kind=='hostile'else {'checked'},2 if kind=='hostile'else 0))
jobs.append(('gamma-beta-valid-small-n',['execute','positive-rational-Gamma-Beta-enclosure','--input','campaign-code/theory378/review-analytic/gamma-beta-lowprecision-input-v1.json'],{'checked-partial'},0))
initial=[pin(REG),pin(C/'root/checked-service-admission-v1.json'),pin(CFG),pin('apoly/checked_source_service.py')]
# Independent calls; at most two actual checker processes at once.
with concurrent.futures.ThreadPoolExecutor(max_workers=2)as pool:
 futures={pool.submit(invoke,*job):job[0]for job in jobs}
 for future in concurrent.futures.as_completed(futures):
  row,data=future.result();results.append(row)
  if row['label']=='gamma-beta-valid-small-n':assert data['output']['positive_lower_exact_fallback']is True
  print(json.dumps({'case':row['label'],'status':row['status'],'seconds':round(row['elapsed_seconds'],3)}),flush=True)
assert initial==[pin(x['path'])for x in initial]
receipt={'schema':'Theory378IndependentPublicServiceInstallation-v1','status':'PASS','configuration':initial[2],'registry':initial[0],'root_admission':initial[1],'dispatcher':initial[3],'math_review_pins':reviewpins,'all_implementation_pins_match_mathematical_review':True,'Sage_launchers_and_GammaBeta_import_pinned':True,'services':8,'discovery_queries':5,'invocations':31,'all_three_combined_analytic_modes_executed':True,'cdf_budget_stop_preserved_as_checked_partial':True,'GammaBeta_valid_small_n_positive_lower_fallback_preserved':True,'results':sorted(results,key=lambda x:x['label']),'automatic_promotions':0,'native_source_ports_added':0,'scope':'Actual installed public dispatcher with root test configuration; maintained-current pointer recipe remains root publication step.'}
(D/'receipt-v1.json').write_text(json.dumps(receipt,indent=2)+'\n');print(json.dumps({'status':'PASS','invocations':31,'services':8}))
