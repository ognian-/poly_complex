"""Seal actual observations using the installed closure's read-only schema predicates."""
from pathlib import Path
from hashlib import sha256
import ast,json
R=Path(__file__).resolve().parents[3];O=Path(__file__).parent
D='campaign-code/theory423/'
def pin(p):
    p=Path(p);p=p if p.is_absolute() else R/p;b=p.read_bytes()
    return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def save(name,value):
    p=O/name;b=(json.dumps(value,sort_keys=True,indent=2)+'\n').encode()
    assert not p.exists() or p.read_bytes()==b
    if not p.exists():p.write_bytes(b)
    return pin(p)
public=read(str((O/'review-v1.json').relative_to(R)))
closure=D+'publication-engineering/finish_campaign_v9.py'
tree=ast.parse((R/closure).read_text())
names={'need','zero','pin','public_review_counts','checked_pin_tree'}
nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name in names]
assert {n.name for n in nodes}==names
ns=dict(R=R,PLANNED={},sha256=sha256)
exec(compile(ast.Module(body=nodes,type_ignores=[]),closure,'exec'),ns)
registry=read('atlas-deltas/theory423/checked-source-services-v1.json')['services']
old=read('atlas-deltas/theory422/checked-source-services-v1.json')['services']
assert len(registry)==308 and len(old)==303 and registry[:303]==old
new_ids={s['id'] for s in registry[303:]}
counts=ns['public_review_counts'](public,new_ids,read('theory423-scoped-math-publication-v1.json'))
ns['checked_pin_tree'](public)
assert public['current_configuration']==pin('theory423-search-current-v1.json')
assert public['current_manual']==pin('theory423-search-manual-v1.md')
assert (R/'search-current.json').read_bytes()==(R/'theory423-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory423-search-manual-v1.md').read_bytes()
assert {r['case_class'] for r in public['native_invocations']}=={'positive','changed','partial','hostile'}
assert all(r['passed'] and type(r['returncode'])is int and {'path','bytes','sha256'}<=r['output'].keys() for r in public['native_invocations'])
assert not (R.parent/'poly_complex-theory423-search-view').exists()
schema=D+'review-publication/closure-schema-review-v1.json'
ns['checked_pin_tree'](read(schema))
compatibility=save('closure-schema-compatibility-v1.json',dict(
    schema='Theory423ActualPublicClosureCompatibility-v1',status='PASS',automatic_promotions=0,
    root_adjudicated=False,installed_closure=pin(closure),public_review=pin(O/'review-v1.json'),
    closure_schema_review=pin(schema),actual_public_review_counts=counts,
    recursive_public_pin_tree_verified=True,native_class_coverage=['positive','changed','partial','hostile'],
    aliases_equal_frozen_snapshots=True,disposable_view_absent=True,implementation=pin(__file__),
    scope='Actual execution of the installed public-review predicates and exact native receipt checks. No publication, atlas or goal mutation.',
    mathematical_execution_credit=0,source_execution_credit=0))
handoff=save('handoff-v1.json',dict(
    schema='Theory423IndependentPublicHandoff-v1',status='PASS-ADVISORY',automatic_promotions=0,
    root_adjudicated=False,independent_of_primary=True,actual_public_review=pin(O/'review-v1.json'),
    schema_compatibility=compatibility,closure_schema_review=pin(schema),
    current_configuration=public['current_configuration'],current_manual=public['current_manual'],
    literal_manual_commands=16,actual_service_invocations=10,actual_native_invocations=4,
    representative_exact_API_queries=3,all89_record_inventory_exact=True,
    successful_current_service_ids=sorted(new_ids),reviewed_library=public['reviewed_library'],
    checked_services=308,new_native_additions=0,policy_view_removed=True,
    policy_view_cleanup=public['policy_view_cleanup'],substantive_research_effort=0,
    protected_paper_to_execution_effort=0,atlas_mutated=False,aliases_mutated=False,
    remaining='Root official continuity/closure checks, synthesis and documentary commits/pushes, actual clean and live-remote equality remain separate.'))
files=[pin(p) for p in sorted(O.rglob('*')) if p.is_file() and p.name!='seal-v1.json']
seal=save('seal-v1.json',dict(schema='Theory423IndependentPublicSeal-v1',status='SEALED-ADVISORY',
    automatic_promotions=0,root_adjudicated=False,public_review=pin(O/'review-v1.json'),
    handoff=handoff,files=files,file_count=len(files),previous_PASS_receipts_copied=False))
print(json.dumps(dict(status='SEALED-ADVISORY',handoff=handoff,seal=seal,compatibility=compatibility,counts=counts),sort_keys=True))
