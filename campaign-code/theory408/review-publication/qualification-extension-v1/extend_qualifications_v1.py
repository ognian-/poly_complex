#!/usr/bin/env python3
"""Root-invoked append-only configuration extension; preparation is read-only.

All changes require an exact explicit admission. No records, services, atlas,
proofs, baseline, v1 snapshot or old qualification is rewritten.
"""
from pathlib import Path
from hashlib import sha256
import argparse,copy,json,os,tempfile,importlib.util,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'apoly').is_dir()and(p/'AGENTS.md').is_file())
D=Path(__file__).resolve().parent
OLD_CFG='theory408-search-current-v1.json';OLD_MAN='theory408-search-manual-v1.md'
NEW_CFG='theory408-search-current-v2.json';NEW_MAN='theory408-search-manual-v2.md'
NEW_Q='campaign-code/theory408/root/reviewed-record-receiver-qualifications-v2.json'
RECEIPT='campaign-code/theory408/root/current-qualification-extension-v1.json'
PACKET='campaign-code/theory408/review-publication/qualification-extension-v1/residual-amendments-v1.json'
MANUAL_NOTE='\nCurrent residual projection amendment: the eight historical plane/Fox-H entries\nnow expose the exact unfinished receiver in `remaining_operand`, preserving the\nold field as `historical_remaining_operand`. Their historical `next_exact_test`\nis explicitly superseded wherever it reopens completed all-plane or original-law\nexclusion work. The local (9,1) four-cumulant box is an input under its own guard;\noriginal (1,2), finite-Laplace/Fisher/native and broader parameter questions stay\ndistinct. All26 qualified IDs,237 services and earlier evidence remain unchanged.\n'
def need(ok,msg):
 if not ok:raise ValueError(msg)
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def encoded(x):return(json.dumps(x,sort_keys=True,ensure_ascii=False,indent=2,allow_nan=False)+'\n').encode()
def pin(path,data=None):
 p=Path(path);p=p if p.is_absolute()else R/p
 need(p.resolve().is_relative_to(R)and not p.is_symlink(),'Contained nonsymlink input')
 b=p.read_bytes()if data is None else data
 return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def checked(p):
 b=(R/p['path']).read_bytes();need(pin(p['path'])==p,'Changed pin '+p['path']);return b
def read(path):return json.loads((R/path).read_bytes())
def immutable(path,b):
 p=R/path;need(not p.is_symlink(),'Symlink output')
 if p.exists():need(p.read_bytes()==b,'Immutable output differs '+path);return
 p.parent.mkdir(parents=True,exist_ok=True)
 fd,tmp=tempfile.mkstemp(prefix='.'+p.name+'.',dir=p.parent)
 try:
  with os.fdopen(fd,'wb')as f:f.write(b);f.flush();os.fsync(f.fileno())
  try:os.link(tmp,p)
  except FileExistsError:need(p.read_bytes()==b,'Concurrent immutable output differs')
 finally:os.unlink(tmp)
def atomic_alias(path,b):
 p=R/path;need(not p.is_symlink(),'Symlink alias')
 fd,tmp=tempfile.mkstemp(prefix='.'+p.name+'.',dir=p.parent)
 try:
  with os.fdopen(fd,'wb')as f:f.write(b);f.flush();os.fsync(f.fileno())
  os.replace(tmp,p)
 finally:
  if os.path.exists(tmp):os.unlink(tmp)
def build(admission_path):
 a=read(admission_path)
 need(a.get('schema')=='Theory408ResidualQualificationAdmission-v1' and a.get('root_adjudicated')is True and a.get('adjudicated_by')=='root' and type(a.get('automatic_promotions'))is int and a['automatic_promotions']==0,'Explicit root residual qualification admission required')
 need(a['independent_review']==pin(PACKET),'Exact independent residual amendment required')
 need(a.get('authority_broadened')is False and a.get('mathematics_changed')is False,'Only current residual projection may change')
 cfg=read(OLD_CFG);qref=cfg['reviewed_frontier']['current_receiver_qualifications'];oldq=json.loads(checked(qref));packet=json.loads(checked(a['independent_review']))
 need(packet['previous_qualifications']==qref,'Current qualification predecessor differs')
 rows=a['amendments'];need(rows==packet['amendments'] and len(rows)==8,'Root must adopt all eight exact independent amendments')
 oldids=[q['record_id']for q in oldq['qualifications']];changed=[q['record_id']for q in rows]
 need(len(oldids)==len(set(oldids))==26 and len(set(changed))==8 and set(changed)<=set(oldids),'Qualification IDs changed')
 manifest=json.loads(checked(cfg['reviewed_frontier']['manifest']));byid={}
 for lib in manifest['libraries']:
  doc=json.loads(checked(lib['records']));byid.update({r['id']:r for r in doc['records']})
 qdoc=copy.deepcopy(oldq)
 for amendment in rows:
  index=oldids.index(amendment['record_id']);prior=oldq['qualifications'][index]
  need(amendment['prior_qualification_ref']==dict(manifest=qref,json_pointer='/qualifications/'+str(index)),'Exact prior qualification index differs')
  need(sha256(canonical(byid[prior['record_id']])).hexdigest()==prior['historical_record_sha256'],'Published historical record changed')
  source=amendment['qualified_consumer_ref'];doc=json.loads(checked(source['manifest']));current=doc['records'][int(source['json_pointer'].split('/')[-1])]
  need(current['remaining_operand'] in amendment['retained_residual'],'Current independently reviewed consumer residual omitted')
  need(prior['native_execution']is False and prior['automatic_promotions']==0 and amendment['automatic_promotions']==0,'Authority mutation')
  need(type(amendment['retained_residual'])is str and amendment['retained_residual'] and amendment['current_guard_additions'],'Empty residual or guard')
  for ref in amendment['evidence_additions']:checked(ref)
  q=copy.deepcopy(prior);q['previous_current_projection']=copy.deepcopy(prior);q['previous_current_projection_sha256']=sha256(canonical(prior)).hexdigest()
  q['retained_residual']=amendment['retained_residual'];q['current_guards'].extend(amendment['current_guard_additions']);q['evidence'].extend(amendment['evidence_additions'])
  q['current_residual_revision_provenance']=dict(root_admission=pin(admission_path),independent_amendment=pin(PACKET),qualified_consumer=source,scope='Current residual field and superseded historical next-test qualification only; no new mathematical authority.')
  need(q['current_statement']==prior['current_statement'] and q['current_guards'][:len(prior['current_guards'])]==prior['current_guards'] and q['evidence'][:len(prior['evidence'])]==prior['evidence'],'Prior statements/guards/evidence changed')
  qdoc['qualifications'][index]=q
 qdoc['current_append_only_extension']=dict(admission=pin(admission_path),previous_manifest=qref,correction=pin(PACKET),changed_record_ids=changed,added_record_ids=[],old_count=26,new_count=26,automatic_promotions=0)
 qb=encoded(qdoc);new=copy.deepcopy(cfg)
 new['reviewed_frontier']['current_receiver_qualifications']=pin(NEW_Q,qb)
 new['reviewed_frontier']['required_qualification_record_ids']=oldids
 new.update(documentation_revision='theory408-v2',immutable_configuration=NEW_CFG,immutable_manual=NEW_MAN,manual=NEW_MAN,previous_documentation_configuration=pin(OLD_CFG),current_qualification_extension_admission=pin(admission_path))
 new['documentation_change']='Correct eight historical current residual projections while retaining all26 qualified IDs. All89 current records,237 checked services, atlas/native interfaces and earlier snapshots remain unchanged.'
 new['policy_bound_native_search']['prepare']=cfg['policy_bound_native_search']['prepare'].replace(OLD_CFG,NEW_CFG)
 manual=(R/OLD_MAN).read_text().replace(OLD_CFG,NEW_CFG).replace(OLD_MAN,NEW_MAN)+MANUAL_NOTE
 cb=encoded(new);mb=manual.encode()
 allowed={'reviewed_frontier','documentation_revision','immutable_configuration','immutable_manual','manual','previous_documentation_configuration','current_qualification_extension_admission','documentation_change','policy_bound_native_search'}
 need(all(new[k]==cfg[k]for k in cfg if k not in allowed),'Unrelated configuration mutation')
 need(new['checked_source_services']==cfg['checked_source_services'] and cfg['checked_source_services']['services']==237,'237 services changed')
 need({k:v for k,v in new['reviewed_frontier'].items()if k not in('current_receiver_qualifications','required_qualification_record_ids')}=={k:v for k,v in cfg['reviewed_frontier'].items()if k not in('current_receiver_qualifications','required_qualification_record_ids')},'Frontier backend or written manifest changed')
 receipt=dict(schema='Theory408CurrentQualificationExtension-v1',status='ROOT-ADMITTED-APPEND-ONLY',automatic_promotions=0,adjudicated_by='root',root_adjudicated=True,admission=pin(admission_path),implementation=pin(__file__),correction=pin(PACKET),previous_configuration=pin(OLD_CFG),previous_manual=pin(OLD_MAN),previous_qualifications=qref,current_configuration=pin(NEW_CFG,cb),current_manual=pin(NEW_MAN,mb),current_qualifications=pin(NEW_Q,qb),qualified_record_count=26,changed_record_ids=changed,added_record_ids=[],services_unchanged=cfg['checked_source_services'],historical_records_unchanged=cfg['reviewed_frontier']['manifest'],native_runtime_unchanged=cfg['runtime_revision'],public_validation_required=True,successor_guard='Current exact residuals take precedence over historical next-test wording; completed original Fox-H and all-plane predicates remain inputs. All broader original receiver predicates and completed-local authority guards persist.')
 return {NEW_Q:qb,NEW_CFG:cb,NEW_MAN:mb,RECEIPT:encoded(receipt)}
def verify_installed(require_live=True):
 rec=read(RECEIPT);outputs=build(rec['admission']['path'])
 for p,b in outputs.items():need((R/p).read_bytes()==b,'Installed current extension differs '+p)
 if require_live:
  need((R/'search-current.json').read_bytes()==outputs[NEW_CFG]and(R/'search-manual.md').read_bytes()==outputs[NEW_MAN],'Live aliases must equal v2 snapshots')
 return rec

def normal_activation_preconditions():
 """Run every existing activation guard without exposing the v1 aliases."""
 folder=R/'campaign-code/theory408/publication-prep';sys.path.insert(0,str(folder))
 spec=importlib.util.spec_from_file_location('t408_original_activation_guard',folder/'run_publication_v3.py');m=importlib.util.module_from_spec(spec);spec.loader.exec_module(m)
 original=m.activate_aliases
 def dry_aliases(aliases,apply=False):
  need(apply is False,'Precondition call must be read-only')
  for alias,current,parent in aliases:
   new=NEW_CFG if alias=='search-current.json'else NEW_MAN
   need((R/alias).read_bytes()in[(R/current).read_bytes(),(R/parent).read_bytes(),(R/new).read_bytes()],'Unexpected live alias '+alias)
 m.activate_aliases=dry_aliases
 try:return m.activation(False)
 finally:m.activate_aliases=original

def main():
 parser=argparse.ArgumentParser();parser.add_argument('stage',choices=['plan','install','activate','verify']);parser.add_argument('--admission');parser.add_argument('--apply',action='store_true');args=parser.parse_args()
 if args.stage=='verify':print(json.dumps(verify_installed(),sort_keys=True,indent=2));return
 need(type(args.admission)is str,'Root admission path required');outputs=build(args.admission)
 if args.stage=='install'and args.apply:
  for p,b in outputs.items():immutable(p,b)
 if args.stage=='activate':
  verify_installed(require_live=False)
  normal_activation_preconditions()
  if args.apply:
   atomic_alias('search-current.json',outputs[NEW_CFG]);atomic_alias('search-manual.md',outputs[NEW_MAN]);verify_installed()
 print(json.dumps(dict(status='APPLIED'if args.apply and args.stage in('install','activate')else'DRY-RUN-PASS',stage=args.stage,outputs=[pin(p,b)for p,b in outputs.items()],automatic_promotions=0,public_checks_still_required=True),sort_keys=True,indent=2))
if __name__=='__main__':main()
