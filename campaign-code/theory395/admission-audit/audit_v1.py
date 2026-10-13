"""Bounded independent admission audit; no atlas writes or mathematical replay."""
from pathlib import Path
import hashlib
import json
from collections import Counter

ROOT = Path(__file__).resolve().parents[3]
BASE = ROOT / 'campaign-code/theory395'
OUT = BASE / 'admission-audit'

def read(rel):
    return json.loads((BASE / rel).read_text())

def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    return {'path': str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path),
            'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}

inputs = ['root/selected-records-input-v1.json', 'root/selected-clause-decisions-v1.json',
          'root/publication-decisions-v1.json', 'root/source-readings-v1.json',
          'root/source-actions-v1.json', 'root/discovery-addendum-v1.json',
          'review-runtime/beta-service-contract-v1.json', 'review-runtime/square-service-contract-v1.json']
documents = {p: read(p) for p in inputs}
pins, skipped, failures = {}, [], []

def walk(value, origin):
    if isinstance(value, dict):
        if {'path', 'sha256', 'bytes'} <= value.keys():
            path = Path(value['path'])
            if not path.is_absolute():
                path = ROOT / path
            key = str(path.resolve())
            if value['bytes'] > 8_000_000:
                skipped.append({'origin': origin, 'pin': value,
                                'reason': 'Large inherited manifest: unchanged-pin validation belongs to continuity checker.'})
            else:
                try:
                    if key not in pins:
                        pins[key] = pin(path)
                    actual = pins[key]
                    if any(actual[k] != value[k] for k in ['bytes', 'sha256']):
                        failures.append({'origin': origin, 'expected': value, 'actual': actual})
                except OSError as e:
                    failures.append({'origin': origin, 'expected': value, 'error': str(e)})
        for key, child in value.items():
            walk(child, origin + '/' + key)
    elif isinstance(value, list):
        for index, child in enumerate(value):
            walk(child, origin + '/' + str(index))

for rel, value in documents.items():
    walk(value, rel)

selected = documents[inputs[0]]['records']
decisions = documents[inputs[1]]['rows']
pub = documents[inputs[2]]
ids = [r['id'] for r in selected]
groups = [rid for group in pub['work_groups'] for rid in group['record_ids']]
checks = {
    'selected_74': len(selected) == 74,
    'unique_ids_74': len(set(ids)) == 74,
    'ordinals_1_through_74': [r['ordinal'] for r in selected] == list(range(1,75)),
    'clause_decisions_74': len(decisions) == 74,
    'all_inherited_73_tests_present': set(range(1,74)) <= {n for r in selected for n in r['test_ordinals']},
    'all_auto_promotions_zero': all(r['automatic_promotions'] == 0 for r in selected),
    'no_native_or_parent_promotion': all(not r['native_composable'] and not r['semantic_executable'] and not r['full_parent_closed'] for r in selected),
    'two_callable_refs': sorted(s for r in selected for s in r['callable_services']) == ['t395-beta-ratio-exact-checker','t395-concurrent-square-integral-transfer'],
    'work_group_partition': Counter(groups) == Counter(ids),
    'families_cover_exactly_selected': set(pub['families']) == set(ids),
    'coordinates_cover_exactly_selected': Counter(row[1] for row in pub['coordinates']) == Counter(ids),
    'zero_native_counts': pub['new_native_interfaces'] == pub['new_native_rules'] == 0,
    'zero_whole_discharges': pub['new_exact_local_discharges'] == 0,
    'four_clients_no_gate_closures': len(pub['halo']['clients']) == 4 and pub['halo']['hard_gates_closed'] == 0,
}

literal_paths = {'analytic': ('analytic/source-action-results-v1.json','rows'),
                 'geometry': ('geometry/source-actions-v1.json','records'),
                 'integral-history': ('integral-history/literal-source-coverage-v1.json','source_actions')}
literal_rows = {}
for lane, (path, key) in literal_paths.items():
    rows = read(path)[key]
    actual = [r.get('source_action_ordinal',r.get('ordinal')) for r in rows]
    expected = read('root/assignment-' + lane + '-v1.json')['literal_source_action_ordinals']
    literal_rows[lane] = actual
    checks[lane+'_literal_assignment_exact'] = sorted(actual) == sorted(expected)
literal_union = [n for values in literal_rows.values() for n in values]
checks['46_literal_actions_exactly_once'] = sorted(literal_union) == list(range(46))
supplement_rows = {
    'analytic': read('analytic/supplemental-source-results-v1.json')['rows'],
    'geometry': read('geometry/source-actions-v1.json')['supplemental_records'],
    'integral-history': read('integral-history/supplemental-source-coverage-v1.json')['sources'],
    'root-cantor': read('root/source-actions-v1.json')['supplemental_source_actions'],
}
supplements = {}
for lane, rows in supplement_rows.items():
    actual = [r['id'] for r in rows]
    expected = read('root/assignment-' + lane + '-v1.json')['supplemental_source_ids']
    supplements[lane] = actual
    checks[lane+'_supplement_assignment_exact'] = sorted(actual) == sorted(expected)
checks['18_inherited_supplements_exactly_once'] = len({x for values in supplements.values() for x in values}) == sum(map(len,supplements.values())) == 18
checks['root_six_plus_new_source_packet'] = len(documents['root/source-readings-v1.json']['sources']) == 7
checks['two_precise_new_source_obligations'] = set(pub['source_context']['new_supplemental_sources']) == {'oai290-modular-spectral-localization','artebani-sarti-2008-order3-fixed-lattice'}
total = sum(r['total'] for r in pub['effort_rows'])
protected = sum(r['protected'] for r in pub['effort_rows'])
checks['paper_execution_above_25_percent'] = protected * 4 >= total
checks['checked_pins_match'] = not failures

result = {'schema':'Theory395BoundedAdmissionStructuralAudit-v1',
          'automatic_promotions':0, 'atlas_writes':False,
          'inputs':[pin(BASE/p) for p in inputs], 'checks':checks,
          'unique_small_pins_checked':len(pins), 'pin_failures':failures,
          'large_inherited_pin_occurrences_deferred':len(skipped),
          'literal_source_assignment':literal_rows, 'supplement_assignment':supplements,
          'effort':{'declared_total':total, 'declared_protected':protected,
                    'ratio':protected/total, 'unit':'Declared normalized substantive effort; not elapsed time or independent samples.'},
          'scope_limit':'Checks admission-level counts, IDs and small direct pins only. No rerun of 2290 binding predicates, exhaustive mathematical proof, public activation or successor closure audit.',
          'pass':all(checks.values())}
OUT.mkdir(exist_ok=True)
(OUT/'structural-check-v1.json').write_text(json.dumps(result,indent=2,sort_keys=True)+'\n')
print(json.dumps({'pass':result['pass'],'checks':checks,'pins':len(pins),'failures':failures,'effort':result['effort']},indent=2))
