"""Independent structural/changed-schema controls. No Source/native instance."""
import ast
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
PREP = ROOT/'campaign-code/theory366/runtime-prep'
checks = []


def check(name, condition):
    if not condition: raise AssertionError(name)
    checks.append(dict(name=name, passed=True))


def pin(path):
    raw = (ROOT/path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=False, allow_nan=False).encode()


def classes(module):
    return {n.name: {m.name:m for m in n.body if isinstance(m, ast.FunctionDef)}
            for n in module.body if isinstance(n, ast.ClassDef)}


def same(a,b): return ast.dump(a, include_attributes=False) == ast.dump(b, include_attributes=False)


old = ast.parse((ROOT/'apoly/theory365_live_search_current.py').read_text())
draft = ast.parse((PREP/'backend-draft-v3.py').read_text())
O, N = classes(old), classes(draft)
for name in ('__init__','verify','source','source_proposals'):
    check('exact inherited runtime method '+name, same(O['AtlasObjectBoundSearch'][name], N['AtlasObjectBoundSearch'][name]))
check('exact inherited Source delegation', same(O['Source']['__getattr__'], N['Source']['__getattr__']))
for name in ('_capture_runtime_contract','_runtime_invariants'):
    candidate = deepcopy(N['AtlasObjectBoundSearch'][name])
    class RemoveMechanismPath(ast.NodeTransformer):
        def visit_Tuple(self, node):
            node = self.generic_visit(node)
            node.elts = [v for v in node.elts if not isinstance(v,ast.Name) or v.id != 'MECHANISM_PATH']
            return node
    check('runtime guard differs only by captured MECHANISM_PATH '+name,
          same(O['AtlasObjectBoundSearch'][name], RemoveMechanismPath().visit(candidate)))
calls = [ast.unparse(n) for n in N['AtlasObjectBoundSearch']['_full_verify'].body]
expected = [ast.unparse(n) for n in O['AtlasObjectBoundSearch']['_full_verify'].body]
check('full authorization retains all old verifiers and adds literal365 verification',
      calls == expected[:2]+['verify365_revision()']+expected[2:])
imports = [n for n in draft.body if isinstance(n,ast.ImportFrom)]
check('native engine and specifications are imported from exact365 module', any(
    n.module == 'theory365_interfaces' and [(a.name,a.asname) for a in n.names] == [('engine','native_engine'),('SPECS','NEW_NATIVE_SPECS')]
    for n in imports))
check('native services are imported from exact365 module', any(
    n.module == 'theory365_services' and [(a.name,a.asname) for a in n.names] == [('verify','verify_services'),('pins','service_pins')]
    for n in imports))
check('extension verifier uses strict zero-new-native generic continuation module', any(
    n.module == 'continuation_search_extension' and {'extension_pins','verify_extension'} <= {a.name for a in n.names}
    for n in imports))
query = N['Source']['query']
query_text = ast.unparse(query)
check('actual deterministic mechanism index queried with literal question and cap',
      'self.mechanisms.search(question, limit)' in query_text)
check('new branch does not execute recipes or infer inputs', all(s in query_text for s in (
    'native_checker_calls=0','native_input_inferred=False','native_adapter_automatic=False',
    'recipes_execute_during_retrieval=False','new_native_rules=0','native_rules=423','native_interfaces=435')))
check('existing literal arithmetic branch retains the exact three365 native specification identities',
      all('NEW_NATIVE_SPECS['+str(i)+']' in query_text for i in range(3)))
check('existing full parent Source query and finally verification remain',
      'self.parent.query(question, limit=limit)' in query_text and ast.unparse(query.body[0]).endswith('return result'))
# Normalize only documented current record literals and the no-new-native count.
# Removing the additional written-mechanism statements must recover the complete
# inherited query, including every source arm and literal intent boundary.
candidate = deepcopy(query)
renames = {
    'theory366-commitment-adjudication-v1.json':'theory365-commitment-adjudication-v1.json',
    'theory366-source-context-manifest-v1.json':'theory365-source-context-manifest-v1.json',
    'theory366-main-integration.md':'theory365-main-integration.md',
    'theory366-publication.json':'theory365-publication.json',
}
class NormalizeCurrent(ast.NodeTransformer):
    def visit_Constant(self,node):
        if type(node.value) is str and node.value in renames: node.value = renames[node.value]
        return node
    def visit_keyword(self,node):
        node = self.generic_visit(node)
        if node.arg == 'new_native_rules' and isinstance(node.value,ast.Constant) and node.value.value == 0:
            node.value.value = 3
        return node
    def visit_Try(self,node):
        node = self.generic_visit(node)
        kept=[]
        for statement in node.body:
            text=ast.unparse(statement)
            if text.startswith('contracts = ') or text.startswith('contracts.update(') or text.startswith("result['reviewed_receiver_mechanisms'] = "):
                continue
            kept.append(statement)
        node.body=kept
        return node
check('all inherited Source query statements retained with exact original semantics',
      same(O['Source']['query'], NormalizeCurrent().visit(candidate)))
validator = next(n for n in draft.body if isinstance(n,ast.FunctionDef) and n.name == '_validate_mechanism_inventory')
namespace = {}
exec(compile(ast.fix_missing_locations(ast.Module(body=[deepcopy(validator)],type_ignores=[])), '<isolated-review-validator>', 'exec'), namespace)
validate = namespace['_validate_mechanism_inventory']
good = dict(adjudicated_by='root',automatic_promotions=0,contracts=[dict(
    id='review-only-valid',name='Written review mechanism',text='marked receiver guard',
    semantic_executable=False,automatic_promotions=0)])
validate(good); check('valid advisory mechanism passes strict schema', True)
hostiles = [
    ('inventory boolean zero', lambda x:x.__setitem__('automatic_promotions',False)),
    ('inventory nonroot admission', lambda x:x.__setitem__('adjudicated_by','agent')),
    ('tuple contracts', lambda x:x.__setitem__('contracts',tuple(x['contracts']))),
    ('card boolean zero', lambda x:x['contracts'][0].__setitem__('automatic_promotions',False)),
    ('card execution enabled', lambda x:x['contracts'][0].__setitem__('semantic_executable',True)),
    ('missing card identity', lambda x:x['contracts'][0].pop('id')),
    ('nonliteral card name', lambda x:x['contracts'][0].__setitem__('name',17)),
    ('empty index text', lambda x:x['contracts'][0].__setitem__('text','')),
    ('duplicate card identity', lambda x:x['contracts'].append(deepcopy(x['contracts'][0]))),
    ('nondictionary card', lambda x:x['contracts'].append(7)),
]
for name, mutate in hostiles:
    value=deepcopy(good); mutate(value)
    try: validate(value)
    except ValueError: check('strict mechanism rejection: '+name,True)
    else: raise AssertionError('hostile inventory accepted: '+name)
sys.path.insert(0,str(ROOT/'apoly'))
from theory267_retrieval import DeterministicTextIndex
index = DeterministicTextIndex(good['contracts'],concepts=True)
found=index.search('marked receiver guard',4)
check('actual deterministic index preserves nonexecuting retrieval authority',
      len(found['portfolio']) == 1 and found['portfolio'][0]['executable'] is False
      and type(found['portfolio'][0]['automatic_promotions']) is int and found['portfolio'][0]['automatic_promotions'] == 0)
old_scope = json.loads((ROOT/'planning/after-theory365/scope-v2.json').read_text())
scope = json.loads((ROOT/'campaign-code/theory366/execution-scope-v1.json').read_text())
check('full63 inherited parent records exactly preserved', old_scope['questions'] == scope['questions'] and len(scope['questions']) == 63)
def facets(value):
    rows={}
    def walk(v):
        if type(v) is dict:
            if type(v.get('facet_id')) is str:
                rows.setdefault(v['facet_id'],set()).add(sha256(canonical(v)).hexdigest())
            for x in v.values():walk(x)
        elif type(v) is list:
            for x in v:walk(x)
    for q in value['questions']:walk(q)
    return rows
before, after=facets(old_scope),facets(scope)
check('all148 inherited facet IDs and362 complete variants exactly preserved',
      before == after and len(before) == 148 and sum(map(len,before.values())) == 362)
baseline=json.loads((ROOT/'theory366-baseline.json').read_text())
ledger=(ROOT/baseline['ledger_prefix']['path']).read_bytes()[:baseline['ledger_prefix']['bytes']]
check('exact707-event opening ledger prefix retained',
      sha256(ledger).hexdigest() == baseline['ledger_prefix']['sha256'] and len(ledger.splitlines()) == 707)
paths=('apoly/theory365_live_search_current.py','apoly/theory365_interfaces.py','apoly/theory365_services.py',
       'apoly/continuation_search_extension.py','campaign-code/theory366/runtime-prep/backend-draft-v2.py',
       'campaign-code/theory366/runtime-prep/backend-draft-v3.py','campaign-code/theory366/runtime-prep/cli-draft-v1.py',
       'campaign-code/theory366/runtime-prep/freeze_dependencies_v1.py',
       'campaign-code/theory366/execution-scope-v1.json','planning/after-theory365/scope-v2.json',
       'theory366-baseline.json','campaign-code/theory366/review/runtime/static_review_v1.py')
receipt=dict(schema='Theory366IndependentRuntimePreparationReview-v1',status='PASS STATIC; actual current activation pending',
    checks=checks,pins=[pin(p) for p in paths],Source_backend_instances=0,native_engine_instances=0,
    automatic_promotions=0,global_mutations=0,inherited_native_rules=423,inherited_native_interfaces=435,
    new_native_rules=0,new_native_interfaces=0,full_original_parents=63,historical_facet_ids=148,
    complete_historical_facet_variants=362,retained_opening_ledger_events=707,
    recommended_backend='campaign-code/theory366/runtime-prep/backend-draft-v3.py',
    correction='v3 changes only mechanism inventory validation: strict integer zero, list/dict schema, literal id/name/text, unique identities.',
    activation_requirements=['Root must review and freeze final typed data, complete current contexts, source spans and written contracts.',
        'Preserve every original Source arm, all full contexts, full Theory365 dependency union, existing423/435 registry and the exact three arithmetic callables.',
        'Root alone installs the reviewed backend and CLI and activates the sole EXTENSION_SHA declaration.',
        'Run actual current public Source portfolio and CLI recipes, plus inherited-native identity, literal API, SourceCard rejection and fail-stop controls after activation.'],
    limits=['Metadata/structural review is not mathematical adjudication or campaign closure.',
        'No current366 Source, native engine, CLI dispatch or frozen dependency seal was executed.',
        'Opening record conservation is not substantive-attempt or after-change-watch coverage.'])
with (HERE/'static-review-receipt-v1.json').open('x') as h:json.dump(receipt,h,sort_keys=True,indent=2);h.write('\n')
print(json.dumps(dict(status=receipt['status'],checks=len(checks),Source_backend_instances=0),sort_keys=True))
