"""Verify final pins and installed closure schema, then freeze advisory handoff."""
from pathlib import Path
from hashlib import sha256
import ast,json
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent

def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def read(p):return json.loads((R/p).read_bytes())
def put(p,x):
 raw=(json.dumps(x,sort_keys=True,indent=2,allow_nan=False)+'\n').encode();assert p.resolve().is_relative_to(D)and len(raw)<100_000_000
 if p.exists():assert p.read_bytes()==raw
 else:p.write_bytes(raw)

public=read(str((D/'review-v1.json').relative_to(R)))
closure='campaign-code/theory420/publication-engineering/finish_campaign_v7.py'
tree=ast.parse((R/closure).read_text(),filename=closure)
names={'need','zero','pin','public_review_counts','checked_pin_tree'}
nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in names]
assert {n.name for n in nodes}==names
ns=dict(R=R,PLANNED={},sha256=sha256)
exec(compile(ast.Module(body=nodes,type_ignores=[]),closure,'exec'),ns)
registry=read('atlas-deltas/theory420/checked-source-services-v1.json')['services']
predecessor=read('atlas-deltas/theory419/checked-source-services-v1.json')['services']
assert registry[:len(predecessor)]==predecessor and len(registry)==293 and len(predecessor)==289
new_ids={s['id']for s in registry[289:]}
counts=ns['public_review_counts'](public,new_ids,read('theory420-scoped-math-publication-v1.json'))
ns['checked_pin_tree'](public)
assert public['current_configuration']==pin('theory420-search-current-v1.json')and public['current_manual']==pin('theory420-search-manual-v1.md')
assert (R/'search-current.json').read_bytes()==(R/'theory420-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory420-search-manual-v1.md').read_bytes()
assert {'positive','changed','partial','hostile'}=={x['case_class']for x in public['native_invocations']}
assert all(x['passed']and type(x['returncode'])is int and 'command'in x and {'path','bytes','sha256'}<=x['output'].keys()for x in public['native_invocations'])
compatibility=dict(schema='Theory420PublicClosureSchemaCompatibility-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,installed_closure_implementation=pin(closure),public_review=pin(D/'review-v1.json'),actual_installed_public_review_counts=counts,recursive_pin_tree_verified=True,native_class_coverage=['positive','changed','partial','hostile'],alias_bytes_equal_frozen_snapshots=True,method='Read-only exact AST extraction of installed need/zero/pin/public_review_counts/checked_pin_tree, plus installed native invocation schema assertions; no closure/apply or public invocation replay.',implementation=pin(__file__),substantive_research_effort=0,protected_paper_to_execution_effort=0)
put(D/'closure-schema-compatibility-v1.json',compatibility)
handoff=dict(schema='Theory420IndependentPublicHandoff-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,actual_public_review=pin(D/'review-v1.json'),operative_implementation=pin(D/'validate_public_v1.py'),operative_plan=pin(D/'plan-v1.json'),closure_schema_compatibility=pin(D/'closure-schema-compatibility-v1.json'),actual_current_configuration=public['current_configuration'],actual_current_manual=public['current_manual'],literal_manual_commands=12,actual_service_invocations=13,actual_native_invocations=4,successful_changed_service_ids=sorted(new_ids),reviewed_library=public['reviewed_library'],checked_services=293,new_native_additions=0,substantive_research_effort=0,protected_paper_to_execution_effort=0,atlas_mutated=False,published_manual_config_mutated=False,policy_view_preparations=1,policy_view_frozen=True,failures_or_new_mathematical_investigations=0,scope='Fresh postactivation420 configuration/manual/routing validation only. All actual command/input/output/exit evidence is preserved.',remaining='Root authoritative public-execution adoption, official conservation and closure checks, synthesis commit and enclosing goal remain separate.')
put(D/'handoff-v1.json',handoff)
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json']
seal=dict(schema='Theory420IndependentPublicReviewSeal-v1',status='SEALED-ADVISORY',automatic_promotions=0,operative_review=pin(D/'review-v1.json'),handoff=pin(D/'handoff-v1.json'),file_count=len(files),files=files,no_previous_campaign_PASS_copied=True,root_adjudicated=False)
put(D/'seal-v1.json',seal)
print(json.dumps(dict(status='SEALED-ADVISORY',review=pin(D/'review-v1.json'),handoff=pin(D/'handoff-v1.json'),seal=pin(D/'seal-v1.json'),compatibility=pin(D/'closure-schema-compatibility-v1.json'),files=len(files),counts=counts),sort_keys=True))
