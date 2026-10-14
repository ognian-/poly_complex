"""Exercise strict parser, finite values, partial scope and copied pin guards."""
from support_v1 import *
import copy, tempfile, shutil

contracts=read('candidate-service-contract-proposals-v1.json')['services'];families=read('frozen-runtime-suite-v1.json')['families']
loaded=qualified.load(D/'fixture-search-config-v1.json');need(len(loaded[0])==237,'Isolated237 registry');results=[]
def changed(q,f,value):
 q=copy.deepcopy(q)
 if f=='recorder':q['counts'][0]=value
 elif f=='jump':q['entries'][0][2]=value
 elif f=='compact':q['NS_coordinates'][0]=value
 else:q['coefficients'][0]=value
 return q

for family,row in zip(families,contracts):
 positive=json.loads(core.read_pin(row['positive_example']));cases=[]
 for kind in('positive','changed','hostile','partial'):
  if kind+'_example'in row:cases.append((kind,core.read_pin(row[kind+'_example']),'reject'if kind=='hostile'else'checked'))
 for kind in('wrong-schema','unknown-key','missing-key','bool','float','overflow','wrong-receiver'):
  q=copy.deepcopy(positive)
  if kind=='wrong-schema':q['schema']='Wrong'
  elif kind=='unknown-key':q['unexpected']=1
  elif kind=='missing-key':q.pop(next(k for k in q if k!='schema'))
  elif kind=='wrong-receiver':
   if family=='recorder':q['partition'][0][0]=q['partition'][0][1]
   elif family=='compact':q['source_marking']='historical-joint-Hensel'
   else:q['receiver']='Wrong'
  else:q=changed(q,family,True if kind=='bool'else 0.5 if kind=='float'else 10**30)
  cases.append((kind,core.canonical(q),'reject'))
 raw=core.canonical(positive)
 cases.extend([('duplicate',b'{"schema":"Wrong",'+raw[1:],'reject'),('nonfinite',json.dumps(changed(positive,family,'SENTINEL')).replace('"SENTINEL"','NaN').encode(),'reject'),('non-dict',b'[]','reject'),('truncated',raw[:-7],'reject'),('deep',b'['*1500+b'0'+b']'*1500,'reject'),('oversize',b' '*(row['max_input_bytes']+1)+raw,'reject')])
 for kind,raw,expected in cases:
  existing=D/('outputs/'+family+'-'+kind+'-v1.json')
  if existing.exists():
   old=read(existing);need(core.read_pin(old['input'])==raw and old['passed'],'Existing completed case mismatch');results.append(dict(family=family,case=kind,expected=expected,actual=old['result']['status'],passed=True,receipt=pin(existing)));continue
  inp=rawsave('service-inputs/'+family+'-'+kind+'-audit.json',raw);start=time.monotonic()
  try:
   need(len(raw)<=row['max_input_bytes'],'Input byte budget')
   out,code=core.execute(row,qualified.strict_input(raw));status=out['status']
  except(ValueError,TypeError,KeyError,OSError,RecursionError,OverflowError)as e:
   out=dict(status='rejected',reason=str(e),automatic_promotions=0);code=2;status='rejected'
  passed=status=='checked'and code==0 if expected=='checked'else status in('guard-rejected','rejected')and code==2
  if kind=='partial':
   v=out['output']
   passed=passed and (v['complete_requested_class']is False and any(x!='0'for x in v['remaining_original16'])if family=='anti'else v['rank_mod2']<6 and v['isogeny_of_odd_degree']is False)
  receipt=save('outputs/'+family+'-'+kind+'-v1.json',dict(input=inp,result=out,exit_code=code,seconds=time.monotonic()-start,passed=passed))
  results.append(dict(family=family,case=kind,expected=expected,actual=status,passed=passed,receipt=receipt));print(family,kind,status,passed,flush=True)
need(all(r['passed']for r in results),'Strict runtime case failure')
need(qualified.load(D/'fixture-search-config-v1.json')==loaded,'Fixture changed')
save('runtime-results-v1.json',dict(schema='Theory408RuntimeResults-v1',status='PASS',automatic_promotions=0,cases=results,case_count=len(results),inherited_prefix_unchanged=loaded[0][:233]==json.loads(core.read_pin(read(R/CFG)['checked_source_services']['manifest']))['services'],runtime_boundary='Exact public qualified parser and core executor against detached237-service fixture; all four adapters reject malformed requests before mathematical computation.',partial_boundary='Each positive/changed response is complete only for its exact declared output. Broader target partials are retained separately in trajectory target states; compact134 full rational Hodge40 is now completed on its supplied class.',public_admission=False))
mutations=[];oldroot=core.ROOT
try:
 with tempfile.TemporaryDirectory(prefix='theory408-copied-pin-audit-')as td:
  copied=Path(td)
  for family,row in zip(families,contracts):
   closure={p['path']:p for p in[row['implementation'],*row['dependencies'],*row['evidence']]}
   for ref in closure.values():
    dest=copied/ref['path'];dest.parent.mkdir(parents=True,exist_ok=True);shutil.copyfile(R/ref['path'],dest)
   core.ROOT=copied
   for ref in closure.values():core.read_pin(ref)
   for ref in closure.values():
    dest=copied/ref['path'];raw=dest.read_bytes();dest.write_bytes(raw+b' ')
    try:core.read_pin(ref);raise AssertionError('Changed dependency accepted')
    except ValueError as e:mutations.append(dict(family=family,path=ref['path'],changed_dependency_rejected=True,reason=str(e)))
    finally:dest.write_bytes(raw)
   for ref in closure.values():core.read_pin(ref)
finally:core.ROOT=oldroot
save('additional-runtime-audit-v1.json',dict(schema='Theory408AdditionalRuntimeAudit-v1',status='PASS',automatic_promotions=0,copied_dependency_mutations=mutations,case_count=len(mutations),live_dependency_mutations=0,restorations_verified=True,scope='Every declared implementation, runtime dependency and evidence pin is changed only in a temporary copied closure; the actual public pin verifier rejects each. This proves finite pin binding, not an adversarial Python sandbox or mutation-history oracle.'))
print('PASS',len(results),'runtime cases and',len(mutations),'copied dependency mutations',flush=True)
