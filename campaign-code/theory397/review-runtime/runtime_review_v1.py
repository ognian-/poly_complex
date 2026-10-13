"""Prospective review of exact public execution core; never manufactures admission."""
from pathlib import Path
from hashlib import sha256
from fractions import Fraction as Q
from collections import Counter
import copy,json,sys,subprocess

R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'))
import checked_source_service as core
import checked_source_service_qualified as qualified

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,x):
 p=D/n;p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n');return pin(p)
def clone(x):return copy.deepcopy(x)
def H(x):return sha256(core.canonical(x)).hexdigest()
def load():
 cp=R/sys.argv[2];contracts=json.loads(cp.read_text());rows=contracts['services'];by={r['arguments'][1]:r for r in rows}
 cfg=json.loads((R/'theory396-search-current-v1.json').read_text())
 inherited,_,_,_=qualified.load(R/'theory396-search-current-v1.json')
 assert len(inherited)==195 and len(rows)==3 and not {r['id']for r in rows}&{r['id']for r in inherited}
 return cp,contracts,rows,by,cfg,inherited
def freeze():
 cp,contracts,rows,by,cfg,inherited=load()
 refs=[pin(cp),pin(R/'theory397-baseline.json'),pin(R/'theory396-search-current-v1.json'),pin(R/'theory396-search-manual-v1.md'),pin(R/'apoly/checked_source_service.py'),pin(R/'apoly/checked_source_service_qualified.py'),pin(Path(__file__)),cfg['checked_source_services']['manifest']]
 for row in rows:
  for ref in [row['implementation'],*row['dependencies'],*row['evidence'],*[row[k+'_example']for k in ('positive','changed','hostile')]]:
   core.read_pin(ref);refs.append(ref)
 save('input-pins-v1.json',dict(schema='Theory397RuntimeFrozenInputs-v1',pins=list({r['path']:r for r in refs}.values()),baseline_commit=json.loads((R/'theory397-baseline.json').read_text())['repository_commit'],frozen_before_current_runtime_execution=True,automatic_promotions=0))
 base={k:json.loads((R/row['positive_example']['path']).read_text())for k,row in by.items()};cases=[]
 def add(name,key,z,status='checked'):cases.append(dict(id=name,service=key,input=z,expected=status))
 for key,row in by.items():
  for kind in ('positive','changed','hostile'):add(key+'-'+kind,key,json.loads((R/row[kind+'_example']['path']).read_text()),'guard-rejected'if kind=='hostile'else'checked')
 for key,z in base.items():
  for tag,field,value in [('wrong-receiver','receiver','unsupplied-original-physical-receiver'),('extra-field','extra',0)]:
   p=clone(z);p[field]=value;add(key+'-'+tag,key,p,'guard-rejected')
  p=clone(z);p.pop('receiver');add(key+'-missing-receiver',key,p,'guard-rejected')
  p=clone(z);p['schema']='WrongSchema';add(key+'-wrong-schema',key,p,'preflight-rejected')
 changes=[('zeta','producer','direct-spectrum','direct-at-removable'),('zeta','mode','heat-mellin','gamma-removable'),('zeta','s',dict(real='1',imag='0'),'real-pole-one'),('zeta','trace','normalized-PF-state','wrong-trace'),('zeta','absolute_bits',True,'bool-bits'),('zeta','absolute_bits',81,'precision-budget'),('zeta','s',dict(real='-9',imag='0'),'removable-domain'),('zeta','s',dict(real='3',imag='1/0'),'bad-rational'),('nativebar','word',[[True,0,0,0],[0,0,0,0]],'bool-coordinate'),('nativebar','word',[[0,0,0,0]]*5,'arity-five'),('nativebar','word',[[0,-1,0,0],[0,0,0,0]],'negative-coordinate'),('nativebar','state','physical-stationary-occupation','wrong-state'),('damping','a','2/6','unreduced-rational'),('damping','derivative_order',True,'bool-order'),('damping','theta_interval',['0','1'],'nonpositive-theta'),('damping','p','2','threshold-equality')]
 for key,field,value,tag in changes:
  z=clone(base[key]);z[field]=value;add(key+'-'+tag,key,z,'guard-rejected')
 z=clone(base['damping']);z.update(claim='independent-two-leg',legs=['A','A']);add('damping-shared-labels','damping',z,'guard-rejected')
 z=clone(base['damping']);z.update(claim='independent-two-leg',legs=['A','B']);add('damping-distinct-labels-partial','damping',z)
 z=clone(base['damping']);z.update(claim='same-copy-trace',p='7/3');add('damping-between-thresholds','damping',z)
 for name,re,im,method,mode in [('shared-expansion','7/2','-3/2','meromorphic-expansion','zeta'),('shared-spectrum','7/2','-3/2','direct-spectrum','zeta'),('heat-expansion','5/2','2','meromorphic-expansion','heat-mellin'),('heat-spectrum','5/2','2','direct-spectrum','heat-mellin'),('negative-eight','-8','0','meromorphic-expansion','zeta')]:
  z=clone(base['zeta']);z.update(s=dict(real=re,imag=im),producer=method,mode=mode,absolute_bits=80);add('zeta-'+name,'zeta',z)
 raw={'duplicate-key':b'{"schema":"x","schema":"x"}','nonfinite':b'{"x":NaN}','truncated':b'{"schema":','deep':b'['*1500+b'0'+b']'*1500,'invalid-utf8':b'\xff','oversize':b' '*65537+b'{}'}
 rawrefs=[]
 for name,b in raw.items():
  p=D/'inputs'/('raw-'+name+'.json');p.parent.mkdir(exist_ok=True);p.write_bytes(b);rawrefs.append(dict(id=name,input=pin(p)))
 for c in cases:c['input_pin']=save('inputs/'+c['id']+'.json',c['input'])
 save('frozen-cases-v1.json',dict(schema='Theory397ProspectiveRuntimeCases-v1',contracts=pin(cp),cases=cases,raw_parser_controls=rawrefs,authority='Exact public strict parser and core.execute; no root admission is forged. Frozen inherited public registry must reject every new candidate identity.',automatic_promotions=0))
 print('FROZEN',len(cases),'cases plus',len(rawrefs),'parser controls',flush=True)
def run():
 cp,contracts,rows,by,cfg,inherited=load();f=json.loads((D/'frozen-cases-v1.json').read_text());assert f['contracts']==pin(cp)
 pins=json.loads((D/'input-pins-v1.json').read_text())['pins']
 for p in pins:core.read_pin(p)
 outcomes=[]
 for c in f['cases']:
  core.read_pin(c['input_pin'])
  try:result,code=core.execute(by[c['service']],qualified.strict_input(core.canonical(c['input'])));status=result['status']
  except (ValueError,TypeError,RecursionError)as e:result=dict(status='preflight-rejected',reason=str(e));code=2;status=result['status']
  ref=save('outputs/'+c['id']+'.json',dict(result=result,exit_code=code));assert status==c['expected'],(c['id'],status,result)
  outcomes.append(dict(id=c['id'],service=by[c['service']]['id'],expected=c['expected'],status=status,output=ref));print(c['id'],status,flush=True)
 raws=[]
 for c in f['raw_parser_controls']:
  b=core.read_pin(c['input']);reason=''
  try:
   if len(b)>65536:raise ValueError('Input byte budget')
   core.execute(rows[0],qualified.strict_input(b));raise AssertionError('Raw hostile accepted')
  except (ValueError,UnicodeError,RecursionError)as e:reason=str(e)
  command=['./campaign-code/theory361/run-python.sh',rows[0]['implementation']['path'],'--service','zeta','--input',c['input']['path']]
  res=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=60)
  out=json.loads(res.stdout);assert res.returncode==2 and out['status']=='guard-rejected',(c['id'],res.stdout,res.stderr)
  raws.append(dict(case=c['id'],public_preflight='rejected',reason=reason,direct_exit=res.returncode,direct=out,input=c['input']))
 publics=[]
 for row in rows:
  command=[sys.executable,'apoly/checked_source_service_qualified.py','--config','theory396-search-current-v1.json','execute',row['id'],'--input',row['positive_example']['path']]
  res=subprocess.run(command,cwd=R,capture_output=True,text=True,timeout=60);out=json.loads(res.stderr)
  assert res.returncode==2 and out['reason']=='Unknown exact checked-service identity'
  publics.append(dict(id=row['id'],command=command,exit_code=res.returncode,output=out))
 comparisons=[]
 for prefix in ('shared','heat'):
  left=json.loads((D/'outputs'/('zeta-'+prefix+'-expansion.json')).read_text())['result']['output'];right=json.loads((D/'outputs'/('zeta-'+prefix+'-spectrum.json')).read_text())['result']['output']
  for k in ('real_interval','imag_interval'):
   a,b=map(Q,left[k]);c,d=map(Q,right[k]);assert max(a,c)<=min(b,d)
  assert left['schema']==right['schema'] and left['argument']==right['argument'] and left['mode']==right['mode']
  comparisons.append(dict(case=prefix,real_and_imaginary_intervals_overlap=True,same_output_sort=True,independent_producer_algorithms=True))
 distinct=json.loads((D/'outputs/damping-distinct-labels-partial.json').read_text())['result']['output'];assert 'not inferred from strings'in distinct['dependency']
 for p in pins:core.read_pin(p)
 old=json.loads(core.read_pin(cfg['checked_source_services']['manifest']));proposal=clone(old)
 for k in ('candidate_registry','current_authority_decision'):proposal.pop(k,None)
 proposal.update(services=[*inherited,*rows],previous_registry=cfg['checked_source_services']['manifest'],inherited_services=195,new_services=3,root_admission_pending=True,root_adjudicated=False,runtime_review_only=True,current_admission_status='CANDIDATE-RUNTIME-REVIEW-ONLY',automatic_promotions=0)
 assert proposal['services'][:195]==inherited and len(proposal['services'])==198
 reg=save('proposed-service-registry-v1.json',proposal)
 save('runtime-results-v1.json',dict(schema='Theory397ProspectiveRuntimeResults-v1',status='PASS',contracts=pin(cp),proposed_service_registry=reg,case_count=len(outcomes),outcomes=outcomes,raw_guard_controls=raws,public_unadmitted_controls=publics,same_output_comparisons=comparisons,status_counts=dict(Counter(x['status']for x in outcomes)),automatic_promotions=0,public_admission_performed=False,registry_mutated=False,source_effort=dict(substantive_review_units=12,protected_paper_to_execution_units=0)))
 print('PASS exact public core:',len(outcomes),'cases,6 parser controls,3 unadmitted controls;198 candidate registry',flush=True)
if __name__=='__main__':{'freeze':freeze,'run':run}[sys.argv[1]]()
