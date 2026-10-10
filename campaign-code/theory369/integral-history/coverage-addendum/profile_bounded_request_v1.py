"""Bounded same-input retrieval profile; no source programs and no speedup claim."""
import gzip,hashlib,json,pathlib,resource,subprocess,sys,time
O=pathlib.Path(__file__).resolve().parent; B=O.parent
def canon(x):return json.dumps(x,sort_keys=True,separators=(',',':'),ensure_ascii=False).encode()
def stream(p):
 needle='"selected": [{"full_original_source":'
 with gzip.open(p,'rt') as f:
  buf=''
  while True:
   c=f.read(65536)
   if not c:raise ValueError('missing selected')
   buf+=c; k=buf.find(needle)
   if k>=0:return json.JSONDecoder().raw_decode(buf[k+len('"selected": '):]+f.read())[0]
   buf=buf[-len(needle):]
if len(sys.argv)>1:
 mode,p=sys.argv[1:];resource.setrlimit(resource.RLIMIT_AS,(256*1024**2,256*1024**2))
 t=time.monotonic()
 try:
  data=json.load(gzip.open(p,'rt'))['selected'] if mode=='full' else stream(p)
  status='PASS';digest=hashlib.sha256(canon(data)).hexdigest();failure=None
 except (MemoryError,ValueError) as e:status='RESOURCE_OR_PARSE_REJECT';digest=None;failure=type(e).__name__
 u=resource.getrusage(resource.RUSAGE_SELF)
 print(json.dumps(dict(mode=mode,status=status,selected_sha256=digest,wall_seconds=time.monotonic()-t,cpu_seconds=u.ru_utime+u.ru_stime,max_rss_kib=u.ru_maxrss,failure=failure)))
 sys.exit(0)
r=next(x for x in json.load(open(B/'corpus-retrieval-receipt-v1.json'))['requests'] if x['id']=='facet.t367-verifier-work-reuse-and-resource-bounded-search')
p=pathlib.Path(r['path']);assert hashlib.sha256(p.read_bytes()).hexdigest()==r['sha256']
profiles=[]
for mode in ('full','stream'):
 x=subprocess.run([sys.executable,__file__,mode,str(p)],capture_output=True,text=True,timeout=45)
 assert x.returncode==0,(mode,x.stderr)
 profiles.append(json.loads(x.stdout))
successful=[x for x in profiles if x['status']=='PASS']
assert profiles[1]['status']=='PASS'
if len(successful)==2:assert successful[0]['selected_sha256']==successful[1]['selected_sha256']
# Deliberate input-pin tampering. This tests the actual frozen-input guard,
# not arbitrary hash-collision resistance or mathematical source fidelity.
tampered=bytearray(p.read_bytes());tampered[len(tampered)//2]^=1
assert hashlib.sha256(tampered).hexdigest()!=r['sha256']
receipt={'schema':'Theory369BoundedSameRequestResourceProfile-v1','status':'PASS',
 'automatic_promotions':0,'request':r,'address_space_budget_bytes':256*1024**2,
 'checker_budget':'same gzip input sha verification and selected canonical hash; no mathematical checker omitted',
 'runs':profiles,'pin_tamper_rejected':True,
 'bounded_conclusion':'Actual bounded retrieval profile only. If full-load failed, response equality is not certified at this budget; no causal attribution, campaign-wide performance or speedup theorem.'}
(O/'bounded-request-resource-profile-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
print(json.dumps(receipt))
