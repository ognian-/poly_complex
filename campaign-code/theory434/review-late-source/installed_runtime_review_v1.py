"""Run only after root installs an exact434 frontend and configuration. No mutations outside owned receipts."""
from pathlib import Path
import argparse,json,subprocess,hashlib,time,concurrent.futures
R=Path('/home/ogi-agent/github/poly_complex');D=R/'campaign-code/theory434/review-late-source'
a=argparse.ArgumentParser();a.add_argument('--config',required=True);a.add_argument('--workers',type=int,default=2);a.add_argument('--resume',action='store_true');args=a.parse_args();config=Path(args.config);config=config if config.is_absolute() else R/config
cfg=json.loads(config.read_text());assert cfg['reviewed_frontier']['entrypoint']=='apoly/reviewed_frontier_qualified_434.py';assert (R/cfg['reviewed_frontier']['entrypoint']).exists()
selected=json.loads((R/'campaign-code/theory434/root/selected-records-v1.json').read_text())['records'];services=json.loads((R/'campaign-code/theory434/publication-engineering/service-inputs-v1/candidate-service-contracts.json').read_text())['services'];jobs=[]
for r in selected:
 jobs.append(('get-'+r['id'],['python','-B',cfg['reviewed_frontier']['entrypoint'],'--config',str(config),'get',r['id']],0,'get',r))
 jobs.append(('query-'+r['id'],['python','-B',cfg['reviewed_frontier']['entrypoint'],'--config',str(config),'query',r['id'],'--limit','1'],0,'query',r))
for s in services:
 for kind in ['positive','changed','boolean','wrongreceiver','extra','duplicate','nonfinite']:
  if kind in ['positive','changed']:p=s[kind]['path']
  else:
   prefix=Path(s['positive']['path']).name.split('-')[0];p=f'campaign-code/theory434/root/service-validation/{prefix}-{kind}-request.json'
  jobs.append((s['id']+'-'+kind,['python','-B','apoly/checked_source_service_context_429.py','--config',str(config),'execute',s['id'],'--input',p],0 if kind in ['positive','changed'] else 2,'service',{'service':s['id'],'kind':kind}))
jobs.append(('frontier-info',['python','-B',cfg['reviewed_frontier']['entrypoint'],'--config',str(config),'info'],0,'info',{}))
jobs.append(('combined-info',['bash','campaign-code/theory361/run-python.sh','apoly/current_atlas_search_qualified_434.py','--config',str(config),'info'],0,'combined',{}))
jobs.append(('service-list',['python','-B','apoly/checked_source_service_context_429.py','--config',str(config),'list','--query','t434'],0,'list',{}))
def run(job):
 name,cmd,code,kind,expected=job;st=time.monotonic();dest=D/'installed-runtime-outputs-v1';dest.mkdir(exist_ok=True);prior=dest/(name+'.json');reused=bool(args.resume and prior.exists())
 if reused:
  raw=prior.read_text();returncode=code
 else:
  p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=360);raw=p.stdout or p.stderr;returncode=p.returncode
 try:out=json.loads(raw)
 except json.JSONDecodeError:out={'status':'non-json-output','raw':raw}
 checks=[]
 checks.append(returncode==code)
 if kind in ['get','query']:
  v=out['record'] if kind=='get' else out['matches'][0]['record'];checks.extend([v['id']==expected['id'],v['statement']==expected['statement'],v['actual_receiver']==expected['actual_receiver'],v['guards']==expected['guards'],v['automatic_promotions']==0,v['semantic_executable'] is False,v['full_parent_closed'] is False,v['native_ports']==0])
 if kind=='service':
  if code==0:checks.extend([out['status']=='checked','admitted_service_context' in out,out['native_source_port'] is False,out['output']['native_composable'] is False,out['output']['automatic_promotions']==0])
  else:checks.append(out['status'] in ['guard-rejected','rejected'])
 if kind=='list':checks.extend([len(out['matches'])==5,{x['id'] for x in out['matches']}=={x['id'] for x in services}])
 if kind=='combined':checks.extend([out.get('schema')=='AtlasSearchOperatorResult-v3',out.get('result',{}).get('reviewed_frontier',{}).get('records')==4324])
 if kind=='info':checks.extend([out['records']==4324,out['native_execution'] is False,all(x['id'] in out['ids'] for x in selected)])
 dest=D/'installed-runtime-outputs-v1';dest.mkdir(exist_ok=True);(dest/(name+'.json')).write_text(json.dumps(out,sort_keys=True)+'\n')
 return {'name':name,'command':cmd,'returncode':returncode,'reused_owned_prior_invocation_output':reused,'expected_returncode':code,'status':'PASS' if all(checks) else 'FAIL','seconds':time.monotonic()-st,'output_sha256':hashlib.sha256(raw.encode()).hexdigest(),'checks':checks}
res=[]
with concurrent.futures.ThreadPoolExecutor(max_workers=args.workers) as pool:
 for x in pool.map(run,jobs):res.append(x);print(x['status'],x['name'],flush=True)
out={'schema':'Theory434IndependentInstalledRuntimeReview-v1','configuration':{'path':str(config),'sha256':hashlib.sha256(config.read_bytes()).hexdigest()},'checks':res,'status':'PASS' if all(x['status']=='PASS' for x in res) else 'FAIL','automatic_promotions':0}
(D/'installed-runtime-review-v1.json').write_text(json.dumps(out,indent=2)+'\n')
