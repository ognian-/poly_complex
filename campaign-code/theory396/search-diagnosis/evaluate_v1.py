from pathlib import Path
import concurrent.futures,hashlib,json,os,resource,signal,subprocess,sys,time
R=Path.cwd();O=R/'campaign-code/theory396/search-diagnosis';Q=json.loads((O/'questions-v1.json').read_text())
def dump(p,x):p.write_text(json.dumps(x,sort_keys=True,indent=2)+'\n')
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(R)),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def limits():
 resource.setrlimit(resource.RLIMIT_CPU,(10,11));resource.setrlimit(resource.RLIMIT_AS,(2147483648,2147483648));resource.setrlimit(resource.RLIMIT_FSIZE,(8388608,8388608));resource.setrlimit(resource.RLIMIT_CORE,(0,0))
def baseline(case):
 name=case['id'];out=O/'raw'/f'{name}-baseline.stdout';err=O/'raw'/f'{name}-baseline.stderr';cmd=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search_389.py','--config','theory395-search-current-v1.json','query',case['question'],'--reviewed-only','--limit','4'];t=time.perf_counter();timeout=False
 with out.open('wb') as so,err.open('wb') as se:
  p=subprocess.Popen(cmd,cwd=R,stdout=so,stderr=se,start_new_session=True,preexec_fn=limits,env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'))
  try:rc=p.wait(timeout=12)
  except subprocess.TimeoutExpired:timeout=True;os.killpg(p.pid,signal.SIGKILL);rc=p.wait()
 receipt={'case_id':name,'argv':cmd,'wall_seconds':time.perf_counter()-t,'returncode':rc,'stopped_wall_budget':timeout,'concurrent_workers':3,'process_cold':True,'os_cache_cold':False,'stdout':pin(out),'stderr':pin(err)}
 dump(O/'raw'/f'{name}-baseline.receipt.json',receipt);print(name,'baseline',rc,round(receipt['wall_seconds'],3),flush=True);return receipt
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:base=list(pool.map(baseline,Q['cases']))
dump(O/'baseline-runtime-v1.json',base)
sys.path.insert(0,str(R/'apoly'));from reviewed_frontier_qualified import QualifiedReviewedFrontier,canonical
from prototype_v1 import FieldRanker
config=json.loads((R/'theory395-search-current-v1.json').read_text());t=time.perf_counter();owner=QualifiedReviewedFrontier(config);init=time.perf_counter()-t
t=time.perf_counter();owner.verify();records=[owner.current_view(r) for r in owner._records];owner.verify();views=time.perf_counter()-t
t=time.perf_counter();ranker=FieldRanker(records);index_time=time.perf_counter()-t
byid={r['id']:r for r in records};results=[]
for case in Q['cases']:
 t=time.perf_counter();owner.verify();pre=time.perf_counter()-t;t=time.perf_counter();got=ranker.query(case['question']);rank_time=time.perf_counter()-t;t=time.perf_counter();owner.verify();post=time.perf_counter()-t
 for m in got['matches']:assert canonical(m['record'])==canonical(byid[m['id']])
 p=O/'raw'/f"{case['id']}-prototype.json";dump(p,got)
 basepath=O/'raw'/f"{case['id']}-baseline.stdout";b=json.loads(basepath.read_text())['result']['reviewed_frontier']
 concise=lambda m:{k:v for k,v in m.items() if k!='record'}|{'statement':m['record'].get('statement'),'title':m['record'].get('title'),'qualified_record_sha256':hashlib.sha256(canonical(m['record'])).hexdigest()}
 results.append({'case':case,'baseline':{'eligible_records':b['eligible_records'],'top':[concise(m) for m in b['matches']]},'prototype':{'eligible_records':got['eligible_records'],'content_terms':got['content_terms'],'top':[concise(m) for m in got['matches']]},'prototype_timing':{'preverify_seconds':pre,'rank_seconds':rank_time,'postverify_seconds':post},'full_returned_records_unchanged':True,'prototype_artifact':pin(p)})
 print(case['id'],'prototype',got['eligible_records'],[m['id'] for m in got['matches']],flush=True)
owner.close()
dump(O/'comparison-v1.json',{'schema':'Theory396SearchRankingComparison-v1','questions':pin(O/'questions-v1.json'),'prototype':pin(O/'prototype_v1.py'),'records':len(records),'runtime':{'owner_initialization_seconds':init,'qualified_view_snapshot_with_verification_seconds':views,'index_seconds':index_time,'one_owner_reused_for_prototype_queries':True,'baseline':'fresh process per query, three concurrent workers, OS cache not flushed','not_speed_comparable':'cold public CLI and amortized ranker timings measure different boundaries'},'cases':results,'automatic_promotions':0,'parameters_unchanged_after_holdout':True})
