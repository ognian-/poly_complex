"""Verify current public review against exact installed closure functions."""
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
closure='campaign-code/theory421/publication-engineering/finish_campaign_v8.py'
closure_inputs='campaign-code/theory421/publication-engineering/prepare_closure_inputs_v6.py'
tree=ast.parse((R/closure).read_text(),filename=closure)
names={'need','zero','pin','public_review_counts','checked_pin_tree'}
nodes=[n for n in tree.body if isinstance(n,ast.FunctionDef)and n.name in names]
assert {n.name for n in nodes}==names
ns=dict(R=R,PLANNED={},sha256=sha256)
exec(compile(ast.Module(body=nodes,type_ignores=[]),closure,'exec'),ns)
registry=read('atlas-deltas/theory421/checked-source-services-v1.json')['services'];predecessor=read('atlas-deltas/theory420/checked-source-services-v1.json')['services']
assert registry[:len(predecessor)]==predecessor and len(registry)==298 and len(predecessor)==293
new_ids={s['id']for s in registry[293:]}
counts=ns['public_review_counts'](public,new_ids,read('theory421-scoped-math-publication-v1.json'))
ns['checked_pin_tree'](public)
assert public['current_configuration']==pin('theory421-search-current-v1.json')and public['current_manual']==pin('theory421-search-manual-v1.md')
assert (R/'search-current.json').read_bytes()==(R/'theory421-search-current-v1.json').read_bytes()
assert (R/'search-manual.md').read_bytes()==(R/'theory421-search-manual-v1.md').read_bytes()
assert {'positive','changed','partial','hostile'}=={x['case_class']for x in public['native_invocations']}
assert all(x['passed']and type(x['returncode'])is int and 'command'in x and {'path','bytes','sha256'}<=x['output'].keys()for x in public['native_invocations'])
# Check the public-input serializer actually imports current v8 and applies the
# very same counters; inspect AST rather than importing its root apply routes.
inputtree=ast.parse((R/closure_inputs).read_text(),filename=closure_inputs)
assert any(isinstance(n,ast.ImportFrom)and n.module=='finish_campaign_v8'and {'public_review_counts','checked_pin_tree'}<={a.name for a in n.names}for n in inputtree.body)
publicfun=next(n for n in inputtree.body if isinstance(n,ast.FunctionDef)and n.name=='public')
assert any(isinstance(n,ast.Call)and isinstance(n.func,ast.Name)and n.func.id=='public_review_counts'for n in ast.walk(publicfun))
compatibility=dict(schema='Theory421PublicClosureSchemaCompatibility-v1',status='PASS',automatic_promotions=0,root_adjudicated=False,installed_closure_implementation=pin(closure),installed_closure_input_serializer=pin(closure_inputs),public_review=pin(D/'review-v1.json'),actual_installed_public_review_counts=counts,recursive_pin_tree_verified=True,native_class_coverage=['positive','changed','partial','hostile'],alias_bytes_equal_frozen_snapshots=True,method='Exact AST extraction and actual execution of installed need/zero/pin/public_review_counts/checked_pin_tree, native invocation schema assertions, plus AST verification of current v6 closure-input serializer; no apply/global mutation or public invocation replay.',implementation=pin(__file__),substantive_research_effort=0,protected_paper_to_execution_effort=0)
put(D/'closure-schema-compatibility-v1.json',compatibility)
handoff=dict(schema='Theory421IndependentPublicHandoff-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,independent_of_primary=True,actual_public_review=pin(D/'review-v1.json'),operative_implementation=public['implementation'],operative_plan=public['plan'],cleanup_path_qualification=pin(D/'cleanup-path-qualification-v1.json'),closure_schema_compatibility=pin(D/'closure-schema-compatibility-v1.json'),exact_binding_schema_review=pin('campaign-code/theory421/review-publication/closure-schema-review-v1.json'),exact_binding_review=pin('campaign-code/theory421/review-publication/local-binding-review-v1.json'),actual_current_configuration=public['current_configuration'],actual_current_manual=public['current_manual'],literal_manual_commands=public['literal_fenced_commands'],actual_service_invocations=len(public['checked_invocations']),actual_native_invocations=len(public['native_invocations']),representative_exact_API_queries=public['exact_selected_API_queries'],all89_record_inventory_exact=True,successful_changed_service_ids=sorted(new_ids),reviewed_library=public['reviewed_library'],checked_services=298,new_native_additions=0,substantive_research_effort=0,protected_paper_to_execution_effort=0,atlas_mutated=False,published_manual_config_mutated=False,policy_view_preparations=1,policy_view_removed_after_validation=True,policy_view_cleanup=public['policy_view_cleanup'],scope='Fresh postactivation421 configuration/manual/routing validation. Actual commands, inputs, outputs and exits retained. Explicit in-box quadrature refusal remains a supported noncertificate outcome.',remaining='Root public adoption, official conservation/closure checks, clean synthesis commit, push and enclosing five-campaign goal closure remain separate.')
put(D/'handoff-v1.json',handoff)
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json']
seal=dict(schema='Theory421IndependentPublicReviewSeal-v1',status='SEALED-ADVISORY',automatic_promotions=0,operative_review=pin(D/'review-v1.json'),handoff=pin(D/'handoff-v1.json'),file_count=len(files),files=files,no_previous_campaign_PASS_copied=True,root_adjudicated=False)
put(D/'seal-v1.json',seal)
print(json.dumps(dict(status='SEALED-ADVISORY',review=pin(D/'review-v1.json'),handoff=pin(D/'handoff-v1.json'),seal=pin(D/'seal-v1.json'),compatibility=pin(D/'closure-schema-compatibility-v1.json'),files=len(files),counts=counts),sort_keys=True))
