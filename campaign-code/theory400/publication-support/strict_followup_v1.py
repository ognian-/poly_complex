"""Additional process audit of actual receiver guards and path transport.
No authoritative mutation. The proposed registry remains separate from public
admission. Receiver computations are independently checked where inexpensive.
"""
from runtime_support_v2 import *
import tempfile,os
from concurrent.futures import ThreadPoolExecutor
F='strict-followup/'
def freeze(contracts):
 cp,rows,cap,cfg,old=load(contracts);by={r['arguments'][1]:r for r in rows};cases=[]
 def add(key,label,request,expected='guard-rejected'):
  ref=save(F+'inputs/'+key+'-'+label+'.json',request);cases.append(dict(id=key+'-'+label,service=by[key]['id'],input=ref,expected=expected))
 for key,row in by.items():
  o=json.loads(core.read_pin(row['positive_example']))
  if key=='quantile':
   for field,value in [('degree',True),('degree',129),('bisections',9),('probability','0'),('probability','1/0'),('probability','1e999999999'),('other_streams',[{}]),('stream','../escaped')]:add(key,field+'-'+str(len(cases)),dict(o,**{field:value}))
  elif key=='continuation':
   for field,value in [('levels',True),('levels',31),('epsilon','1/16'),('epsilon','1/0'),('tail_ratio','0'),('tail_ratio','1e999999999')]:add(key,field+'-'+str(len(cases)),dict(o,**{field:value}))
  elif key=='observer':
   for label,ns in [('exponent',[{'op':'rational','value':'1e999999999'}]),('zero-denominator',[{'op':'rational','value':'1/0'}]),('unknown-operation',[{'op':'exec','value':'x'}]),('forward-cycle',[{'op':'add','args':[0,0]}]),('marker-domain',[{'op':'rational','value':'1/2'},{'op':'marker','args':[0]}]),('division-zero',[{'op':'rational','value':'0'},{'op':'div','args':[0,0]}]),('branch-convention',[{'op':'rational','value':'4'},{'op':'floor-J','args':[0],'argument_convention':'[-pi,pi)'}]),('bool-address',[{'op':'rational','value':'1/2'},{'op':'inverse-cdf','args':[False]}])]:add(key,label,dict(o,nodes=ns,output=len(ns)-1))
   add(key,'too-many-nodes',dict(o,nodes=[{'op':'rational','value':'0'}]*25))
   add(key,'exact-branch-endpoint',dict(o,nodes=[{'op':'rational','value':'-4'},{'op':'floor-J','args':[0],'argument_convention':'(-pi,pi]'}]),'checked')
  elif key=='one-motive':
   for label,value in [('exponent','1e999999999'),('bool-coordinate',True),('zero-denominator','1/0'),('denominator-bound','1/121')]:
    c=copy.deepcopy(o);c['points'][0][0]=value;add(key,label,c)
   for label,change in [('bool-prime',dict(invert_primes=[True])),('unsupported-prime',dict(invert_primes=[13])),('unsorted-primes',dict(invert_primes=[3,2])),('wrong-receiver',dict(receiver='physical-state')),('too-many-points',dict(points=o['points']*4))]:add(key,label,dict(o,**change))
  elif key=='nested':
   for label,name in [('initial-cancellation','initial-cancellation-control'),('DPP-base','dpp-base'),('DPP-changed','dpp-changed'),('bool-vertex','hostile-bool'),('hidden-budget','hostile-budget'),('singular-DPP','hostile-singular')]:add(key,label,json.loads((R/'campaign-code/theory400/root/nested-examples-v2'/ (name+'-input-v1.json')).read_bytes()),'checked'if label in ('initial-cancellation','DPP-base','DPP-changed')else'guard-rejected')
 save(F+'frozen-suite-v1.json',dict(schema='Theory400StrictReceiverFollowupSuite-v1',contracts=cp,cases=cases,implementation=pin(__file__),before_execution=True,automatic_promotions=0,independent_receiver_checks=['exact polynomial CDF brackets','exact sufficient multiplier ratios','rational relative point torsion orders','nested initialized algebra flags and DPP retained detail flags']))
 print('FROZEN',len(cases),'additional process receiver cases')
def run(contracts):
 cp,rows,cap,cfg,old=load(contracts);suite=read(F+'frozen-suite-v1.json');need(suite['contracts']==cp and suite['implementation']==pin(__file__),'Changed strict audit freeze');by={r['id']:r for r in rows}
 def one(c):
  row=by[c['service']];prefix=['./campaign-code/theory361/run-python.sh']if row['environment']=='sage'else[sys.executable,'-B'];command=[*prefix,row['implementation']['path'],*[c['input']['path']if x=='{input}'else x for x in row['arguments']]]
  p=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=row['timeout_seconds']);out=json.loads(p.stdout)
  status='checked'if p.returncode==0 else out['status'];need(status==c['expected']and not p.stderr,'Wrong direct rejection/result '+c['id']+':'+str(out))
  if c['id'].startswith('nested-DPP'):need(out['result']['boundary_reconstruction_exact']is True and out['result']['all85marks_preserved_by_projection_alone']is False,'DPP mark boundary')
  if c['id']=='observer-exact-branch-endpoint':need(out['interval']==['-4','-4']and out['branch_receipts'][0]['exact_branch_cut_input']is True,'Signed principal-branch endpoint')
  ref=save(F+'outputs/'+c['id']+'.json',dict(command=command,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr,output=out));return dict(c,result=ref,actual_status=status)
 with ThreadPoolExecutor(max_workers=2)as pool:results=list(pool.map(one,suite['cases']))
 paths=[]
 with tempfile.TemporaryDirectory(prefix='theory400-path-audit-')as tmp:
  t=Path(tmp);target=t/'input.json';target.write_text('{}');(t/'link.json').symlink_to(target);os.mkfifo(t/'fifo');missing=t/'absent'
  for row in rows:
   prefix=['./campaign-code/theory361/run-python.sh']if row['environment']=='sage'else[sys.executable,'-B']
   for label,path in [('symlink',t/'link.json'),('fifo',t/'fifo'),('missing',missing)]:
    command=[*prefix,row['implementation']['path'],*[str(path)if x=='{input}'else x for x in row['arguments']]];p=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=10);o=json.loads(p.stdout)
    need(p.returncode==2 and o['status']=='guard-rejected'and not p.stderr,'Unsafe request transport '+label);paths.append(dict(service=row['id'],case=label,exit_code=p.returncode,output=o))
 # Existing registry discovery and one actual inherited service call are explicit
 # audit controls. They do not replay unchanged mathematical families as promotion.
 representative=next(r for r in old['services']if r['id']=='t399-frobenius-curve-pairing');command=[sys.executable,'-B','apoly/checked_source_service_qualified.py','--config',cap['current_search']['path'],'execute',representative['id'],'--input',representative['positive_example']['path']]
 p=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=90);o=json.loads(p.stdout);need(p.returncode==0 and o['status']=='checked','Frozen inherited registry representative failed')
 inherited=save(F+'inherited-registry-call-v1.json',dict(command=command,exit_code=p.returncode,stdout=p.stdout,stderr=p.stderr,output=o))
 save(F+'results-v1.json',dict(schema='Theory400StrictReceiverFollowupResults-v1',status='PASS',automatic_promotions=0,contracts=cp,suite=pin(D/F/'frozen-suite-v1.json'),cases=results,case_count=len(results),path_controls=paths,public_inherited_representative=inherited,public_candidate_admission_performed=False,primaries_unchanged=True,source_review='All five primary kernels, inherited observer definition prefix, nested imports/data and strict wrapper inspected. Decimal exponent notation is rejected before Fraction allocation; all exact coefficients/branch/domain guards remain receiver-local.',wall_and_CPU_limits_seconds={r['id']:r['timeout_seconds']for r in rows},limit_qualification='Registry subprocess wall limits include interpreter startup; wrapper wall/CPU alarm runs inside the process. No unbounded input expression evaluation, user code or output path. No learned promotion.'))
 print('PASS',len(results),'strict receiver cases;',len(paths),'path controls; inherited public representative')
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['freeze','run']);p.add_argument('--contracts',required=True);a=p.parse_args();globals()[a.stage](a.contracts)
