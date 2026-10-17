from pathlib import Path
import json,hashlib,subprocess,concurrent.futures,copy,time
D=Path('campaign-code/theory431/review-analytic-ih');R=Path.cwd();A=Path('campaign-code/theory431/analytic');I=Path('campaign-code/theory431/integral-history')
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
# Verify every frozen seal artifact and recursively reachable pin in its JSON/GZIP packet.
seen=set();occ=0;errs=[]
def scan(x):
 global occ
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=Path(x['path']);key=(str(p),x['bytes'],x['sha256']);occ+=1
   if key not in seen:
    seen.add(key)
    try:
     b=p.read_bytes()
     if len(b)!=x['bytes'] or hashlib.sha256(b).hexdigest()!=x['sha256']:errs.append({'pin':x,'error':'digest mismatch'})
    except Exception as e:errs.append({'pin':x,'error':str(e)})
  for v in x.values():scan(v)
 elif isinstance(x,list):
  for v in x:scan(v)
import gzip
for top in [A/'seal-v1.json',I/'advisory-packet-v1.json']:
 obj=json.load(open(top));scan(obj)
 for r in obj['artifacts']:
  p=Path(r['path'])
  if p.suffix=='.json':scan(json.load(open(p)))
  elif p.name.endswith('.json.gz'):scan(json.loads(gzip.decompress(p.read_bytes())))
assert not errs,errs[:5]
legacy=json.load(open(A/'public-checks-final-v1.json'));assert len(legacy['rows'])==72
counts={}
for r in legacy['rows']:
 assert r['pass_'] and r['expected']==r['observed'];o=json.load(open(r['output']['path']));assert o['status']==r['observed'];counts[r['service']]=counts.get(r['service'],0)+1
assert set(counts.values())=={8} and len(counts)==9
oldIH=json.load(open(I/'public-service-checks-v1.json'));assert len(oldIH['rows'])==15
contracts=json.load(open(A/'candidate-contracts-v2.json'))['contracts'];jobs=[]
for c in contracts:
 name=c['id'].split('-')[1];z=json.load(open(c['changed_request']['path']))
 if name=='period':z.update(center='3/2',displacement=['1/16','-1/8'],terms=18)
 elif name=='cm':z.update(profile='two-five',map_pair=[2,3])
 elif name=='entropy':z.update(head_indices=[0,2,41,80],regularization='1/100000000')
 elif name=='af':z.update(level=11,time='3/4',euler_steps=384,spectral_cutoff='6')
 elif name=='gamma':z.update(alpha='2',x='1',cutoff='64')
 elif name=='pd':z.update(thickness=29,multiplicities=[3,1],nonroot_power=5)
 elif name=='physical':
  o=json.load(open(c['positive_output']['path']));z['pair']=next(a['pair'] for a in o['all_obstructed_pairs'] if a['pair'] not in [[0,2],[6,8]])
 elif name=='bits':z.update(shapes=['7/4'],dyadic_bits=11,source_ids=['review-fresh-Gamma']);z['prefixes']=['1001011100101010011101001001101001011010010011010101010101101001']
 elif name=='npt':z.update(delta='1/100000000',corner_weight='49986247085/100000000000')
 command=['bash','campaign-code/theory361/run-python.sh',c['code']['path']]
 jobs.append((name,'new-changed',z,command,'PASS'))
 h=copy.deepcopy(z);h['receiver']='unmarked-generalized-receiver';jobs.append((name,'new-hostile',h,command,'REJECT'))
for c in json.load(open(I/'candidate-contracts-v1.json'))['contracts']:
 name=c['operation'];z=json.load(open(c['positive']['path']));cmd=['python3',c['implementation']['path']]
 if name=='twisted-frame-cupi':z['input']['seed']=137;z['input']['frames']=[1,4,6,0,7,3,2]
 else:
  # Genuine changed unused prefix suffix, retaining exact initializer and laws.
  def change_bits(x):
   if isinstance(x,dict):
    for k,v in x.items():
     if isinstance(v,str) and len(v)>=20 and set(v)<=set('01'):x[k]=v[:-1]+('1' if v[-1]=='0' else '0');return True
     if change_bits(v):return True
   elif isinstance(x,list):
    for v in x:
     if change_bits(v):return True
   return False
  # Literal bits are integer arrays in the retained machine request.
  def change_array(x):
   if isinstance(x,dict):
    for k,v in x.items():
     if k in ['bits','bit_stream','bitstream'] and isinstance(v,list) and v and all(type(a)is int and a in [0,1] for a in v):v[-1]=1-v[-1];return True
     if change_array(v):return True
   elif isinstance(x,list):
    for v in x:
     if change_array(v):return True
   return False
  if not change_bits(z):assert change_array(z),z.keys()
 jobs.append((name,'new-changed',z,cmd,'PASS'));h=copy.deepcopy(z);h['claim']='global-native-proof';jobs.append((name,'new-hostile',h,cmd,'GUARD_REJECTED'))
rows=[]
def run(job):
 name,case,z,cmd,expect=job;p=D/f'{name}-{case}-request-v1.json';p.write_text(json.dumps(z,indent=2)+'\n');start=time.monotonic()
 try:q=subprocess.run(cmd+[str(p)],capture_output=True,text=True,timeout=450)
 except subprocess.TimeoutExpired as e:
  return dict(service=name,case=case,expected=expect,status='TIMEOUT',elapsed=450)
 out=D/f'{name}-{case}-output-v1.json';out.write_text(q.stdout);(D/f'{name}-{case}-stderr-v1.txt').write_text(q.stderr)
 try:obs=json.loads(q.stdout)['status']
 except Exception:obs='INVALID_OUTPUT'
 return dict(service=name,case=case,request=pin(p),output=pin(out),command=cmd+[str(p)],expected=expect,observed=obs,returncode=q.returncode,pass_=obs==expect,seconds=round(time.monotonic()-start,3))
# Three independent child invocations; no source/global mutation.
with concurrent.futures.ThreadPoolExecutor(max_workers=3) as pool:
 for r in pool.map(run,jobs):rows.append(r);print(r['service'],r['case'],r.get('observed',r.get('status')),flush=True)
result=dict(schema='Theory431IndependentAnalyticIntegralServiceReview-v1',status='PASS' if all(x.get('pass_') for x in rows) else 'FAIL',verified_pin_occurrences=occ,unique_pin_versions=len(seen),all_frozen_analytic_calls=72,all_frozen_IH_calls=15,analytic_frozen_cases_per_service=counts,new_calls=len(rows),rows=rows,automatic_promotions=0,source_lanes_mutated=False)
(D/'service-review-output-v1.json').write_text(json.dumps(result,indent=2)+'\n');assert result['status']=='PASS';print('PASS independent services',len(rows))
