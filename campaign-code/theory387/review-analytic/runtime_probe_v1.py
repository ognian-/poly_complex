from pathlib import Path
import json,subprocess,gzip,hashlib,concurrent.futures,copy,time
ROOT=Path(__file__).resolve().parents[3];P=ROOT/'campaign-code/theory387/analytic';O=Path(__file__).resolve().parent;E=O/'runtime-examples';E.mkdir(exist_ok=True)
contracts=json.loads((P/'callable-contracts-v1.json').read_text())['contracts']
changes={
 'angular-middle':{'q':'499/100','subdivisions':16,'amplitude':'1/20000'},
 'gamma':{'reciprocal_shape':80},
 'cir':{'A':'2/5','x':'7/10','duration':'1/10000','clock':'1/20000'},
 'contact':{'kappa':'3','time':'1/256'},
 'contact-critical':{'delta':'1/36'},
 'doeblin':{'q':'9/4'},
 'entropy':{'beta':'5/8'},
 'entropy-critical':{'logarithmic_power':'11/4','cutoff_log':20,'amplitude':'1/200'},
 'dirac':{'radius':15,'heat_time':'1/7'},
 'msde':{'supports':['2','4','7'],'weights':['1/4','1/2','1/4'],'dampings':['1/3','2/3','3']},
 'history':{'probability':'2/5','eta':'6/25','y':'3/2','velocity_x':'2','velocity_y':'-1'},
 'witt':{'length':3,'r':3,'cyclotomic_power':7},
 'triangle-positive':{'q':'9/4','amplitude':'1/768','weights':['3','1','2'],'terms':256},
 'native':{'a':'1/80','b':'1','n':128},
 'thorin':{'x':'3/4','subdivisions':8,'convolution_cells':8,'endpoint_bits':10},
 'ruled371':{'base_y':'1/20','coefficients':['2','1','4']},
}
rows=[]
for c in contracts:
 key=c['id'].removeprefix('t387-separately-callable-');base=json.loads((ROOT/c['input_example']['path']).read_text());ch=copy.deepcopy(base)
 if key in changes:ch.update(changes[key])
 if key=='gamma-square':ch['sampler']['reciprocal_shape']=80;ch['normalizer_n']=128
 if key=='crossline':ch=copy.deepcopy(base) # frozen actual receiver; repeat is explicitly a frozen-receiver reconstruction, not changed mathematics
 if key=='stein':ch['source']['scales']=['3','7'];ch['source']['families']=['review-left','review-right'];ch['checker_budget']=1
 if key=='entropy' and 'beta' not in base:
  del ch['beta'];ch['power']='5/8'
 # Primary-example validity and genuinely changed inputs are distinct receipts.
 bad=copy.deepcopy(base)
 if key=='msde':bad['dampings']=['1','1','1']
 elif key=='witt':bad['coordinates']='omega-n-powered-chart'
 elif key=='crossline':bad['eta']='12/49';bad['phase']=[0,1,3]
 elif key=='stein':bad['source']['families']=['same','same']
 else:bad['schema']='wrong-receiver-schema'
 for kind,d in [('valid',base),('changed',ch),('hostile',bad)]:
  ip=E/f'{key}-{kind}-input.json';ip.write_text(json.dumps(d,indent=2)+'\n');rows.append((c,key,kind,ip))
 # Duplicate-key parser hostile on every contract.
 ip=E/f'{key}-duplicate-input.json';raw=json.dumps(base);ip.write_text(raw[:-1]+',"schema":"'+str(base['schema'])+'"}\n');rows.append((c,key,'duplicate',ip))
def execute(row):
 c,key,kind,ip=row;start=time.monotonic();cmd=['./campaign-code/theory361/run-python.sh',str(O.relative_to(ROOT)/'checked_analytic_service_v1.py'),'--service',c['id'],'--input',str(ip.relative_to(ROOT))]
 try:
  r=subprocess.run(cmd,cwd=ROOT,text=True,capture_output=True,timeout=240);out=json.loads(r.stdout);err=r.stderr;rc=r.returncode
 except Exception as ex:out={'status':'probe-error','error':str(ex)};err='';rc=-1
 op=E/f'{key}-{kind}-output.json.gz'
 with gzip.GzipFile(filename=str(op),mode='wb',mtime=0)as f:f.write(json.dumps(out,sort_keys=True,indent=2).encode())
 if err:(E/f'{key}-{kind}-stderr.txt').write_text(err)
 rejected=out.get('status') in ['rejected','unsupported-question'];ok=(rc==2 and rejected)if kind in ['hostile','duplicate']else rc==0 and not rejected
 return {'service':c['id'],'case':kind,'input':str(ip.relative_to(ROOT)),'output':str(op.relative_to(ROOT)),'status':out.get('status'),'returncode':rc,'expected_outcome_met':ok,'seconds':round(time.monotonic()-start,3),'changed_claim':'fixed literal receiver; no alternative admitted'if key=='crossline'and kind=='changed'else None}
with concurrent.futures.ThreadPoolExecutor(max_workers=3)as pool:
 for row in pool.map(execute,rows):print(json.dumps(row),flush=True)
