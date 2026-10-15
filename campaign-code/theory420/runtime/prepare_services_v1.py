from common420_v1 import *
import re,copy
def closure(entry):
 todo=[entry];seen=set()
 while todo:
  p=todo.pop()
  if p in seen:continue
  seen.add(p)
  if p.endswith('.py'):
   for q in re.findall(r'''['"](campaign-code/[^'"]+\.(?:py|json|json.gz))['"]''',(ROOT/p).read_text()):
    if (ROOT/q).is_file():todo.append(q)
 rows=[]
 for p in sorted(seen):
  row=dict(pin(p),snapshot_path=p);raw=(ROOT/p).read_bytes()
  if p in ['campaign-code/theory406/analytic/npt_rotation_v1.py','campaign-code/theory407/analytic/npt_joint_v1.py']:
   old=b"Path('/home/ogi-agent/github/poly_complex')";new=b'Path(__file__).resolve().parents[3]';assert raw.count(old)==1
   row['relocation']={'old':old.decode(),'new':new.decode(),'count':1};raw=raw.replace(old,new)
  row['snapshot_sha256']=sha256(raw).hexdigest();rows.append(row)
 return rows
def main():
 a='campaign-code/theory420/analytic/';i='campaign-code/theory420/integral-history/';g='campaign-code/theory420/geometry/'
 specs=[
 dict(family='conditional-entropy',entrypoint=a+'conditional_entropy_certificate_v1.py',function='certificate',call_style='dict',input_schema='Theory420ConditionalEntropyRequest-v1',output_schema='Theory420ConditionalEntropyCertificate-v1',receiver='actual54-current419-conditional-NPT',positive=read(a+'npt-request-1-v1.json'),changed=read(a+'npt-request-2-v1.json'),evidence=[a+'candidate-contracts-v1.json',a+'npt-certificate-1-v1.json'],guards=['Fixed normalized current419 state on M27 directsum M27, q=2/5, lambda=17/10; mix canonical rational 0<mix<=1e-6; source factor exactly1/2.','Exact positivity, trace, retained NPT minors and outward entropy decomposition. Universal faithful-state lower bound is a separate written proof; no optimum claim.']),
 dict(family='selected-laplace',entrypoint=a+'selected_laplace_v1.py',function='evaluate',call_style='dict',input_schema='Theory420SelectedLaplaceRequest-v1',output_schema='Theory420SelectedLaplaceOutput-v1',receiver='original-k1-r2-Gamma-selected-law',positive=read(a+'selected-laplace-request-v1.json'),changed=dict(read(a+'selected-laplace-request-v1.json'),u='3',a='2',s_real='1/2',s_imag='-1/3'),evidence=[a+'candidate-contracts-v1.json',a+'selected-laplace-output-v1.json'],guards=['Original selected k1,r2 law; integer a1..4,u1/4..12,Re(s)0..3,|Im(s)|<=1; Re(s)=0 only at s=0; bounded rational inputs.','Error1e-10..1e-4. Full complex integration disks reject denominator zero; finite radius and positivity guards may refuse. No unselected k2 observer or physical clock identified.']),
 dict(family='fair-recorder',entrypoint=i+'fair_recorder_v1.py',function='execute',call_style='kwargs',input_schema='Theory420FairRecorderRequest-v1',output_schema='Theory420FairRecorderOutput-v1',receiver='actual-fixed-triangular-TM-seven-rule-recorder',positive=dict(schema='Theory420FairRecorderRequest-v1',receiver='actual-fixed-triangular-TM-seven-rule-recorder',bits=[0,1,1,0,1,0],budget=1000000,checkpoint=None),changed=dict(schema='Theory420FairRecorderRequest-v1',receiver='actual-fixed-triangular-TM-seven-rule-recorder',bits=[1,0,0,1,0,1,1,0,0,1],budget=1000000,checkpoint=None),evidence=[i+'candidate-executable-contracts-v1.json',i+'fair-recorder-v1.json'],guards=['Fixed eight-state64instruction triangular one-head program and actual seven-rule recorder, binary prefix1..128, budget1..1million; checkpoints reconstructed exactly.','Triangular fairness under a single external infinite iid fair tape; finite execution does not realize iid law, continuous exact output, physical clock, arbitrary native program or linear-cost recorder.']),
 dict(family='adaptive-cech-fv',entrypoint=g+'hyperelliptic_cech_service_v1.py',function='compute',call_style='kwargs',input_schema='Theory420AdaptiveCechFVRequest-v1',output_schema='Theory420OriginalCechFV-v1',receiver='actual-y2-x5minus1-or-x7minus1-at3-original-cech',positive=dict(schema='Theory420AdaptiveCechFVRequest-v1',receiver='actual-y2-x5minus1-or-x7minus1-at3-original-cech',genus=2,precision=5,prime=3,basis='original-cech'),changed=dict(schema='Theory420AdaptiveCechFVRequest-v1',receiver='actual-y2-x5minus1-or-x7minus1-at3-original-cech',genus=3,precision=7,prime=3,basis='original-cech'),evidence=[g+'service-candidates-v1.json',g+'hyperelliptic-adaptive-output-v1.json'],guards=['Actual A5/J7 original integral Cech basis at3; genuine integer genus2 or3, precision1..32.','Computed modulo3^precision with requested-precision tail dependency; F^tJF=3J, FV=VF=3I, cup=-2J. No changed curve, marking, AS3/PD/Nygaard/solid or marked Hodge class conversion.'])]
 rows=[];cases=[]
 for s in specs:
  spec={k:s[k]for k in ['family','entrypoint','function','call_style','input_schema','output_schema','receiver']};spec.update(fields=list(s['positive']),dependencies=closure(s['entrypoint']),worker=pin(D/'worker_v1.py'),max_input_bytes=524288 if s['family']=='fair-recorder' else 4096,worker_timeout_seconds=240,forbidden_live_roots=[str(ROOT),str(ROOT.parent/'poly-assist')])
  man=put(s['family']+'-dependencies-v1.json',spec);p=D/(s['family'].replace('-','_')+'_service_v1.py');p.write_text('from snapshot_adapter_v1 import main\nif __name__=="__main__":raise SystemExit(main('+repr(man['path'])+','+repr(man['sha256'])+'))\n')
  row=dict(id='t420-'+s['family']+'-checked-v1',family=s['family'],name='Theory420 '+s['family'],implementation=pin(p),dependency_manifest=man,dependencies=[pin(D/'snapshot_adapter_v1.py'),pin(D/'common420_v1.py'),pin(D/'worker_v1.py'),man,pin('campaign-code/theory361/run-python.sh'),pin('campaign-code/theory358/run-python.sh'),*[{k:v for k,v in d.items()if k!='snapshot_path'}for d in spec['dependencies']]],evidence=[pin(p)for p in s['evidence']],input_schema=s['input_schema'],output_schema=s['output_schema'],environment='sage',arguments=['--input','{input}'],timeout_seconds=300,max_input_bytes=spec['max_input_bytes'],capability='checked-instance',native_source_port=False,native_composable=False,automatic_promotions=0,guards=s['guards'],authority='Candidate guarded computation; mathematical review and root admission required.')
  for label,q in [('positive',s['positive']),('changed',s['changed'])]:
   pp=put('requests/'+s['family']+'-'+label+'-v1.json',q);row[label]=pp;cases.append(dict(family=s['family'],label=label,input=pp,expected_success=True))
  b=s['positive'];raw=json.dumps(b);bad={'duplicate':raw[:-1]+',"schema":'+json.dumps(s['input_schema'])+'}','extra':json.dumps(dict(b,unknown=1)),'wrong-receiver':json.dumps(dict(b,receiver='marked-Hodge-class')),'nonfinite':raw[:-1]+',"nonfinite":NaN}'}
  if s['family']=='conditional-entropy':bad.update(boolean=json.dumps(dict(b,mix=True)),range=json.dumps(dict(b,mix='1/100')),branch=json.dumps(dict(b,source_factor='1')))
  elif s['family']=='selected-laplace':bad.update(boolean=json.dumps(dict(b,a=True)),range=json.dumps(dict(b,a='5')),branch=json.dumps(dict(b,s_real='0',s_imag='1/2')),noncanonical=json.dumps(dict(b,a='4/2')))
  elif s['family']=='fair-recorder':bad.update(boolean=json.dumps(dict(b,bits=[True,0])),range=json.dumps(dict(b,budget=1000001)),checkpoint=json.dumps(dict(b,checkpoint={'head':True})))
  else:bad.update(boolean=json.dumps(dict(b,precision=True)),range=json.dumps(dict(b,precision=33)),branch=json.dumps(dict(b,basis='changed-marking')),prime=json.dumps(dict(b,prime=5)))
  for label,txt in bad.items():
   pp=D/'requests'/(s['family']+'-'+label+'-v1.json');pp.write_text(txt+'\n');cases.append(dict(family=s['family'],label=label,input=pin(pp),expected_success=False))
  row['dependencies'].append(pin(D/'byte_cache_v1.py'));rows.append(row)
 put('candidate-service-contract-proposals-v1.json',dict(schema='Theory420CandidateServiceContracts-v1',services=rows,root_adjudicated=False,automatic_promotions=0))
 old=read(read('theory419-search-current-v1.json')['checked_source_services']['manifest']['path']);reg=copy.deepcopy(old);reg['services']+=rows;reg.update(candidate_registry=True,root_adjudicated=False,root_admission_pending=True,new_services=4,inherited_services=len(old['services']),automatic_promotions=0)
 history_keys=['current_candidate_declaration','current_admission_status','current_authority_decision','previous_registry','previous_candidate','mathematics_changed','review_fixture_only','public_admission_performed','runtime_review_only']
 reg['inherited_registry_metadata_419']={k:reg.pop(k)for k in history_keys if k in reg}
 reg.update(previous_registry=read('theory419-search-current-v1.json')['checked_source_services']['manifest'],current_admission_status='CANDIDATE-ROOT-ADMISSION-PENDING',public_admission_performed=False,current_candidate_declaration=dict(status='CANDIDATE_ROOT_ADMISSION_PENDING',current_service_count=293,inherited_exact_prefix=289,new_candidates=4,root_adjudicated=False,public_admission_performed=False,current_authority='Four scoped checked-instance candidates; separate root admission required. Historical admission metadata applies only to inherited419 prefix.'))
 put('proposed-service-registry-v1.json',reg);put('detached-suite-v1.json',dict(schema='Theory420DetachedSuite-v1',before_execution=True,cases=cases,automatic_promotions=0));print('Prepared four roles',len(cases))
if __name__=='__main__':main()
