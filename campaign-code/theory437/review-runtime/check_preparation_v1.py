"""Read-only baseline/publisher audit plus rejection-only builder probes."""
from pathlib import Path
from hashlib import sha256
import importlib.util,json,subprocess,sys
ROOT=Path(__file__).resolve().parents[3];HERE=Path(__file__).resolve().parent
PUB=ROOT/'campaign-code/theory437/publication'
def pin(p):
 b=p.read_bytes();return {'path':str(p.relative_to(ROOT)),'bytes':len(b),'sha256':sha256(b).hexdigest()}
def load_ref(ref):
 assert pin(ROOT/ref['path'])==ref;return json.loads((ROOT/ref['path']).read_bytes())
basepath=ROOT/'theory436-search-current-v1.json';baseline=json.loads(basepath.read_bytes())
assert sha256(basepath.read_bytes()).hexdigest()=='4ef8d6820b51119ea4ef939d7bc16c664e36086596abdc108e280a6de637ffbf'
lib=load_ref(baseline['reviewed_frontier']['manifest']);records=[]
for row in lib['libraries']:records.extend(load_ref(row['records'])['records'])
assert len(records)==len({r['id'] for r in records})==4341
registry=load_ref(baseline['checked_source_services']['manifest']);services=registry['services']
assert len(services)==len({r['id'] for r in services})==432
previous=load_ref(baseline['previous_documentation_configuration']);assert previous['immutable_configuration']=='theory435-search-current-v2.json';prevreg=load_ref(previous['checked_source_services']['manifest'])
assert len(prevreg['services'])==429 and services[:429]==prevreg['services']
repaired=next(r for r in services if r['id']=='t421-octic-marked-recipe-checked-v1')
assert repaired['implementation']['path']=='campaign-code/theory435/publication/service-compatibility/octic_marked_recipe_service_v2.py'
frontends=[]
for name in ('reviewed_frontier_qualified_435.py','current_atlas_search_qualified_435.py'):
 p=pin(ROOT/'apoly'/name);assert p in baseline['reviewed_frontier']['operator_dependencies'];frontends.append(p)
rules=baseline['runtime_revision']['native_rules'];interfaces=baseline['runtime_revision']['native_interfaces']
for name in ('native_composition_extension','native_principal_product_extension','native_recorder_continuation_extension','native_recorder_principal_extension'):
 rules+=baseline[name]['new_native_rules'];interfaces+=baseline[name]['new_native_interfaces']
assert (rules,interfaces)==(436,443)
# Reject-only executable audit: no root admission is fabricated.
cmd=[sys.executable,str(PUB/'publish_admitted_v1.py'),'--admission','campaign-code/theory437/publication/admission-template-v1.json','--version','999']
assert not (PUB/'outputs-v999').exists()
z=subprocess.run(cmd,cwd=ROOT,capture_output=True,text=True)
assert z.returncode!=0 and 'Explicit root publication admission required' in z.stderr
assert not (PUB/'outputs-v999').exists() and not (PUB/'publication-stage-v999.json').exists()
(HERE/'unadmitted-builder-stderr-v1.txt').write_text(z.stderr)
sys.path.insert(0,str(PUB));import publish_admitted_v1 as publisher
for v in (0,-1,True):
 try:publisher.stage('campaign-code/theory437/publication/admission-template-v1.json',v)
 except ValueError as e:assert str(e)=='Positive stage version required'
 else:raise AssertionError('invalid stage version accepted')
# Read source structure without invoking binding or writing stage outputs.
source=(PUB/'publish_admitted_v1.py').read_text();delta=(PUB/'atlas_delta_v1.py').read_text();binder=(PUB/'bind_services_v2.py').read_text()
assert "len(old_registry['services']) == 432" in source and '== 4341' in source
assert "registry['services'][:432] == old_registry['services']" in source
assert "for k in ('data','runtime_revision','entrypoint')" in source
assert "'apoly/reviewed_frontier_qualified_435.py'" in source
assert 'root_adjudicated=False' in binder and 'child_success_status' in binder and 'child_reject_status' in binder
# Builder parsing is intentionally recorded as a trusted pinned-document boundary.
permissive=json.loads('{"automatic_promotions":1,"automatic_promotions":0}')
assert permissive=={'automatic_promotions':0}
output={'schema':'Theory437IndependentPrepublicationEngineering-v1','status':'PASS_WITH_BOUNDARIES','automatic_promotions':0,
 'baseline':pin(basepath),'baseline_records':4341,'baseline_services':432,'inherited_435_services_verbatim':429,'native_rules':rules,'native_interfaces':interfaces,
 'frontends_unchanged':frontends,'repaired421_inherited':True,'unadmitted_template_rejected':True,'invalid_version_rejected':[0,-1,True],
 'publisher':pin(PUB/'publish_admitted_v1.py'),'atlas_builder':pin(PUB/'atlas_delta_v1.py'),'active_binder':pin(PUB/'bind_services_v2.py'),
 'source_review':['Root-adjudicated record/service selection required.','Exact Theory436 baseline hash and counts required.','Historical registries appended verbatim; repaired421 checked.','Old qualification hashes/replacement IDs checked; compact overlay appended.','Record callable service IDs must resolve to registry.','Atlas/grammar/coordinate deltas append and preserve parent chains; no native additions.','Output writes target publication/outputs-vN; no current alias installation.'],
 'nonblocking_findings':['README active binding commands still name v1; actual frozen bindings and notes use v2.','Root preparation/staging documents use ordinary JSON parsing and are trusted pinned inputs; strict hostile JSON boundary is provided by the public wrapper, not these builders.','No final selected root admission/configuration exists in this review scope; actual public configured route remains pending.'],
 'root_admission_performed':False,'publication_staged':False,'aliases_activated':False}
(HERE/'engineering-review-v1.json').write_text(json.dumps(output,indent=2)+'\n')
print(json.dumps({k:v for k,v in output.items() if k in ('status','baseline_records','baseline_services','native_rules','native_interfaces')}))
