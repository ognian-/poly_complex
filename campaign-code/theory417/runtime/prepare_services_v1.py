from common417_v1 import *
import copy,datetime
MK='campaign-code/theory417/root/marking/';AN='campaign-code/theory417/analytic/'
RT='campaign-code/theory417/runtime/'
specs=[
 dict(family='principal174',entrypoint=MK+'catalog_principal174_v2.py',function='construct',environment='python',input_schema='Theory417Principal174Request-v1',output_schema='Theory417Principal174Response-v1',max_input_bytes=20000,deps=[MK+'principal174-compilation-v1.json'],guards=['Fixed K3, marking and retained individual algebraic places;192 genuine integers bounded100000.','Full rank174 fixed-catalog integral kernel, actual determinant DAG; no arbitrary geometric relation.']),
 dict(family='product312',entrypoint=MK+'product312_witness_service_v2.py',function='construct',environment='python',input_schema='Theory417OriginalProduct312Request-v1',output_schema='Theory417OriginalProduct312Response-v1',max_input_bytes=20000,deps=[MK+'product312-compilation-v1.json',MK+'catalog_principal174_v2.py',MK+'principal174-compilation-v1.json'],guards=['Original fixed352 product catalog, fixed F1/F2 ideals and original marking only.','Full original312 integral kernel; arbitrary CH2, transport and correspondence composition remain open.']),
 dict(family='selected-offset-mellin',entrypoint=AN+'selected_offset_mellin_v1.py',function='evaluate',environment='sage',input_schema='Theory417OffsetMellinRequest-v1',output_schema='Theory417OffsetMellinOutput-v1',max_input_bytes=4096,deps=['campaign-code/theory412/analytic/regularized_normalizer_v1.py','campaign-code/theory361/run-python.sh'],guards=['Original k1 r2 Gamma selected law; q=shape+offset, offset1..3,2offset<u<=12; exact positive normalizer and certified radius.','Finite numerical/tail budget may refuse; no general complex Mellin strip.']),
 dict(family='normal-ancillary-entropy',entrypoint=AN+'normal_ancillary_entropy_v2.py',function='evaluate',environment='sage',input_schema='Theory417NormalAncillaryEntropyRequest-v1',output_schema='Theory417NormalAncillaryEntropyOutput-v1',max_input_bytes=4096,deps=['campaign-code/theory416/analytic/quantum-haar-output-v1.json','campaign-code/theory361/run-python.sh'],guards=['Actual81 UHF Gamma-DX; arbitrary normal spatial ancillary algebra and finite Araki relative entropy.','Window(0,4],time[0,10000]; no instantaneous MLSI or optimal constant.']),
 dict(family='gamma-gem-prefix',entrypoint=AN+'gamma_gem_prefix_v2.py',function='evaluate',environment='sage',input_schema='Theory417GammaGEMPrefixRequest-v1',output_schema='Theory417GammaGEMPrefixOutput-v1',max_input_bytes=10000,deps=['campaign-code/theory361/run-python.sh'],guards=['Finite named streams, rational noninteger shape, external independent infinite uniform stream premise.','Deterministic prefixes prove containment only; finite selection does not control infinite unbounded-mark tail.'])]

def main():
 put('question-proposal-freeze-v1.json',dict(schema='Theory417RuntimeQuestionProposal-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),before_new_runtime_execution=True,prospective_native=pin('campaign-code/theory417/root/native-construction-proposal-v1.json'),question='Execute actual full174 rational function then original fixed-factor geometric pullback, retaining non-scalar payload and fixed support.',proposal='Two isolated typed rules and five bounded checked-instance services. Compare symbolic forward/reverse ranking with exact checker budgets.',source_conditioning='Existing producer code and root mathematical packets observed; no blind first-origin claim.',inherited_counts=dict(rules=434,interfaces=442,services=276),automatic_promotions=0))
 sources=read(AN+'service-candidates-v1.json')['services']
 reqfiles={'principal174':MK+'principal174-new_quartic-request-v1.json','product312':MK+'product312-mixed_two_supports-request-v1.json','selected-offset-mellin':sources[0]['checks'][0]['request']['path'],'normal-ancillary-entropy':sources[1]['checks'][0]['request']['path'],'gamma-gem-prefix':sources[2]['checks'][0]['request']['path']}
 services=[];cases=[]
 for spec in specs:
  deps=closure([spec['entrypoint'],*spec['deps']]);man={k:spec[k]for k in ['family','entrypoint','function','input_schema','output_schema','max_input_bytes']};man['dependencies']=deps
  mp=put(spec['family']+'-dependencies-v1.json',man)
  wrapper=D/(spec['family'].replace('-','_')+'_service_v1.py');wrapper.write_text('from strict_adapter_v1 import main\nif __name__=="__main__":raise SystemExit(main('+repr(mp['path'])+','+repr(mp['sha256'])+'))\n')
  row={k:spec[k]for k in ['family','entrypoint','function','environment','input_schema','output_schema','max_input_bytes','guards']}
  row.update(id='t417-'+spec['family']+'-checked-v1',name='Theory417 '+spec['family'],implementation=pin(wrapper),dependency_manifest=mp,dependencies=[pin(D/'strict_adapter_v1.py'),pin(D/'common417_v1.py'),mp]+deps,evidence=[pin('campaign-code/theory417/root/native-construction-proposal-v1.json')],arguments=['--input','{input}'],timeout_seconds=180,capability='checked-instance',native_source_port=False,native_composable=False,automatic_promotions=0,authority='Candidate computational service; root mathematical/runtime admission required.')
  req=read(reqfiles[spec['family']]);changed=copy.deepcopy(req)
  if spec['family']=='principal174':changed['divisor_coefficients']=[-2*x for x in req['divisor_coefficients']]
  elif spec['family']=='product312':changed['cycle_coefficients']=[-2*x for x in req['cycle_coefficients']]
  elif spec['family']=='selected-offset-mellin':changed['u']='5'
  elif spec['family']=='normal-ancillary-entropy':changed['window']='2/3';changed['time']='7'
  else:changed['u']='7/2';changed['selection_shape']='2/3'
  for label,request,success in [('positive',req,True),('changed',changed,True),('hostile',dict(req,receiver='changed-receiver'),False)]:
   p=put('requests/'+spec['family']+'-'+label+'-v1.json',request);row[label]=p;cases.append(dict(family=spec['family'],label=label,input=p,expected_success=success))
  raw=json.dumps(req);bad={'duplicate':raw[:-1]+',"schema":"'+spec['input_schema']+'"}','nonfinite':'{"schema":"'+spec['input_schema']+'","x":NaN}','extra':json.dumps(dict(req,unannounced=True)),'oversize':' '*(spec['max_input_bytes']+1),'deep':'['*20+'0'+']'*20,'wrong-schema':json.dumps(dict(req,schema='InjectedConstructedFunction417'))}
  for label,text in bad.items():
   p=D/'requests'/(spec['family']+'-'+label+'-v1.json');p.write_text(text+'\n');cases.append(dict(family=spec['family'],label=label,input=pin(p),expected_success=False))
  services.append(row)
 contracts=put('candidate-service-contract-proposals-v1.json',dict(schema='Theory417CandidateServiceContracts-v1',services=services,root_adjudicated=False,automatic_promotions=0))
 cfg=read(D/'search-current-snapshot-v1.json');old=read(cfg['checked_source_services']['manifest']['path']);reg=copy.deepcopy(old);reg['services']+=services
 reg.update(candidate_registry=True,root_adjudicated=False,root_admission_pending=True,new_services=5,inherited_services=len(old['services']),previous_registry=cfg['checked_source_services']['manifest'],automatic_promotions=0)
 reg['current_candidate_declaration']={'public_admission_performed':False,'root_adjudicated':False,'historical_flags_boundary':'Inherited review_fixture_only/public_admission_performed fields retain predecessor candidate provenance. Current authoritative admission is a separate root receipt, never inferred from those historical fields.'}
 put('proposed-service-registry-v1.json',reg);put('detached-suite-v1.json',dict(schema='Theory417DetachedSuite-v1',before_execution=True,contracts=contracts,cases=cases,automatic_promotions=0))
 print('Prepared',len(services),'services; inherited',len(old['services']))
if __name__=='__main__':main()
