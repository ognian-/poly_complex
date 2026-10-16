from pathlib import Path
import json,gzip,hashlib,ast,sys
D=Path(__file__).parent
for p in D.glob('*.py'):ast.parse(p.read_text())
for p in list(D.glob('*.json'))+list(D.glob('*.json.gz')):
 json.load(gzip.open(p,'rt')if p.suffix=='.gz'else open(p))
c=json.load(open(D/'coverage-v1.json'));assert c['tests']==25 and c['literal_comparisons']==1450 and c['peer_only_owned']==31 and c['discovery_consumers']==1695 and c['current_qualifications']==369
r=json.load(open(D/'proposed-records-v1.json'))['records'];assert len(r)==25 and all(not x['full_parent_closed']and x['automatic_promotions']==0 for x in r)
for f in ['fractional-selected-laplace-output-v1.json','fractional-selected-laplace-cli-output-v1.json','gem-stopping-output-v1.json','gem-tail-cli-output-v1.json','positive-time-entropy-output-v1.json','af-invariant-state-output-v1.json','positive-de-rham-output-v1.json','conditional-mlsi-upper-output-v1.json','cable-trace-minimality-output-v1.json','clock-target-kernel-output-v1.json','observer-selected-chart-output-v1.json']:
 assert json.load(open(D/f))['status']=='PASS',f
questions=json.load(open(D/'prospective-questions-v1.json'));queries=json.load(open(D/'discovery-query-manifest-v1.json'));feedback=json.load(open(D/'discovery-feedback-v1.json'))
assert len(queries)==12 and all(x['returncode']==0 for x in queries)
for q in feedback['rows']:
 assert all(x['finished_utc']<=q['decision_utc']for x in q['actual_query_outputs'])
assert all(q['decision_utc']<json.load(open(D/'source-read-receipts-v1.json'))['read_utc']for q in feedback['rows'])
if len(sys.argv)>1 and sys.argv[1]=='--verify-seal':
 s=json.load(open(D/'seal-v1.json'))
 for x in s['files']:
  p=Path(x['path']);b=p.read_bytes();assert len(b)==x['bytes']and hashlib.sha256(b).hexdigest()==x['sha256'],str(p)
 print('PASS immutable seal',len(s['files']));sys.exit()
validation=dict(schema='Theory421AnalyticValidation-v1',status='PASS',syntax=True,json=True,coverage=c,prospective_query_completion_before_feedback=True,source_reads_before_implementations_recorded=True,public_changed_cli_checks=2,broader_parent_closures=0,automatic_promotions=0,mathematical_authority='Root independent review remains required; schema validation does not establish mathematics')
(D/'validation-v1.json').write_text(json.dumps(validation,indent=2)+'\n')
files=[]
for p in sorted(D.rglob('*')):
 if p.is_file()and'__pycache__'not in p.parts and p.name!='seal-v1.json':
  b=p.read_bytes();files.append(dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
(D/'seal-v1.json').write_text(json.dumps(dict(schema='Theory421AnalyticSeal-v1',files=files,automatic_promotions=0,root_adjudicated=False),indent=2)+'\n');print('PASS sealed',len(files))
