from pathlib import Path
import json,hashlib,subprocess,sys,datetime,copy
ROOT=Path(__file__).resolve().parents[4];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
def save(n,x):(OUT/n).write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
config=json.loads((ROOT/'theory388-search-current-v1.json').read_text());reg=json.loads((ROOT/config['checked_source_services']['manifest']['path']).read_text())
paths={'campaign-code/theory389/blind/integral/run_guards.py','apoly/checked_source_service_qualified.py','apoly/checked_source_service.py'}
def refs(x):
 if isinstance(x,dict):
  if set(['path','sha256','bytes'])<=x.keys() and isinstance(x['path'],str) and (ROOT/x['path']).is_file():paths.add(x['path'])
  for v in x.values():refs(v)
 elif isinstance(x,list):
  for v in x:refs(v)
refs(reg);refs(config['checked_source_services'])
selected={r['id']:r for r in reg['services'] if r['id'] in ['finite-integral-cochain-correction','t385-cm-solid-prefix']}
q={'schema':'FiniteCochainCorrectionInput-v1','delta_previous':{'rows':1,'cols':1,'entries':[[0,0,1]]},'delta_next':{'rows':1,'cols':1,'entries':[]},'f':['1/2'],'integral_filling':[0],'g':[0],'h':['1/2'],'g_norm_bound':0}
r=copy.deepcopy(q);r['delta_previous']['entries'][0][2]='1/2'
s={'schema':'CMReducedSolidPrefixInput-v1','r':2,'row':1,'depth':7};t=copy.deepcopy(s);t['depth']='infinite'
cases=[('lie-integral-positive','finite-integral-cochain-correction',q,0),('lie-rational-coefficient-hostile','finite-integral-cochain-correction',r,2),('cond-finite-prefix-positive','t385-cm-solid-prefix',s,0),('cond-infinite-depth-hostile','t385-cm-solid-prefix',t,2)]
for name,sid,data,expected in cases:save(name+'-input-v1.json',data);paths.add(str((OUT/(name+'-input-v1.json')).relative_to(ROOT)))
exact_queries=['t379-Heisenberg-degree3-matching-filler','t388-heisenberg-varying-metric-ricci-flow']
save('guard-input-freeze-v1.json',dict(schema='Theory389BlindIntegralGuardInputs-v1',created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),automatic_promotions=0,blind=True,selection_reason='Frozen baseline manual and returned near-match guards; no campaign frontier access',pins=[pin(p) for p in sorted(paths)],cases=[dict(name=n,service=sid,expected_code=e) for n,sid,q,e in cases],services=selected,exact_followup_queries=exact_queries,scope='Cheap supplied finite receiver probes; no global native Source execution.'))
summary=[]
for name,sid,data,expected in cases:
 cmd=[sys.executable,'apoly/checked_source_service_qualified.py','--config','theory388-search-current-v1.json','execute',sid,'--input',str((OUT/(name+'-input-v1.json')).relative_to(ROOT))]
 p=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=50)
 result=dict(argv=cmd,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,automatic_promotions=0)
 try:result['parsed_output']=json.loads(p.stdout)
 except json.JSONDecodeError:pass
 save(name+'-output-v1.json',result)
 summary.append(dict(name=name,returncode=p.returncode,expected_code=expected,expected_outcome=(p.returncode==expected)))
 print(summary[-1],flush=True)
save('guard-summary-v1.json',summary)
from reviewed_frontier_qualified import QualifiedReviewedFrontier
owner=QualifiedReviewedFrontier(config)
try:
 for q in exact_queries:
  result=owner.query(q,1);save(q+'-exact-query-v1.json',result)
  print(q,[m['id'] for m in result['matches']],flush=True)
finally:owner.close()
freeze=json.loads((OUT/'guard-input-freeze-v1.json').read_text())
for p in freeze['pins']:assert pin(p['path'])==p,p['path']
