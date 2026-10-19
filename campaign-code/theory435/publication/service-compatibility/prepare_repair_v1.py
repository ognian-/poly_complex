"""Stage a root-admitted, arithmetic-preserving historical policy snapshot repair."""
from pathlib import Path
from hashlib import sha256
import argparse, copy, json, subprocess
ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
BASE = 'campaign-code/theory435/publication/service-compatibility/'
SID = 't421-octic-marked-recipe-checked-v1'
EXPECTED = '51fb37250a090e111bb82ccf6dc30a6972d529f9b81f520ff389262b4be13206'

def need(x, message):
    if not x: raise ValueError(message)
def raw(path):
    p = Path(path); q = ROOT/p
    need(not p.is_absolute() and '..' not in p.parts and q.resolve() == q, 'Noncanonical contained path')
    return q.read_bytes()
def encode(x): return (json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False)+'\n').encode()
def canonical(x): return encode(x).rstrip(b'\n')
def cp(path, b): return dict(path=path, bytes=len(b), sha256=sha256(b).hexdigest())
def pin(path): return cp(path, raw(path))
def write(path, b):
    p=ROOT/path; p.parent.mkdir(parents=True, exist_ok=True)
    need(not p.exists() or p.read_bytes()==b, 'Immutable output differs: '+path)
    p.write_bytes(b); return pin(path)
def read(path): return json.loads(raw(path))

def prepare():
    cfg = read('theory435-search-current-v1.json')
    registry = read(cfg['checked_source_services']['manifest']['path'])
    old = next(r for r in registry['services'] if r['id']==SID)
    previous_manifest = read(old['dependency_manifest']['path'])
    source = next(r for r in previous_manifest['dependencies'] if r['path']=='AGENTS.md')
    need(source['sha256']==EXPECTED and source['bytes']==9727, 'Unexpected historical policy')
    data = subprocess.check_output(['git','show','5bf84d767^:AGENTS.md'], cwd=ROOT)
    need(sha256(data).hexdigest()==EXPECTED and len(data)==9727, 'Git historical bytes mismatch')
    archived = write(BASE+'historical-AGENTS-before-detour-v1.md', data)
    manifest = copy.deepcopy(previous_manifest)
    for ref in manifest['dependencies']:
        if ref['path']=='AGENTS.md': ref['path']=archived['path']
    manifest_ref = write(BASE+'octic-marked-recipe-dependencies-v2.json', encode(manifest))
    wrapper = '''"""Historical421 recipe with byte-identical archived root-marker evidence."""\nimport sys\nfrom pathlib import Path\nsys.dont_write_bytecode = True\nROOT = Path(__file__).resolve().parents[4]\nsys.path.insert(0, str(ROOT/'campaign-code/theory421/runtime'))\nfrom snapshot_adapter_v1 import main\nif __name__ == '__main__':\n    raise SystemExit(main(%r, %r))\n''' % (manifest_ref['path'], manifest_ref['sha256'])
    wrapper_ref = write(BASE+'octic_marked_recipe_service_v2.py', wrapper.encode())
    row = copy.deepcopy(old)
    row['implementation']=wrapper_ref; row['dependency_manifest']=manifest_ref
    for i, ref in enumerate(row['dependencies']):
        if ref['path']==old['dependency_manifest']['path']: row['dependencies'][i]=manifest_ref
        elif ref['path']=='AGENTS.md': row['dependencies'][i]=dict(ref, path=archived['path'])
    row['historical_service_contract'] = dict(registry=cfg['checked_source_services']['manifest'],
        service_id=SID, record_sha256=sha256(canonical(old)).hexdigest(), original_bytes_preserved=True)
    row['evidence_snapshot_relocation'] = dict(original=source, archive=archived,
        private_snapshot_path='AGENTS.md', executed_bytes_identical=True,
        reason='Historical policy file is used only as a private worker root marker. Current campaign instructions remain the live AGENTS.md. Mathematical code and guards are unchanged.')
    row_ref=write(BASE+'replacement-contract-draft-v1.json', encode(row))
    proposal=dict(schema='Theory435ServiceEvidenceRepairAdmission-v1',adjudicated_by='root',root_adjudicated=False,
        automatic_promotions=0,implementation=pin(BASE+'prepare_repair_v1.py'),service_id=SID,
        original_configuration=pin('theory435-search-current-v1.json'),
        original_publication=pin('theory435-scoped-math-publication-v1.json'),
        original_registry=cfg['checked_source_services']['manifest'],
        original_admission=cfg['checked_source_services']['admission'],
        original_service_record_sha256=sha256(canonical(old)).hexdigest(),
        replacement_contract=row_ref,replacement_service_record_sha256=sha256(canonical(row)).hexdigest(),
        archived_evidence=archived,live_policy=pin('AGENTS.md'),
        dependency_manifest=manifest_ref,wrapper=wrapper_ref,
        manual_input=pin(BASE+'manual-input-v2.md'),
        independent_review=None,validation=None,
        decision='Replace one current service contract with a byte-identical historical root-marker snapshot adapter. Preserve all 428 other contracts, all 429 identities, all mathematical implementations, guards, authority and installed v1 evidence. No pin bypass or additional mathematical service.',
        additional_mathematical_services=0,native_ports=0)
    write(BASE+'repair-admission-template-v1.json', encode(proposal))
    print(json.dumps(dict(status='DRAFT-ONLY',template=BASE+'repair-admission-template-v1.json',replacement=row_ref)))

def stage(path):
    observed={}
    def observe(ref):
        need(type(ref) is dict and set(ref)=={'path','bytes','sha256'} and pin(ref['path'])==ref, 'Changed repair input')
        observed[ref['path']]=ref; return raw(ref['path'])
    a=json.loads(observe(pin(path)))
    need(a.get('schema')=='Theory435ServiceEvidenceRepairAdmission-v1' and a.get('root_adjudicated') is True
         and a.get('adjudicated_by')=='root' and type(a.get('automatic_promotions')) is int
         and a['automatic_promotions']==0 and a.get('service_id')==SID, 'Explicit root repair admission required')
    need(a['implementation']==pin(BASE+'prepare_repair_v1.py'), 'Changed repair implementation')
    for key in ('implementation','original_configuration','original_publication','original_registry','original_admission',
                'replacement_contract','archived_evidence','live_policy','dependency_manifest','wrapper','manual_input','independent_review','validation'):
        observe(a[key])
    cfg=json.loads(observe(a['original_configuration'])); oldreg=json.loads(observe(a['original_registry']))
    oldadm=json.loads(observe(a['original_admission'])); row=json.loads(observe(a['replacement_contract']))
    old=next(r for r in oldreg['services'] if r['id']==SID)
    need(len(oldreg['services'])==429 and sha256(canonical(old)).hexdigest()==a['original_service_record_sha256'], 'Wrong original service')
    need(sha256(canonical(row)).hexdigest()==a['replacement_service_record_sha256'], 'Wrong replacement contract')
    need(a['archived_evidence']['sha256']==EXPECTED and a['archived_evidence']['bytes']==9727, 'Historical bytes changed')
    allowed={'implementation','dependency_manifest','dependencies','historical_service_contract','evidence_snapshot_relocation'}
    need({k:v for k,v in row.items() if k not in allowed}=={k:v for k,v in old.items() if k not in allowed}, 'Mathematical service contract changed')
    need(row['implementation']==a['wrapper'] and row['dependency_manifest']==a['dependency_manifest'], 'Wrong wrapper binding')
    expected_dependencies=copy.deepcopy(old['dependencies'])
    for i,ref in enumerate(expected_dependencies):
        if ref['path']==old['dependency_manifest']['path']: expected_dependencies[i]=a['dependency_manifest']
        elif ref['path']=='AGENTS.md': expected_dependencies[i]=dict(ref,path=a['archived_evidence']['path'])
    need(row['dependencies']==expected_dependencies, 'Unexpected dependency replacement')
    dep=json.loads(observe(a['dependency_manifest'])); olddep=json.loads(observe(old['dependency_manifest']))
    expected_dep=copy.deepcopy(olddep)
    for ref in expected_dep['dependencies']:
        if ref['path']=='AGENTS.md':ref['path']=a['archived_evidence']['path']
    need(dep==expected_dep, 'Private worker inputs changed')
    for r in [row['implementation'],*row['dependencies'],*row['evidence']]:
        observe({k:r[k] for k in ('path','bytes','sha256')})
    for ref in [cfg['checked_source_services']['dispatcher'],*cfg['checked_source_services']['context_frontend_dependencies']]: observe(ref)
    out={}
    def put(dest,x,israw=False):
        b=x if israw else encode(x);out[dest]=b;return cp(dest,b)
    reg=copy.deepcopy(oldreg);reg['services']=[row if r['id']==SID else r for r in oldreg['services']]
    reg['historical_evidence_repair']=pin(path)
    registry=put('atlas-deltas/theory435/checked-source-services-v2.json',reg)
    adm=copy.deepcopy(oldadm);adm['registry']=registry;adm['historical_evidence_repair']=pin(path)
    for d in adm['decisions']:
        if d['id']==SID:d['record_sha256']=a['replacement_service_record_sha256']
    admission=put('campaign-code/theory435/root/checked-service-admission-v2.json',adm)
    cfg['checked_source_services']['manifest']=registry;cfg['checked_source_services']['admission']=admission
    cfg['current_service_evidence_relocation']=pin(path)
    cfg['previous_documentation_configuration']=a['original_configuration']
    cfg['documentation_revision']='theory435-v2';cfg['immutable_configuration']='theory435-search-current-v2.json'
    cfg['immutable_manual']=cfg['manual']='theory435-search-manual-v2.md'
    config=put('theory435-search-current-v2.json',cfg)
    manual=put('theory435-search-manual-v2.md',observe(a['manual_input']),True)
    pub=json.loads(observe(a['original_publication']))
    pub.update(schema='Theory435ScopedPublication-v2',immutable_mathematical_publication=a['original_publication'],
        operational_repair_admission=pin(path),checked_services=registry,current_checked_service_admission=admission,
        current_configuration=config,current_manual=manual,additional_mathematical_services_in_v2=0,
        same_service_ids=True,unchanged_other_service_contracts=428)
    publication=put('theory435-scoped-math-publication-v2.json',pub)
    for ref in observed.values():need(pin(ref['path'])==ref,'Repair input changed during staging')
    staged=[]
    for dest,b in out.items():
        staged.append(dict(destination=dest,staged=write(BASE+'outputs-v2/'+dest,b),intended=cp(dest,b)))
    report=dict(schema='Theory435ServiceRepairStage-v1',root_admission=pin(path),outputs=staged,
        inputs=list(observed.values()),publication=publication,installed=False,automatic_promotions=0)
    write(BASE+'repair-stage-v1.json',encode(report));print(json.dumps(dict(status='STAGED-NOT-INSTALLED',outputs=len(staged))))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--admission');a=p.parse_args()
    stage(a.admission) if a.admission else prepare()
