from pathlib import Path
import json,subprocess,copy,concurrent.futures,hashlib,time
P=Path(__file__).resolve().parent; ROOT=P.parents[2]; A=P.parent/'analytic'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
services=json.loads((A/'callable-contracts-v2.json').read_text())['services']; jobs=[]
for s in services:
 k=s['service_id'].split('-')[-1]; impl=ROOT/s['implementation']['path']
 if k in ('cir','stein'):impl=P/(k+'_strict_v1.py')
 for mode,rc in [('positive',0),('changed',0),('hostile',2)]:
  jobs.append((k+'-'+mode,impl,ROOT/s[mode+'_input']['path'],rc))
 base=json.loads((ROOT/s['positive_input']['path']).read_text())
 variants=[]
 if k=='halfgamma':
  z=copy.deepcopy(base);z['prefixes'][0][0]=0;variants.append(('endpoint',z,0))
  z=copy.deepcopy(base);z['prefixes'][-1][-1]=True;variants.append(('late-bool',z,2))
  z=copy.deepcopy(base);z['source_semantics']='shared';variants.append(('source-dependence',z,2))
 if k=='angular':
  z=copy.deepcopy(base);z['q']='10';variants.append(('threshold10',z,0))
  z=copy.deepcopy(base);z['q']='11';variants.append(('threshold11',z,0))
  z=copy.deepcopy(base);z['ancilla_weight']='1';variants.append(('commuting',z,2))
 if k=='dirac':
  z=copy.deepcopy(base);z['return_amplitude']='1/2';variants.append(('noncontractive',z,2))
  z=copy.deepcopy(base);z['matrix_size']=True;variants.append(('bool-size',z,2))
 if k=='cir':
  z=copy.deepcopy(base);z['shapes']={'1/4':3,'1/3':4};variants.append(('object-shapes',z,2));jobs.append(('cir-original-object-shapes',ROOT/s['implementation']['path'],P/'cir-object-shapes-input-v1.json',0))
  z=copy.deepcopy(base);z['local_time']=0;variants.append(('zero-localtime',z,0))
 if k=='contact':
  z=copy.deepcopy(base);z.update(h=32,delta='1/10',label_threshold=0,energy_threshold=1);variants.append(('boundary-event',z,0))
  z=copy.deepcopy(base);z['energy_threshold']='1/2';variants.append(('wrong-tail-domain',z,2))
 if k=='thorin':
  z=copy.deepcopy(base);z['u']='2';variants.append(('endpoint-u2',z,0))
  z=copy.deepcopy(base);z['u']=0;variants.append(('zero-shape',z,2))
 if k=='stein':
  z=copy.deepcopy(base);z['kernel_weights']={'1':2,'2':3};variants.append(('object-weights',z,2));jobs.append(('stein-original-object-weights',ROOT/s['implementation']['path'],P/'stein-object-weights-input-v1.json',0))
  z=copy.deepcopy(base);z['kernel_weights'][0]='-1';variants.append(('negative-weight',z,2))
 if k=='history':
  z=copy.deepcopy(base);z['history_probability']=0;variants.append(('collapsed-history',z,2))
  z=copy.deepcopy(base);z['event_cut']=1;variants.append(('unconditioned-event',z,2))
 for name,z,rc in variants:
  f=P/(k+'-'+name+'-input-v1.json');f.write_text(json.dumps(z,indent=2)+'\n');jobs.append((k+'-'+name,impl,f,rc))
# Direct duplicate-key test: a dispatcher may canonicalize before this boundary.
f=P/'cir-duplicate-input-v1.json';raw=(A/'cir-positive-input-v1.json').read_text().strip();f.write_text(raw[:-1]+',"rate":"1"}\n');jobs.append(('cir-duplicate',P/'cir_strict_v1.py',f,2))
def one(job):
 name,impl,inp,rc=job;t=time.monotonic();r=subprocess.run([str(ROOT/'campaign-code/theory361/run-python.sh'),str(impl),'--input',str(inp)],cwd=ROOT,capture_output=True,text=True,timeout=300)
 out=P/(name+'-output-v1.json');out.write_text(r.stdout);data=json.loads(r.stdout)
 return dict(case=name,implementation=pin(impl),input=pin(inp),output=pin(out),expected_returncode=rc,returncode=r.returncode,status=data.get('status'),seconds=round(time.monotonic()-t,3),pass_check=r.returncode==rc,stderr=r.stderr[-1000:])
with concurrent.futures.ThreadPoolExecutor(max_workers=2) as pool: rows=list(pool.map(one,jobs))
(P/'service-checks-v1.json').write_text(json.dumps(dict(status='PASS' if all(r['pass_check'] for r in rows) else 'FAIL',cases=rows,public_dispatcher_exercised=False,direct_duplicate_boundary_only=True),indent=2)+'\n')
print(len(rows),'checks',all(r['pass_check']for r in rows));print([r for r in rows if not r['pass_check']])
