from support_v1 import *
import copy
contracts=read('candidate-service-contract-proposals-v1.json')['services'];families=read('frozen-runtime-suite-v1.json')['families']
rows,config,spec,quals=qualified.load(D/'fixture-search-config-v1.json')
need(len(rows)==225,'prospective225');results=[]
def changed_value(d,f,v):
 x=copy.deepcopy(d)
 if f=='cir':x['lambda']=v
 elif f=='hermitian':x['numerator_coefficients'][0]=v
 elif f=='machine':x['counts'][0]=v
 elif f=='decomposition':x['coefficients'][0]=v
 else:x['tensor'][0][0]=v
 return x
for family,row in zip(families,contracts):
 positive=json.loads(core.read_pin(row['positive_example']));cases=[]
 for kind in ('positive','changed','hostile'):cases.append((kind,core.read_pin(row[kind+'_example']),'checked'if kind!='hostile'else'reject'))
 for kind in ('wrong-schema','unknown-key','bool','float','overflow'):
  d=copy.deepcopy(positive)
  if kind=='wrong-schema':d['schema']='WrongSchema'
  elif kind=='unknown-key':d['unexpected']=1
  else:d=changed_value(d,family,True if kind=='bool'else 0.5 if kind=='float'else ('100000000000000000000000000000000000000000000000000000000000000'if family in('cir','tensor')else 10**20))
  cases.append((kind,json.dumps(d).encode(),'reject'))
 raw=json.dumps(positive).encode();cases.extend([('duplicate',b'{"schema":"wrong",'+raw[1:],'reject'),('nonfinite',json.dumps(changed_value(positive,family,'SENTINEL')).replace('"SENTINEL"','NaN').encode(),'reject'),('non-dict',b'[]','reject'),('truncated',raw[:-8],'reject'),('deep',b'['*1500+b'0'+b']'*1500,'reject'),('oversize',b' '*40000+raw,'reject')])
 for kind,raw,expected in cases:
  inp=rawsave('service-inputs/'+family+'-'+kind+'-audit.json',raw);start=time.monotonic()
  try:
   need(len(raw)<=row['max_input_bytes'],'Input byte budget');parsed=qualified.strict_input(raw);out,exitcode=core.execute(row,parsed);status=out['status']
  except (ValueError,TypeError,KeyError,OSError,RecursionError,OverflowError)as error:out=dict(status='rejected',reason=str(error),automatic_promotions=0);exitcode=2;status='rejected'
  passed=status=='checked'if expected=='checked'else status in('guard-rejected','rejected')
  receipt=save('outputs/'+family+'-'+kind+'-v1.json',dict(input=inp,result=out,exit_code=exitcode,seconds=time.monotonic()-start,passed=passed))
  results.append(dict(family=family,case=kind,expected=expected,actual=status,passed=passed,receipt=receipt));print(family,kind,status,passed,flush=True)
need(all(r['passed']for r in results),'Runtime case failure')
need(qualified.load(D/'fixture-search-config-v1.json')==(rows,config,spec,quals),'fixture changed')
save('runtime-results-v1.json',dict(schema='Theory405RuntimeResults-v1',status='PASS',automatic_promotions=0,cases=results,case_count=len(results),inherited_prefix_unchanged=rows[:220]==json.loads(core.read_pin(json.loads((R/CFG).read_bytes())['checked_source_services']['manifest']))['services'],runtime_boundary='Same strict parser, byte budget and core executor as qualified dispatcher; complete isolated fixture verified before and after batch. Mathematical proof authority remains separate.',public_admission=False))
