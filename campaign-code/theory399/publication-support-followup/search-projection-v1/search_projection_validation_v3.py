"""Exact search-only zero-port encoding projection; no authority mutation."""
from pathlib import Path
from hashlib import sha256
import copy,json

CERTIFICATE='campaign-code/theory399/root/search-native-ports-projection-v1.json'

def need(ok,why):
 if not ok:raise ValueError(why)

def canonical(x):
 return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()

def row_hash(x):return sha256(canonical(x)).hexdigest()

def file_pin(root,path):
 root=Path(root).resolve()
 need(type(path)is str and not Path(path).is_absolute(),'Relative string input path required')
 p=root/path
 need(p.resolve().is_relative_to(root)and not p.is_symlink()and p.resolve()==p,'Contained literal input required')
 raw=p.read_bytes();return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def project_record(row):
 need(type(row)is dict and 'native_ports'in row,'Explicit record port encoding required')
 ports=row['native_ports']
 need((type(ports)is int and ports==0)or(type(ports)is list and len(ports)==0),'Only explicit zero ports can be projected')
 result=copy.deepcopy(row);result['native_ports']=0
 return result

def validate_records(original,projected):
 need(type(original)is list and type(projected)is list and len(original)==len(projected)>0,'Exact nonempty record lists required')
 need(len({r['id']for r in original})==len(original),'Duplicate original record identity')
 associations=[]
 for source,target in zip(original,projected):
  need(type(target)is dict and type(target.get('native_ports'))is int and target['native_ports']==0,'Projected port encoding must be integer zero')
  need(project_record(source)==target,'Projection changed a field beyond native_ports')
  associations.append(dict(record_id=source['id'],source_record_sha256=row_hash(source),projected_record_sha256=row_hash(target),changed_fields=['native_ports']if type(source['native_ports'])is list else []))
 return associations

def validate(root,configuration):
 root=Path(root).resolve();inputs={}
 def pin(path):return file_pin(root,path)
 def read(ref):
  if type(ref)is str:ref=pin(ref)
  need(pin(ref['path'])==ref,'Changed exact projection input: '+ref['path']);inputs[ref['path']]=ref
  return json.loads((root/ref['path']).read_bytes())
 certificate=read(CERTIFICATE)
 need(certificate['root_adjudicated']is True and certificate['adjudicated_by']=='root'and type(certificate['automatic_promotions'])is int and certificate['automatic_promotions']==0,'Projection requires separate root encoding admission')
 need(certificate['mathematical_authority_expansion']is False and certificate['new_native_ports']==0 and certificate['new_mathematical_results']==0,'Encoding projection cannot expand authority')
 source=read(certificate['source_records']);target=read(certificate['projected_records'])
 need(len(source['records'])==75 and all(type(r['native_ports'])is list and r['native_ports']==[]for r in source['records']),'Expected exact75 source empty-port-list records')
 expected=copy.deepcopy(source);expected['records']=[project_record(r)for r in source['records']]
 need(expected==target,'Projected document changed beyond the75 encoding fields')
 associations=validate_records(source['records'],target['records']);need(associations==certificate['record_hash_associations'],'Projection association mismatch')
 selection=read(certificate['source_selection']);need(selection['records']==source['records'],'Original admission differs from exact current mathematical selection')
 oldadmission=read(certificate['source_admission']);admission=read(configuration['reviewed_frontier']['manifest'])['libraries'][-1]['admission'];newadmission=read(admission)
 need(oldadmission['status']=='ADMITTED-SCOPED-WITH-GUARDS'and oldadmission['adjudicated_by']=='root','Original mathematical admission absent')
 need(len(oldadmission['decisions'])==len(source['records']),'Original decision count differs')
 for row,decision in zip(source['records'],oldadmission['decisions']):
  need(row['id']==decision['id']and row_hash(row)==decision['record_sha256'],'Original admission hash mismatch')
 newexpected=copy.deepcopy(oldadmission)
 for row,decision in zip(target['records'],newexpected['decisions']):decision['record_sha256']=row_hash(row)
 newexpected.update(original_admission=certificate['source_admission'],original_records=certificate['source_records'],search_encoding_admission=pin(CERTIFICATE))
 need(newadmission==newexpected,'Projected admission changed mathematical authority')
 oldmanifest=read(certificate['source_frontier_manifest']);manifest=read(configuration['reviewed_frontier']['manifest'])
 mexpect=copy.deepcopy(oldmanifest);mexpect['libraries'][-1]=dict(oldmanifest['libraries'][-1],admission=admission,records=certificate['projected_records']);mexpect.update(previous_search_manifest=certificate['source_frontier_manifest'],search_encoding_admission=pin(CERTIFICATE))
 need(manifest==mexpect,'Search manifest changed inherited library or nonencoding content')
 original_qualification=read(certificate['source_qualifications']);qualification=read(configuration['reviewed_frontier']['current_receiver_qualifications'])
 qexpected=copy.deepcopy(original_qualification);qexpected.update(original_qualifications=certificate['source_qualifications'],search_encoding_admission=pin(CERTIFICATE),source_projected_record_hash_associations=associations)
 need(qualification==qexpected,'Original17 qualification mathematics or hashes changed')
 need(len(qualification['qualifications'])==17 and not({r['id']for r in source['records']}&{q['record_id']for q in qualification['qualifications']}),'Qualification intersection assumption changed')
 oldconfig=read(certificate['source_configuration'])
 allowed={'documentation_revision','immutable_configuration','immutable_manual','manual','previous_documentation_configuration','documentation_change','current_documentation_ancestry','reviewed_frontier','search_encoding_admission','policy_bound_native_search'}
 need({k:v for k,v in configuration.items()if k not in allowed}=={k:v for k,v in oldconfig.items()if k not in allowed},'Configuration changed native/runtime/service dependencies')
 spec=copy.deepcopy(oldconfig['reviewed_frontier']);spec['manifest']=configuration['reviewed_frontier']['manifest'];spec['current_receiver_qualifications']=configuration['reviewed_frontier']['current_receiver_qualifications']
 need(configuration['reviewed_frontier']==spec,'Reviewed search configuration changed beyond manifest/qualification pins')
 policy=copy.deepcopy(oldconfig['policy_bound_native_search']);policy['prepare']=policy['prepare'].replace('theory399-search-current-v1.json','theory399-search-current-v2.json')
 need(configuration['policy_bound_native_search']==policy,'Native policy route changed beyond current configuration recipe')
 need(configuration['search_encoding_admission']==pin(CERTIFICATE),'Current configuration omits exact root encoding admission')
 need(configuration['immutable_configuration']=='theory399-search-current-v2.json'and configuration['immutable_manual']==configuration['manual']=='theory399-search-manual-v2.md','Wrong current repair snapshot identities')
 for ref in inputs.values():need(pin(ref['path'])==ref,'Input changed during projection verification')
 return dict(status='PASS',source_records=75,projected_records=75,changed_fields=['native_ports'],new_mathematical_results=0,new_native_ports=0,automatic_promotions=0,certificate=pin(CERTIFICATE),source_admission_exact=True,original17_qualifications_exact=True,source_projected_hash_associations=associations,inputs=list(inputs.values()))
