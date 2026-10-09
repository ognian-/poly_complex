"""Independent bounded runtime review; no activation or mathematical replay."""
from copy import deepcopy
from hashlib import sha256
import ast
import gzip
import importlib
import json
from pathlib import Path
import sys
from types import SimpleNamespace

ROOT = Path(__file__).resolve().parents[4]
BASE = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
import autonomous_runtime as runtime
import continuation_search_extension as extension
import theory362_live_search_current as backend
import theory361_live_search_current as parent
import theory362_search as operator
import theory345_search as cautions
from theory261_search import ObjectRegistry, PARENT_RULES, GuardError
from theory317_runtime import declarations


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def pin(path):
    return {'path': str(path.relative_to(ROOT)), 'sha256': digest(path)}


checks = []


def passed(name, **details):
    checks.append(dict(name=name, status='PASS', **details))


def rejected(name, action, expected=None):
    try:
        action()
    except (ValueError, GuardError) as error:
        if expected is not None:
            assert str(error) == expected, (name, str(error))
        passed(name, rejection=str(error))
    else:
        raise AssertionError(name + ': accepted')


assert backend.EXTENSION_SHA == 'PENDING'
rejected('pending backend refuses before native construction',
         lambda: backend.AtlasObjectBoundSearch(use_catalogue=False),
         'unreviewed dependency boundary')
assert backend.AtlasObjectBoundSearch.__bases__ == (parent.AtlasObjectBoundSearch,)
for method in ('propose', 'run', 'interfaces', 'close'):
    assert getattr(backend.AtlasObjectBoundSearch, method) is getattr(parent.AtlasObjectBoundSearch, method)
tree = ast.parse((ROOT / backend.BACKEND_PATH).read_text())
assert not any(isinstance(n, ast.Attribute) and n.attr == 'native' and isinstance(n.ctx, ast.Store)
               for n in ast.walk(tree))
passed('native methods inherited by callable identity; no native assignment')

# Inspect detached declarations only; no receiver, constructor or checker runs.
rules, interfaces, raw = declarations()
modules = [importlib.import_module('theory' + str(n) + '_interfaces') for n in range(317, 362)]
all_rules = tuple(PARENT_RULES) + rules + sum((m.RULES for m in modules), ())
all_raw = raw | frozenset().union(*(m.RAW_TYPES for m in modules))
assert len(all_rules) == len({r.name for r in all_rules}) == 420
assert 'SourceCard' not in all_raw
rejected('external SourceCard cannot enter unchanged native registry',
         lambda: ObjectRegistry([{'id': 'source', 'type': 'SourceCard', 'value': {}}],
                                extra_raw_types=all_raw),
         'raw input sort not registered; no unverified intermediate certificate')
passed('inherited native420 declaration inspection', rules=len(all_rules),
       mathematical_receiver_calls=0)

context_path = ROOT / backend.CONTEXT_PATH
context = json.loads(context_path.read_text())
scope = json.loads((ROOT / 'campaign-code/theory362/execution-scope-v1.json').read_text())
assert len(context['rows']) == len(scope['questions']) == 63
assert {r['question'] for r in context['rows']} == {r['question'] for r in scope['questions']}
for row in context['rows']:
    result = extension.question_context(backend.CONTEXT_PATH, row['question'])
    assert result['rows'] == [row] and result['automatic_promotions'] == 0
    assert extension.question_context(backend.CONTEXT_PATH, row['question'] + ' ')['rows'] == []
passed('all63 original contexts match exactly; altered wording infers no context', count=63)

draft = ROOT / 'campaign-code/theory362/search-prep/external-sourcecards-draft-v1.json'
cards = json.loads(draft.read_text())
rejected('pending external inventory refuses indexing',
         lambda: extension.ExternalSourceCards(str(draft.relative_to(ROOT))))
assert len(cards['cards']) == cards['card_count'] == 4
for card in cards['cards']:
    assert card['paper_id'] == '0806.1507v2'
    assert card['source_identity'] == {'arxiv': '0806.1507', 'version': 2, 'mirrored': False}
    assert card['input_sort'] == 'SourceCard' and card['executable'] is False
    assert card['semantic_executable'] is False and type(card['automatic_promotions']) is int
    assert card['automatic_promotions'] == 0
    ref = card['source_ref']
    assert digest(ROOT / ref['path']) == ref['sha256']
    for span in card['selected_passages']:
        primary = ROOT / span['physical_primary']
        selected = ROOT / span['path']
        assert digest(primary) == span['primary_sha256']
        assert digest(selected) == span['sha256']
        exact = b''.join(primary.read_bytes().splitlines(keepends=True)[span['line_first'] - 1:span['line_last']])
        assert exact == selected.read_bytes() and len(exact) == span['selected_bytes']
source_bin = ROOT / 'campaign-code/theory362/conic-source/0806.1507v2-source.bin'
primary = ROOT / 'campaign-code/theory362/conic-source/source.tex'
assert gzip.decompress(source_bin.read_bytes()) == primary.read_bytes()
download = json.loads((ROOT / 'campaign-code/theory362/conic-source/download-receipt-v1.json').read_text())
for attempt in download['attempts']:
    assert attempt['status_code'] == 200 and attempt['final_url'].endswith('0806.1507v2')
    assert digest(ROOT / attempt['path']) == attempt['sha256']
passed('versioned downloaded primary, gzip extraction and exact selected lines',
       cards=4, unique_passages=len({s['id'] for c in cards['cards'] for s in c['selected_passages']}),
       independent_network_redownload=False)

fixture_path = BASE / 'approved-sourcecard-fixture.json'
fixture = deepcopy(cards)
fixture.update(activation_review_pending=False, fixture_only=True)
fixture_path.write_text(json.dumps(fixture, indent=2, sort_keys=True) + '\n')
index = extension.ExternalSourceCards(str(fixture_path.relative_to(ROOT)))
for question, positive in [('0806.1507v2', True), ('conic bundle Prym rational projector', True),
                           ('zzzzunique unrelatedmalformedoperand', False)]:
    found = index.query(question, 4)
    assert bool(found['portfolio']) is positive
    assert found['native_input_inferred'] is False and found['automatic_promotions'] == 0
    assert all(c['executable'] is False for c in found['portfolio'])
passed('reviewed fixture retrieves and abstains without inferred native input')
for field, bad in [('executable', True), ('input_sort', 'ActualRootCurveGraphCycleInput361'),
                   ('automatic_promotions', False), ('automatic_promotions', 1)]:
    fixture = deepcopy(cards)
    fixture['activation_review_pending'] = False
    fixture['cards'][0][field] = bad
    path = BASE / ('hostile-card-' + field + '-' + str(bad) + '.json')
    path.write_text(json.dumps(fixture, indent=2, sort_keys=True) + '\n')
    rejected('external row guard ' + field + '=' + str(bad),
             lambda path=path: extension.ExternalSourceCards(str(path.relative_to(ROOT))))

# Exercise the real manifest verifier using isolated synthetic source files.
testroot = BASE / 'manifest-fixture'
(testroot / 'apoly').mkdir(parents=True, exist_ok=True)
old_roots = extension.ROOT, runtime.ROOT
extension.ROOT = runtime.ROOT = testroot
try:
    unactivated = "EXTENSION_SHA='PENDING'\nVALUE = 1\n"
    parent_path = testroot / 'parent.json'
    pinned_path = testroot / 'pinned.txt'
    manifest_path = testroot / 'manifest.json'
    active_path = testroot / 'apoly/backend.py'

    def reset(**changes):
        parent_path.write_text('{}\n')
        pinned_path.write_text('exact source\n')
        value = dict(automatic_promotions=0, new_native_rules=0,
                     parent_manifests=[dict(path='parent.json', sha256=digest(parent_path))],
                     pins=[dict(path='pinned.txt', sha256=digest(pinned_path))],
                     reviewed_unactivated_backend=dict(path='apoly/backend.py',
                         sha256=sha256(unactivated.encode()).hexdigest()))
        value.update(changes)
        manifest_path.write_text(json.dumps(value, sort_keys=True) + '\n')
        expected = digest(manifest_path)
        active_path.write_text(unactivated.replace("EXTENSION_SHA='PENDING'", "EXTENSION_SHA='" + expected + "'"))
        return expected

    expected = reset()
    extension.verify_extension('manifest.json', expected, 'apoly/backend.py')
    passed('sole synthetic digest activation accepted; real backend remains PENDING')
    pinned_path.write_text('tampered source\n')
    rejected('synthetic changed reviewed source rejected',
             lambda: extension.verify_extension('manifest.json', expected, 'apoly/backend.py'))
    expected = reset()
    parent_path.write_text('{"changed":true}\n')
    rejected('synthetic changed inherited manifest rejected',
             lambda: extension.verify_extension('manifest.json', expected, 'apoly/backend.py'))
    expected = reset()
    active_path.write_text(active_path.read_text() + '# additional source byte\n')
    rejected('synthetic backend change beyond activation rejected',
             lambda: extension.verify_extension('manifest.json', expected, 'apoly/backend.py'))
    for key, value in [('automatic_promotions', False), ('automatic_promotions', 1),
                       ('new_native_rules', False), ('new_native_rules', 1)]:
        expected = reset(**{key: value})
        rejected('strict synthetic zero guard ' + key + '=' + str(value),
                 lambda: extension.verify_extension('manifest.json', expected, 'apoly/backend.py'))
finally:
    extension.ROOT, runtime.ROOT = old_roots

# CLI routing is tested independently of heavy source/native initialization.
config = dict(backend='theory362_live_search_current', data=deepcopy(parent.CURRENT))
old_dispatch, old_chart = cautions.original_dispatch, operator.parent.chart
seen = []
try:
    def record(args, selected):
        assert selected == config and selected['backend'] == 'theory362_live_search_current'
        seen.append(args.command)
        return {'matches': []}
    cautions.original_dispatch = record
    operator.parent.chart = record
    for command in ('info', 'query', 'interfaces', 'native', 'coordinates', 'grammar', 'chart'):
        result = operator.dispatch(SimpleNamespace(command=command), config)
        assert result['current_declaration_cautions']
finally:
    cautions.original_dispatch, operator.parent.chart = old_dispatch, old_chart
assert len(seen) == 7
passed('all seven ordinary CLI commands dispatch actual362 config; alias only annotates', commands=seen)

paths = [ROOT / p for p in ('apoly/continuation_search_extension.py', backend.BACKEND_PATH,
         'apoly/theory362_search.py', 'campaign-code/theory362/search-prep/freeze_extension.py',
         'campaign-code/theory362/search-prep/preactivation_probe.py')]
receipt = dict(schema='Theory362IndependentRuntimePreactivationReview-v1', checks=checks,
               code_pins=[pin(p) for p in paths], context=pin(context_path), draft=pin(draft),
               baseline_head=json.loads((ROOT / 'theory362-baseline.json').read_text())['commit'],
               backend_activated=False, authoritative_data_mutated=False,
               native_receiver_calls=0, native_checker_calls=0, automatic_promotions=0,
               limitations=['Publication and staged runtime closure not present at this review.',
                            'Changed362 eager source/config pin consistency awaits publication and activation.',
                            'Local byte provenance verified; no independent network download or mathematical admission.'])
out = BASE / 'preactivation-receipt-v1.json'
out.write_text(json.dumps(receipt, indent=2, sort_keys=True) + '\n')
print(json.dumps(dict(status='PASS', checks=len(checks), receipt=str(out.relative_to(ROOT)))))
