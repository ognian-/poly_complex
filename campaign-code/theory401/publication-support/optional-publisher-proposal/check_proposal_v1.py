"""Independent bounded proposal checks; no publication or old mathematics replay."""
from pathlib import Path
from hashlib import sha256
import ast,copy,importlib.util,json
R=Path(__file__).resolve().parents[4];D=Path(__file__).parent
def pin(path):
 b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):return json.loads((R/path).read_bytes())
def need(ok,msg):
 if not ok:raise ValueError(msg)
sp=importlib.util.spec_from_file_location('optional_search_proposed',D/'optional_search_admission_v1.py');h=importlib.util.module_from_spec(sp);sp.loader.exec_module(h)
for name in ('optional_search_admission_v1.py','publish_scoped_math_v12.py','run_publication_v18.py'):
 ast.parse((D/name).read_text())
root_admission='campaign-code/theory401/root/optional-search-admission-v1.json'
root_decisions='campaign-code/theory401/root/publication-decisions-v999.json'
template=read(str((D/'optional-search-admission-template-v1.json').relative_to(R)))
def make(admission=None,has_selection=True):
 a=copy.deepcopy(template if admission is None else admission)
 if admission is None:a.update(root_adjudicated=True,status='ADMITTED-OPTIONAL-RETRIEVAL')
 virtual={root_admission:(json.dumps(a,sort_keys=True,indent=2)+'\n').encode()}
 def vp(path):
  if path in virtual:
   b=virtual[path];return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
  return pin(path)
 def vr(path):return json.loads(virtual[path])if path in virtual else read(path)
 decisions=dict(root_adjudicated=True,automatic_promotions=0)
 if has_selection:decisions['optional_search_admission']=vp(root_admission)
 virtual[root_decisions]=(json.dumps(decisions,sort_keys=True,indent=2)+'\n').encode()
 return dict(root_publication_decisions=vp(root_decisions)),vr,vp,a
contract,vr,vp,admission=make();selection=h.validate_optional_search(contract,vr,vp)
cfg=read('theory400-search-current-v1.json');out=h.install_optional_search(cfg,selection)
assert cfg==read('theory400-search-current-v1.json')
assert {k:v for k,v in out.items()if k!=h.KEY}==cfg
assert out['entrypoint']==cfg['entrypoint'] and out['native_composition_extension']==cfg['native_composition_extension'] and out['data']==cfg['data']
assert h.validate_installed_optional_search(out,selection)
c,r,p,a=make(has_selection=False);assert h.validate_optional_search(c,r,p)is None and h.install_optional_search(cfg,None)==cfg
controls=[]
for field,value in [('root_adjudicated',False),('status','ROOT-REVIEW-PENDING'),('adjudicated_by','agent'),('automatic_promotions',True),('default_backend_changed',True),('native_execution',True),('configuration_key','entrypoint'),('metadata_qualification','BM25 uses field weights')]:
 a=copy.deepcopy(admission);a[field]=value;c,r,p,_=make(a)
 try:h.validate_optional_search(c,r,p)
 except ValueError as e:controls.append(dict(case=field,reason=str(e)))
 else:raise ValueError('Hostile admitted '+field)
for role in ['proposal','evaluation','independent_review','question_freeze','operator_dependency']:
 a=copy.deepcopy(admission);a[role]['sha256']='0'*64;c,r,p,_=make(a)
 try:h.validate_optional_search(c,r,p)
 except ValueError as e:controls.append(dict(case='changed-'+role,reason=str(e)))
 else:raise ValueError('Stale evidence admitted '+role)
a=copy.deepcopy(admission);a['approved_fragment']['modes']=['new-model'];c,r,p,_=make(a)
try:h.validate_optional_search(c,r,p)
except ValueError as e:controls.append(dict(case='changed-fragment',reason=str(e)))
else:raise ValueError('Unreviewed fragment admitted')
altered=copy.deepcopy(out);altered[h.KEY]['native_execution']=True
try:h.validate_installed_optional_search(altered,selection)
except ValueError as e:controls.append(dict(case='activation-changed-optional-fragment',reason=str(e)))
else:raise ValueError('Altered frozen fragment passed activation')

# Execute the actual assembler's pure display qualification function against
# the actual frozen401 native/trajectory receipts, not an imitation schema.
source='campaign-code/theory401/publication-prep/assemble_records_v13.py'
tree=ast.parse((R/source).read_text());functions=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in ('qualify_trajectory_display','qualify_trajectory_display_legacy')]
assert len(functions)==2
seen=set()
def check_refs(value):
 if isinstance(value,dict):
  if {'path','bytes','sha256'}<=set(value):
   ref={k:value[k]for k in ('path','bytes','sha256')}
   key=(ref['path'],ref['sha256'],ref['bytes'])
   if key not in seen:assert pin(ref['path'])==ref;seen.add(key)
  else:
   for v in value.values():check_refs(v)
 elif isinstance(value,list):
  for v in value:check_refs(v)
ns=dict(read=read,pin=pin,check_refs=check_refs,require=need,raw_bytes=lambda path:(R/path).read_bytes())
exec(compile(ast.Module(body=functions,type_ignores=[]),source,'exec'),ns)
ev='campaign-code/theory401/review-runtime/trajectory/evaluation-v1.json';qp='campaign-code/theory401/review-runtime/trajectory/publication-qualification-v1.json'
qualified,runtime=ns['qualify_trajectory_display'](read(ev),pin(ev),read(qp),pin(qp))
assert qualified['useful_partial_constructions']['counts_by_policy']=={'typed-forward':2,'typed-reverse':2}
assert [runtime[k]for k in ('local_supporting_engine_rules','local_supporting_engine_interfaces','inherited_Source_rules','inherited_Source_interfaces','current_entrypoint_rule_union','current_entrypoint_interface_union')]==[25,33,427,439,430,440]
required={'training_effective_sample_size','canonical_mathematical_families','temporal_holdout','whole_lineage_holdout','policy_results','leakage_audit','useful_partial_constructions','bounded_no_path','comparison_limit'}
assert required<=qualified.keys() and qualified['training_effective_sample_size']==0

runner=ast.parse((D/'run_publication_v18.py').read_text());scripts=next(ast.literal_eval(n.value)for n in runner.body if isinstance(n,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='SCRIPTS'for t in n.targets))
assert scripts==dict(publish='publish_scoped_math_v12.py',assemble='assemble_records_v13.py',continuity='finalize_continuity_v9.py')
publisher=(D/'publish_scoped_math_v12.py').read_text();assert publisher.index('optional_search=validate_optional_search')<publisher.index('record_ref=freeze')
assert publisher.index('cfg=install_optional_search')<publisher.index("freeze('theory401-search-current-v1.json',cfg)")
outcome=dict(schema='Theory401OptionalPublisherProposalChecks-v1',status='PASS-PROPOSAL',automatic_promotions=0,authoritative_engine_changed=False,root_adoption_required=True,optional_admission_positive=True,no_admission_no_change=True,default_native_data_preserved=True,hostile_controls=controls,assembler_qualification=dict(actual_source=pin(source),actual_evaluation=pin(ev),actual_qualification=pin(qp),exact_refs_checked=len(seen),useful_partials=qualified['useful_partial_constructions']['counts_by_policy'],runtime_counts={k:v for k,v in runtime.items()if isinstance(v,int)}),runner_scripts=scripts,optional_validation_precedes_first_freeze=True,configuration_fragment_installed_before_config_freeze=True,actual_complete_publication_plan_run=False,scope='Pure admission/installation/activation guards and actual assembler qualification were executed. Full publication preview requires root final inputs and adopted sibling files; no mathematical computation or ledger append was replayed.')
p=D/'validation-v1.json';assert not p.exists();p.write_text(json.dumps(outcome,indent=2,sort_keys=True)+'\n')
print('PASS optional15hostiles; actual assembler qualification; unchanged native/data/default; no publication')
