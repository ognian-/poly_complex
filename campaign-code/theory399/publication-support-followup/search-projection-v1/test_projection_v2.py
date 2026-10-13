"""Strict projection controls and unchanged real owner on an isolated preview root."""
from pathlib import Path
from hashlib import sha256
import copy,importlib.util,json,os,sys,tempfile
sys.dont_write_bytecode=True
from search_projection_validation_v2 import project_record,validate_records,validate
R=Path(__file__).resolve().parents[4];D=Path(__file__).parent
def pin(p):
 raw=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(raw),sha256=sha256(raw).hexdigest())
def fail(fn):
 try:fn()
 except (ValueError,KeyError,TypeError):return
 raise AssertionError('Hostile projection accepted')
mapping=json.loads((D/'previews-v2/destination-map-v1.json').read_text())
files={r['destination']['path']:R/r['preview']['path']for r in mapping['files']}
source=json.loads((R/'atlas-deltas/theory399/reviewed-records-v1.json').read_text())['records']
target=json.loads(files['atlas-deltas/theory399/reviewed-records-v2.json'].read_text())['records']
assert len(validate_records(source,target))==75
rejects=0
for value in [False,True,None,1,-1,0.0,'0','',{},(),[0],[False],{'ports':[]}]:
 row=copy.deepcopy(source[0]);row['native_ports']=value;fail(lambda:project_record(row));rejects+=1
for value in [False,True,None,[],1,-1,0.0,'0','',{},(),[0]]:
 rows=copy.deepcopy(target);rows[0]['native_ports']=value;fail(lambda:validate_records(source,rows));rejects+=1
for field,value in [('statement','Changed mathematical statement'),('guards',[]),('full_parent_closed',True),('authority_class','formally-verified'),('id','other-record')]:
 rows=copy.deepcopy(target);rows[0][field]=value;fail(lambda:validate_records(source,rows));rejects+=1
rows=copy.deepcopy(target);rows.reverse();fail(lambda:validate_records(source,rows));rejects+=1
rows=copy.deepcopy(target);rows[0]['extra']=0;fail(lambda:validate_records(source,rows));rejects+=1
module_spec=importlib.util.spec_from_file_location('reviewed_frontier_qualified',R/'apoly/reviewed_frontier_qualified.py')
module=importlib.util.module_from_spec(module_spec);module_spec.loader.exec_module(module)
with tempfile.TemporaryDirectory(prefix='.t399-zero-port-projection-',dir=D)as td:
 shadow=Path(td);linked=set()
 def link(path):
  normalized=os.path.normpath(path)
  if normalized in linked:return
  original=files.get(path,R/path);out=(shadow/path).resolve()
  assert not Path(path).is_absolute()and out.is_relative_to(shadow)
  out.parent.mkdir(parents=True,exist_ok=True);os.link(original,out);linked.add(normalized)
 def doc(ref):
  path=ref['path']if type(ref)is dict else ref;link(path)
  return json.loads((shadow/path).read_text())
 for path in files:link(path)
 cfg=doc('theory399-search-current-v2.json');cert=doc(cfg['search_encoding_admission'])
 for key in ['source_records','source_admission','source_selection','source_frontier_manifest','source_qualifications','source_configuration','source_manual']:
  link(cert[key]['path'])
 for ref in cfg['reviewed_frontier']['operator_dependencies']:link(ref['path'])
 manifest=doc(cfg['reviewed_frontier']['manifest'])
 for library in manifest['libraries']:
  doc(library['admission']);records=doc(library['records'])
  for row in records['records']:
   for ref in row['evidence']:link(ref['path'])
 q=doc(cfg['reviewed_frontier']['current_receiver_qualifications'])
 for row in q['qualifications']:
  for ref in row['evidence']:link(ref['path'])
 result=validate(shadow,cfg);assert result['status']=='PASS'
 owner=module.QualifiedReviewedFrontier(cfg,root=shadow)
 try:
  info=owner.info();assert info['records']==1729
  byid={r['id']:r for r in owner._records}
  assert all(owner.current_view(byid[row['id']])==row for row in target)
  anchors=[]
  for ordinal in [1,24,75]:
   row=next(r for r in target if r['ordinal']==ordinal)
   matched=owner.query(row['id'],1)['matches'][0]
   assert matched['exact_address']is True and matched['record']==row
   anchors.append(row['id'])
  owner.verify()
 finally:owner.close()
 linked_count=len(linked)
report=dict(schema='Theory399SearchEncodingProjectionControls-v2',status='PASS',automatic_promotions=0,implementation=pin(Path(__file__)),validator=pin(D/'search_projection_validation_v2.py'),preview_map=pin(D/'previews-v2/destination-map-v1.json'),actual_owner=pin(R/'apoly/reviewed_frontier_qualified.py'),strict_hostile_cases=rejects,source_projected_exact_records=75,original_qualification_rows_preserved=17,isolated_actual_qualified_owner=True,isolated_library_records=1729,isolated_full_current_views_checked=75,isolated_exact_query_anchors=anchors,temporary_hardlinks=linked_count,authoritative_writes_performed=False,live_public_success_claim=False,remaining='Root review, immutable installation, alias activation and actual public validation remain required.')
p=D/'controls-v2.json';raw=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode();assert not p.exists()or p.read_bytes()==raw;p.write_bytes(raw);print(json.dumps(pin(p)));print('PASS32 hostile projection controls; unchanged actual owner loaded1729 rows and exact75 current views on isolated preview root')
