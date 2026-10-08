"""Read-only package-closure and receipt audit; no backend or math rerun."""
import ast
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT=Path('/home/ogi-agent/github/poly_complex')
OUT=Path('/tmp/theory356-runtime-review')
sys.dont_write_bytecode=True
sys.path.insert(0,str(ROOT))
sys.path.insert(0,str(ROOT/'apoly'))
EXPECTED='4037fde2f470775c73a020819db83dde6740347c2a34db61bc04d30c05ac9baf'

def digest(path):return sha256(path.read_bytes()).hexdigest()
def pin(path):return dict(path=str(path.relative_to(ROOT)),sha256=digest(path),bytes=path.stat().st_size)
def read(path):return json.loads((ROOT/path).read_text())

manifest_path=ROOT/'theory356-runtime-dependencies.json'
assert digest(manifest_path)==EXPECTED
manifest=read('theory356-runtime-dependencies.json')
pins={r['path']:r['sha256'] for r in manifest['pins']}
assert len(pins)==len(manifest['pins'])==1894
old=read('theory355-runtime-dependencies.json')
assert all(pins[r['path']]==r['sha256'] for r in old['pins'])
service_path=ROOT/'apoly/theory356_services.py'
service=service_path.read_text()
assignments=[node for node in ast.parse(service).body if isinstance(node,ast.Assign) and any(isinstance(t,ast.Name) and t.id=='DEPENDENCY_SHA' for t in node.targets)]
assert len(assignments)==1 and assignments[0].value.value==EXPECTED
active="DEPENDENCY_SHA = '"+EXPECTED+"'"
assert service.count(active)==1
pending=service.replace(active,"DEPENDENCY_SHA = 'PENDING'",1)
assert sha256(pending.encode()).hexdigest()==manifest['reviewed_unactivated_service']['sha256']

# Import the actual package initializer and EML module, without native constructor calls.
from apoly import eml_safe_compiler
from apoly import dimensional_equational
import sympy
executed=[]
for name,module in sorted(sys.modules.copy().items()):
    filename=getattr(module,'__file__',None)
    if not filename:continue
    path=Path(filename).resolve()
    if path.is_relative_to(ROOT/'apoly') and path.suffix=='.py':
        reference=pin(path)
        assert reference['path'] in pins,'executed local package module absent: '+reference['path']
        assert pins[reference['path']]==reference['sha256'],'executed local package hash differs: '+reference['path']
        executed.append(dict(module=name,**reference))
assert {'apoly/__init__.py','apoly/eml_safe_compiler.py','apoly/dimensional_equational.py'} <= {r['path'] for r in executed}

pairs=[('search-current.json','theory356-search-current.json'),('search-manual.md','theory356-search-manual.md')]
snapshot_checks=[]
for current,frozen in pairs:
    assert (ROOT/current).read_bytes()==(ROOT/frozen).read_bytes()
    assert pins[frozen]==digest(ROOT/frozen)
    snapshot_checks.append(dict(current=pin(ROOT/current),frozen=pin(ROOT/frozen),byte_identical=True))
config=read('search-current.json')
assert config['backend']=='theory356_live_search_current' and config['entrypoint']=='apoly/theory356_search.py'
publication=read('theory356-publication.json')
assert config['data']==publication['current']
for value in config['data'].values():assert pins[value]==digest(ROOT/value)
assert config['relation_backlog']['counts']==dict(distinct_exact_ids=2861,receipt_references=3131,slot_references=22135)

verification=read('literature/intake-backlog/theory356/verification-manifest.json')
verified_artifacts=[]
for row in verification['artifacts']+[verification['module_pin'],verification['test_pin']]:
    assert pins[row['path']]==row['sha256']
    assert digest(ROOT/row['path'])==row['sha256']
    assert (ROOT/row['path']).stat().st_size==row['bytes']
    verified_artifacts.append(row)
record=read('literature/intake-backlog/theory356/validation-receipt.json')
source=read('literature/intake-backlog/theory356/source-byte-validation-receipt.json')
assert record['status']==source['status']=='pass'
assert source['counts']==record['counts'] and source['counts']['slot_references']==22135
assert source['counts']['receipt_references']==3131 and source['counts']['distinct_exact_ids']==2861
assert source['source_bytes_checked'] is True and source['source_proof_reading_credit']==0
assert source['unique_source_pin_references']==10996
assert source['completion']==dict(manual_semantic_mapping_complete=False,original_slot_accounting_complete=True,receiver_local_adjudication_complete=False,required_source_reading_complete=False,source_theorem_verified=False)
assert verification['validation']['all_source_addresses_status']=='pass' and verification['tests']['exit_code']==0 and verification['tests']['count']==11

receipt=dict(schema='Theory356ActivatedPackageClosureAudit-v1',status='PASS',automatic_promotions=0,
    repository_mutated=False,full_service_executed_by_this_audit=False,native_math_replayed=False,
    source_byte_checks_replayed=False,actual_package_import_executed=True,
    runtime_manifest=pin(manifest_path),pin_count=len(pins),inherited_pin_count=len(old['pins']),
    inherited_hash_dictionary_unchanged=True,
    sole_activation=dict(service=pin(service_path),reviewed_pending_sha256=manifest['reviewed_unactivated_service']['sha256'],actual_reconstructed_pending_sha256=sha256(pending.encode()).hexdigest(),sole_digest_assignment=True),
    executed_package_modules=executed,all_executed_package_modules_pinned=True,
    python_version=sys.version,external_sympy_version=sympy.__version__,
    current_snapshot_checks=snapshot_checks,current_data_equals_publication=True,
    source_backlog=dict(verification_manifest=pin(ROOT/'literature/intake-backlog/theory356/verification-manifest.json'),verified_artifact_count=len(verified_artifacts),record_status=record['status'],source_address_status=source['status'],source_addresses=10996,counts=source['counts'],completion=source['completion'],source_proof_reading_credit=0,tests=verification['tests']),
    limits='This checks activated source/dependency equivalence, executed package imports and retained verification receipts; root native-probes/recipes provide actual backend executions.')
(OUT/'activated-closure-check.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','executed_local_modules':len(executed),'pin_count':len(pins),'verified_backlog_artifacts':len(verified_artifacts)}))
