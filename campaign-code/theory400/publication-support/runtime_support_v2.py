"""Bounded actual400 checked-service and typed-policy advisory execution.

Consumes exact root-selected candidate contracts. Writes only this owned support
folder. Root must install the exact review-runtime documentary bytes separately;
there is no registry, atlas, grammar, ledger, alias, or mathematical admission.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import argparse,copy,gzip,json,subprocess,sys
sys.dont_write_bytecode=True
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def need(ok,why):
 if not ok:raise ValueError(why)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;need(p.resolve().is_relative_to(R)and not p.is_symlink(),'Contained exact file required');b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,x):
 p=D/name;need(p.resolve().is_relative_to(D),'Owned output only');raw=(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\n').encode();need(len(raw)<100_000_000,'Individual Git size cap');need(not p.exists()or p.read_bytes()==raw,'Immutable output differs: '+name);p.parent.mkdir(parents=True,exist_ok=True)
 if not p.exists():p.write_bytes(raw)
 return pin(p)
def read(name):return json.loads((D/name).read_bytes())
def load(contracts):
 cp=pin(contracts);doc=json.loads(core.read_pin(cp));rows=doc['services'];cap=json.loads((R/'campaign-code/theory400/prep/predecessor-capture-v1.json').read_bytes());cfg=json.loads(core.read_pin(cap['current_search']));old=json.loads(core.read_pin(cap['checked_service_prefix']));core.read_pin(cap['current_manual'])
 need(rows and len({r['id']for r in rows})==len(rows),'Unique nonempty current candidates required')
 need(len(old['services'])==cap['previous_checked_service_count']==205,'Actual current predecessor service count')
 need(not {r['id']for r in rows}&{r['id']for r in old['services']},'Duplicate inherited candidate')
 for r in rows:
  need(r['capability']=='checked-instance'and r['native_source_port']is False and r['automatic_promotions']==0,'Candidate authority boundary')
  for ref in [r['implementation'],*r['dependencies'],*r['evidence'],*[r[k+'_example']for k in ('positive','changed','hostile')]]:core.read_pin(ref)
 return cp,rows,cap,cfg,old

def freeze(contracts):
 cp,rows,cap,cfg,old=load(contracts);cases=[];refs=[cp,cap['current_search'],cap['current_manual'],cap['checked_service_prefix'],pin(__file__),pin('apoly/checked_source_service.py'),pin('apoly/checked_source_service_qualified.py'),pin('apoly/policy_bound_search_393.py')]
 for r in rows:
  for kind in ('positive','changed','hostile'):
   cases.append(dict(id=r['id']+'-'+kind,service=r['id'],input=r[kind+'_example'],expected='guard-rejected'if kind=='hostile'else'checked',case_kind=kind))
  z=json.loads(core.read_pin(r['positive_example']))
  for kind in ('wrong-schema','extra-field','missing-field'):
   w=copy.deepcopy(z)
   if kind=='wrong-schema':w['schema']='UnsuppliedReceiverSchema'
   elif kind=='extra-field':w['unsupplied_extra_field']=0
   else:w.pop(next(k for k in w if k!='schema'))
   ref=save('runtime-v2/inputs/'+r['id']+'-'+kind+'.json',w)
   cases.append(dict(id=r['id']+'-'+kind,service=r['id'],input=ref,expected='preflight-rejected'if kind=='wrong-schema'else'guard-rejected',case_kind=kind))
  refs.extend([r['implementation'],*r['dependencies'],*r['evidence'],*[r[k+'_example']for k in ('positive','changed','hostile')]])
 rawrefs=[]
 for label,raw in {'duplicate':b'{"x":0,"x":1}','nonfinite':b'{"x":NaN}','truncated':b'{"x":','invalid-utf8':b'\xff','deep-array':b'['*10000+b'0'+b']'*10000,'oversize':b' '*(max(r['max_input_bytes']for r in rows)+1)}.items():
  p=D/'runtime-v2/inputs'/('raw-'+label+'.json');p.parent.mkdir(parents=True,exist_ok=True);need(not p.exists()or p.read_bytes()==raw,'Immutable raw fixture differs');p.write_bytes(raw);rawrefs.append(dict(id=label,input=pin(p)))
 for ref in refs:core.read_pin(ref)
 save('runtime-v2/input-pins-v1.json',dict(schema='Theory400RuntimeFrozenInputs-v1',pins=list({p['path']:p for p in refs}.values()),automatic_promotions=0,before_current_runtime_probes=True))
 save('runtime-v2/frozen-cases-v1.json',dict(schema='Theory400ProspectiveRuntimeCases-v1',contracts=cp,cases=cases,raw_parser_controls=rawrefs,implementation=pin(__file__),automatic_promotions=0,authority='Actual core.execute on root-selected candidates; public admission absent.'))
 print('FROZEN',len(cases),'runtime cases;',len(rows),'candidate services')

def run(contracts):
 cp,rows,cap,cfg,old=load(contracts);suite=read('runtime-v2/frozen-cases-v1.json');need(suite['contracts']==cp,'Contract changed after freeze');by={r['id']:r for r in rows};refs=read('runtime-v2/input-pins-v1.json')['pins']
 for ref in refs:core.read_pin(ref)
 results=[]
 for c in suite['cases']:
  try:out,code=core.execute(by[c['service']],qualified.strict_input(core.read_pin(c['input'])))
  except(ValueError,TypeError,RecursionError)as e:out=dict(status='preflight-rejected',reason=str(e));code=2
  need(out['status']==c['expected'],c['id']+': '+str(out))
  if out['status']=='checked':
   o=out['output']
   if 'thorin'in c['service']:
    need(o['whole_original_law_input']is True and o['finite_output_is_not_diffuse_law']is True,'Original-law finite-output boundary')
    from fractions import Fraction
    lo,hi=map(Fraction,o['quantile_interval']);need(0<=lo<=hi,'Ordered certified quantile bracket')
   elif 'continuation'in c['service']:
    from fractions import Fraction
    q=qualified.strict_input(core.read_pin(c['input']));a=Fraction(q['tail_ratio']);need(Fraction(o['form_series_ratio'])==256*a*a and Fraction(o['operator_series_ratio'])==256*a,'Independent multiplier ratio reconstruction')
    need(o['form_multiplier_sufficient']==(256*a*a<1) and o['generator_multiplier_sufficient']==(256*a<1),'Independent strict sufficient-bound guards')
   elif 'one-motive'in c['service']:
    from fractions import Fraction
    from math import lcm
    q=qualified.strict_input(core.read_pin(c['input']));points=[[Fraction(x)%1 for x in r]for r in q['points']];orders=[lcm(*[(a-b).denominator for a,b in zip(row,points[0])])for row in points[1:]];need(o['difference_orders']==orders and o['extension_exponent']==lcm(*orders),'Independent relative-point torsion orders')
   elif 'observer'in c['service']:
    from fractions import Fraction
    q=qualified.strict_input(core.read_pin(c['input']));lo,hi=map(Fraction,o['interval']);need(lo<=hi and o['node_evaluations']==len(q['nodes']),'DAG interval/order accounting')
    if q['nodes'][-1]['op']=='inverse-cdf':
     target=Fraction(q['nodes'][0]['value']);cdf=lambda x:10*x**3-15*x**4+6*x**5;need(cdf(lo)<=target<=cdf(hi),'Independent quintic inverse enclosure')
   elif 'nested'in c['service']:
    need(o['native_composable']is False and o['result']['original_initial_state_retained']is True and all(r['operator_associative']and r['both_initialized_RHS_associative']and r['full81_solution_equal']for r in o['result']['resolvents']),'Initialized nested resolvent receiver')
  ref=save('runtime-v2/outputs/'+c['id']+'.json',dict(result=out,exit_code=code));results.append(dict(c,output=ref,status=out['status']));print(c['id'],out['status'],flush=True)
 parsers=[]
 for r in rows:
  for c in suite['raw_parser_controls']:
   raw=core.read_pin(c['input'])
   try:
    if len(raw)>r['max_input_bytes']:raise ValueError('Input byte budget')
    core.execute(r,qualified.strict_input(raw))
   except(ValueError,TypeError,UnicodeError,RecursionError)as e:reason=str(e)
   else:raise ValueError('Unrejected raw hostile')
   prefix=['./campaign-code/theory361/run-python.sh']if r['environment']=='sage'else[sys.executable,'-B'];cmd=[*prefix,r['implementation']['path'],*[c['input']['path']if a=='{input}'else a for a in r['arguments']]]
   p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=r['timeout_seconds']);o=json.loads(p.stdout)
   need(p.returncode==2 and o['status']in('guard-rejected','rejected','GUARD_REJECTED')and not p.stderr,'Direct parser guard failure '+r['id']+'/'+c['id'])
   parsers.append(dict(service=r['id'],case=c['id'],input=c['input'],command=cmd,preflight_rejection=reason,output=o,exit_code=p.returncode))
 dependencies=[]
 for r in rows:
  for ref in [r['implementation'],*r['dependencies']]:
   for key,val in [('sha256','0'*64),('bytes',ref['bytes']+1),('path','../outside-repository')]:
    try:core.read_pin(dict(ref,**{key:val}))
    except(ValueError,OSError)as e:reason=str(e)
    else:raise ValueError('Changed dependency accepted')
    dependencies.append(dict(service=r['id'],dependency=ref,changed_field=key,rejection=reason))
 public=[]
 for r in rows:
  cmd=[sys.executable,'-B','apoly/checked_source_service_qualified.py','--config',cap['current_search']['path'],'execute',r['id'],'--input',r['positive_example']['path']];p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=120);out=json.loads(p.stderr)
  need(p.returncode==2 and out['reason']=='Unknown exact checked-service identity','Unadmitted service became public')
  public.append(dict(command=cmd,exit_code=p.returncode,output=out))
 proposal=copy.deepcopy(old)
 for k in ('candidate_registry','current_authority_decision'):proposal.pop(k,None)
 proposal.update(services=[*old['services'],*rows],previous_registry=cap['checked_service_prefix'],inherited_services=len(old['services']),new_services=len(rows),root_admission_pending=True,root_adjudicated=False,runtime_review_only=True,current_admission_status='CANDIDATE-RUNTIME-REVIEW-ONLY',automatic_promotions=0)
 need(proposal['services'][:len(old['services'])]==old['services'],'Inherited registry changed')
 reg=save('runtime-v2/proposed-service-registry-v1.json',proposal)
 for ref in refs:core.read_pin(ref)
 save('runtime-v2/runtime-results-v1.json',dict(schema='Theory400ProspectiveRuntimeResults-v1',status='PASS',contracts=cp,suite=pin(D/'runtime-v2/frozen-cases-v1.json'),proposed_service_registry=reg,cases=results,case_count=len(results),status_counts=dict(Counter(c['status']for c in results)),raw_parser_controls=parsers,dependency_controls=dependencies,public_unadmitted_controls=public,inherited_rows_preserved_exactly=len(old['services']),automatic_promotions=0,public_admission_performed=False,registry_mutated=False))
 print('PASS',len(results),'candidate runtime cases',len(parsers),'parser controls')

def main():
 p=argparse.ArgumentParser(description=__doc__);p.add_argument('stage',choices=['freeze','run']);p.add_argument('--contracts',required=True);a=p.parse_args();globals()[a.stage](a.contracts)
if __name__=='__main__':main()
