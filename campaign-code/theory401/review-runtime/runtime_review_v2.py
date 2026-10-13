"""Actual bounded dispatch on exact root-selected contracts; no public mutation."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from fractions import Fraction
import argparse,copy,json,subprocess,sys
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def need(x,s):
 if not x:raise ValueError(s)
def pin(p):
 p=R/p if isinstance(p,str)else p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,x):
 p=D/n;raw=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode();need(len(raw)<100_000_000,'File too large');need(not p.exists()or p.read_bytes()==raw,'Immutable output differs '+str(p));p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(raw);return pin(p)
def rawsave(n,raw):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);need(not p.exists()or p.read_bytes()==raw,'Changed raw fixture');p.write_bytes(raw);return pin(p)
def load(cp):
 c=json.loads(core.read_pin(pin(cp)));cap=json.loads((R/'campaign-code/theory401/prep/predecessor-capture-v1.json').read_bytes());old=json.loads(core.read_pin(cap['checked_service_prefix']));need(len(old['services'])==210,'Wrong predecessor');need(c['root_adjudicated']is True and len(c['services'])==2,'Root contracts required');return c,cap,old

def freeze(cp):
 c,cap,old=load(cp);cases=[];pins=[pin(cp),cap['current_search'],cap['current_manual'],cap['checked_service_prefix'],pin(__file__),pin('apoly/checked_source_service.py'),pin('apoly/checked_source_service_qualified.py')]
 for r in c['services']:
  pins.extend([r['implementation'],*r['dependencies'],*r['evidence']])
  for kind in ('positive','changed','hostile'):
   cases.append(dict(service=r['id'],kind=kind,input=r[kind+'_example'],expected='guard-rejected'if kind=='hostile'else'checked'))
  q=json.loads(core.read_pin(r['positive_example']));key='terms'if 'perpetuity'in r['id']else'precision'
  mutations={'wrong-schema':dict(q,schema='changed-schema'),'extra-field':dict(q,extra=0),'missing-field':{k:v for k,v in q.items()if k!=key},'boolean':dict(q,**{key:True}),'lower-bound':dict(q,**{key:0}),'upper-bound':dict(q,**{key:4097 if key=='terms'else 65}),'float-count':dict(q,**{key:float(q[key])})}
  if key=='terms':
   for label,value in [('exponent','1e10'),('decimal','0.5'),('double-slash','1//2'),('negative-denominator','1/-2'),('zero-denominator','1/0'),('spaces',' 1'),('huge-rational','1'*101),('boolean-rational',True),('negative-value','-1')]:mutations['rational-'+label]=dict(q,threshold=value)
  for kind,value in mutations.items():cases.append(dict(service=r['id'],kind=kind,input=save('inputs/'+r['id']+'-'+kind+'.json',value),expected='preflight-rejected'if kind=='wrong-schema'else'guard-rejected'))
 raw=[]
 for label,b in {'duplicate':b'{"schema":0,"schema":1}','nonfinite':b'{"x":NaN}','truncated':b'{"x":','invalid-utf8':b'\xff','deep-array':b'['*1000+b'0'+b']'*1000,'oversize':b' '*2049,'non-dict':b'[]','boolean':b'true'}.items():raw.append(dict(kind=label,input=rawsave('inputs/raw-'+label+'.json',b)))
 for p in pins:core.read_pin(p)
 save('input-pins-v2.json',dict(schema='Theory401RuntimeFrozenInputs-v1',candidate_count=2,inherited_service_count=210,pins=list({p['path']:p for p in pins}.values()),automatic_promotions=0,live_aliases_pinned=False))
 save('frozen-cases-v2.json',dict(schema='Theory401RuntimeProspectiveCases-v1',contracts=pin(cp),cases=cases,raw_cases=raw,automatic_promotions=0))
 print('FROZEN',len(cases),'cases and',2*len(raw),'direct raw controls',flush=True)

def run(cp):
 c,cap,old=load(cp);suite=json.loads((D/'frozen-cases-v2.json').read_bytes());need(suite['contracts']==pin(cp),'Contracts changed');by={r['id']:r for r in c['services']};inputpins=json.loads((D/'input-pins-v2.json').read_bytes())
 for p in inputpins['pins']:core.read_pin(p)
 results=[];positive={}
 for case in suite['cases']:
  try:o,code=core.execute(by[case['service']],qualified.strict_input(core.read_pin(case['input'])))
  except(ValueError,TypeError,UnicodeError,RecursionError)as e:o=dict(status='preflight-rejected',reason=str(e));code=2
  need(o['status']==case['expected'],str(case)+' '+str(o));need(not o.get('stderr'),'Unexpected stderr')
  if o['status']=='checked':positive[case['service'],case['kind']]=o['output']
  out=save('outputs/'+case['service']+'-'+case['kind']+'.json',dict(result=o,exit_code=code));results.append(dict(case,output=out,status=o['status']));print(case['service'],case['kind'],o['status'],flush=True)
 cech1=positive['t401-original-cech-frobenius','positive'];cech2=positive['t401-original-cech-frobenius','changed'];mod=3**20
 need(len(cech1['sparse_entries'])==len(cech2['sparse_entries'])==10,'Cech entries')
 for a,b in zip(cech1['sparse_entries'],cech2['sparse_entries']):need(a['column']==b['column']and a['row']==b['row']and a['F_residue']==b['F_residue']%mod and a['V_reverse_residue']==b['V_reverse_residue']%mod,'Precision compatibility')
 for k,v in positive.items():
  if 'perpetuity'in k[0]:
   for field in ('E_tail_power_upper','tail_probability_upper','uniform_Laplace_error_upper'):
    lo,hi=map(Fraction,v[field]);need(0<=lo<=hi,'Ordered rational certified interval')
   need(v['sample_evaluation_included']is False and v['native_ports']==0,'Tail not sampler')
 parsers=[]
 for r in c['services']:
  for case in suite['raw_cases']:
   raw=core.read_pin(case['input'])
   try:
    if len(raw)>r['max_input_bytes']:raise ValueError('Input byte budget')
    core.execute(r,qualified.strict_input(raw))
   except (ValueError,TypeError,UnicodeError,RecursionError)as e:rejection=str(e)
   else:raise ValueError('Raw preflight accepted '+case['kind'])
   prefix=['./campaign-code/theory361/run-python.sh']if r['environment']=='sage'else[sys.executable,'-B'];cmd=[*prefix,r['implementation']['path'],*[case['input']['path']if a=='{input}'else a for a in r['arguments']]]
   p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=120);out=json.loads(p.stdout);need(p.returncode==2 and out['status']=='guard-rejected'and not p.stderr,'Direct raw guard failed')
   parsers.append(dict(service=r['id'],case=case,command=cmd,preflight_rejection=rejection,output=out,exit_code=p.returncode))
 controls=[]
 for r in c['services']:
  for p in [r['implementation'],*r['dependencies']]:
   for k,v in [('sha256','0'*64),('bytes',p['bytes']+1),('path','../outside-repository')]:
    try:core.read_pin(dict(p,**{k:v}))
    except (ValueError,OSError)as e:reason=str(e)
    else:raise ValueError('Altered dependency accepted')
    controls.append(dict(service=r['id'],dependency=p,changed_field=k,rejection=reason))
 public=[]
 for r in c['services']:
  cmd=[sys.executable,'-B','apoly/checked_source_service_qualified.py','--config',cap['current_search']['path'],'execute',r['id'],'--input',r['positive_example']['path']];p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=120);o=json.loads(p.stderr);need(p.returncode==2 and o['reason']=='Unknown exact checked-service identity','Unadmitted became public');public.append(dict(command=cmd,exit_code=p.returncode,output=o))
 proposal=copy.deepcopy(old)
 for k in ('candidate_registry','current_authority_decision'):proposal.pop(k,None)
 proposal.update(services=[*old['services'],*c['services']],previous_registry=cap['checked_service_prefix'],inherited_services=210,new_services=2,root_admission_pending=True,root_adjudicated=False,runtime_review_only=True,current_admission_status='CANDIDATE-RUNTIME-REVIEW-ONLY',automatic_promotions=0)
 reg=save('proposed-service-registry-v1.json',proposal)
 for p in inputpins['pins']:core.read_pin(p)
 rr=save('runtime-results-v2.json',dict(schema='Theory401RuntimeResults-v1',status='PASS',contracts=pin(cp),cases=results,raw_parser_controls=parsers,dependency_controls=controls,public_unadmitted_controls=public,precision20_vs64_compatible=True,actual_dispatch=True,automatic_promotions=0,registry_mutated=False,public_admission_performed=False))
 save('review-v1.json',dict(schema='Theory401CandidateRuntimeAdmissionReview-v1',status='PASS',automatic_promotions=0,public_admission_performed=False,registry_mutated=False,admitted_native_ports=0,reviewed_contracts=pin(cp),proposed_service_registry=reg,inherited_service_count=210,proposed_service_count=212,new_services=2,total_services=212,input_pins=pin(D/'input-pins-v2.json'),runtime_results=rr,frozen_configuration=cap['current_search'],frozen_manual=cap['current_manual'],prospective_case_count=len(results),raw_parser_controls=len(parsers),altered_dependency_controls=len(controls),public_unadmitted_controls=len(public),case_status_counts=dict(Counter(r['status']for r in results)),mathematical_admission_boundary='Actual bounded CLI dispatch and strict rejection only; independent mathematics review and root admission remain separate. No native composition or atlas promotion.',root_adoption_required=True,guards=[g for r in c['services']for g in r['guards']]))
 print('PASS',len(results),len(parsers),len(controls),flush=True)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('stage',choices=['freeze','run']);p.add_argument('--contracts',required=True);a=p.parse_args();globals()[a.stage](a.contracts)
