"""Prospective parent-reading versus reviewed-contract pilot; no atlas mutation."""
from __future__ import annotations

import argparse
import copy
import json
from pathlib import Path
import shutil
import subprocess
import time

from atlas_search_driver_v2 import digest
from atlas_search_driver_v3 import AtlasSearchQueryV3
from theory274_search import mount, provenance, sha, write_new
from theory277_search import UnaryCanonicalDriver, code_closure, request
from theory277_search_full_sections import ids_by_section
from theory277_search_probe import detector_check

ROOT = Path(__file__).resolve().parents[1]
DESIGN = ROOT / 'theory278-search-design.json'
REGISTRY = ROOT / 'theory278-search-registry.json'
INPUTS = ROOT / 'theory278-search-inputs.json'
FREEZE = ROOT / 'theory278-search-freeze-001.json'
CONFIG = ROOT / 'theory278-search-config.json'


def read(path):
    return json.loads(Path(path).read_text())


def references(card):
    return [card['source']] + card.get('additional_sources', [])


def validate_registry(cards):
    required = {'id', 'family', 'receiver', 'capability', 'aliases', 'source',
                'positive_claim', 'semantic_denial', 'preserved', 'missing_producer',
                'input_contract', 'hostile', 'cheap_test', 'origin'}
    if len({c['id'] for c in cards}) != len(cards):
        raise ValueError('duplicate mechanism ID')
    for c in cards:
        if not required <= set(c) or not c['positive_claim'] or not c['semantic_denial']:
            raise ValueError('separate claim, denial, receiver and producer fields required')
        if c['capability'] not in ('checked-instance', 'research-recipe', 'structural-analogy'):
            raise ValueError('unknown capability')
        if (c['capability'] == 'checked-instance') != (c['input_contract'] is not None):
            raise ValueError('only explicit bounded checker contracts may expose input ports')
        if any(not r.get('path') or not r.get('anchor') for r in references(c)):
            raise ValueError('exact source path and passage required')
    return cards


def all_returned(result):
    sections = ids_by_section(result)
    sections['join_attempts_before_cap'] = sorted({rid
        for row in result.get('join_trace', {}).get('attempted', []) for rid in row['ids']})
    returned = set().union(*(set(v) for k, v in sections.items()
                             if not k.endswith('_referenced_incidence')))
    return sections, returned


def parent_cards(driver, result, question, registry):
    known = {rid for card in registry for rid in card['aliases']}
    return [{'kind': 'parent-candidate', 'ids': row['ids'], 'candidate': row,
             'origins': provenance(driver, row['ids'], question['required_tokens']),
             'semantic_status': 'reviewed-alias-contact' if set(row['ids']) & known else 'unknown',
             'source_to_object_cast': False, 'execution_authority': False}
            for row in result['portfolio']]


def select_contracts(question, baseline, cards, cap=4, contract_cap=2):
    """Exact manual receiver labels are reading contracts, never inferred sorts."""
    if type(cap) is not int or not 1 <= cap <= 16:
        raise ValueError('literal bounded display cap')
    chosen = [copy.deepcopy(c) for c in cards if c['receiver'] == question['receiver']][:contract_cap]
    out = [{'kind': 'reviewed-contract', 'ids': c['aliases'], 'mechanism': c,
            'semantic_status': 'source-reviewed-not-target-proved',
            'source_to_object_cast': False, 'execution_authority': False} for c in chosen]
    # Preserve an actual unknown parent contact before filling ordinary positions.
    unknown = next((r for r in baseline if r['semantic_status'] == 'unknown'), None)
    if unknown is not None and len(out) < cap:
        out.append(copy.deepcopy(unknown))
    represented = {rid for r in out for rid in r['ids']}
    for r in baseline:
        if len(out) >= cap:
            break
        if set(r['ids']) <= represented:
            continue
        out.append(copy.deepcopy(r)); represented.update(r['ids'])
    return out


def source_exposed(portfolio, mechanism):
    return any((r.get('mechanism', {}).get('id') == mechanism['id']) or
               bool(set(r['ids']) & set(mechanism['aliases'])) for r in portfolio)


def freeze():
    from federated_atlas import manifest_chain
    from theory277_live_search_current import AtlasObjectBoundSearch, CURRENT
    design = read(DESIGN)
    cards = validate_registry(read(REGISTRY)['cards'])
    if sha(ROOT / 'theory278-blind-halo.json') != design['blind_halo_sha256']:
        raise ValueError('blind packet changed')
    config = read(ROOT / 'search-current.json')
    if config['backend'] != 'theory277_live_search_current' or config['data'] != CURRENT:
        raise ValueError('parent current facade changed before freeze')
    write_new(CONFIG, config)
    folder = ROOT / 'search-freezes/theory278-preflight-001'
    folder.mkdir(parents=True, exist_ok=False)
    local = ['theory278-search-design.json', 'theory278-search-design.md',
             'theory278-search-registry.json', 'theory278-search-inputs.json',
             'theory278-search-config.json', 'apoly/theory278_search.py',
             'apoly/test_theory278_search.py']
    paths = set(local + ['AGENTS.md', 'mechanism-discovery-protocol.md',
                        'theory278-blind-halo.json', 'theory278-plan.md',
                        'theory277-search-review.md', 'theory277-search-adjudication.md'])
    paths.update(r['path'] for c in cards for r in references(c))
    paths.update(design[k] for k in ('atlas', 'grammar', 'coordinates'))
    chain, base = manifest_chain(ROOT, design['atlas'])
    paths.add(str(base.relative_to(ROOT)) if isinstance(base, Path) and base.is_absolute() else str(base))
    for item in chain:
        paths.add(item['path'])
        paths.update(d['path'] for d in item['data']['deltas'].values())
    live = AtlasObjectBoundSearch(given=[], use_catalogue=False, config=config['data'])
    try:
        paths.update(live._pins)
        if live.source_materialized:
            raise AssertionError('freeze cannot initialize retrieval')
    finally:
        live.close()
    paths = code_closure(paths)
    for p in local + ['search-manual.md', 'search-current.json']:
        target = folder / Path(p).name
        shutil.copyfile(ROOT / p, target)
        paths.add(str(target.relative_to(ROOT)))
    # Maintained pointers are archived rather than frozen in place.
    receipt = {'schema': 'Theory278ProspectiveFreeze-v1', 'time_unix': time.time(),
        'baseline_commit': design['baseline_commit'],
        'observed_head': subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip(),
        'before_tests_retrieval_and_probes': True, 'new_outcomes_consulted': [],
        'source_reviews': [{**r, 'sha256': sha(ROOT / r['path'])} for c in cards for r in references(c)],
        'native_initialization': 'dependency discovery only; zero checker calls; source not materialized',
        'files': {p: sha(ROOT / p) for p in sorted(paths)}, 'automatic_promotions': 0}
    write_new(FREEZE, receipt)
    return {'freeze': FREEZE.name, 'sha256': sha(FREEZE), 'dependencies': len(paths)}


def verify_freeze():
    frozen = read(FREEZE)
    for p, expected in frozen['files'].items():
        if sha(ROOT / p) != expected:
            raise ValueError('changed frozen dependency: ' + p)
    return frozen


def next_attempt(stem):
    n = 1
    while (ROOT / f'{stem}-{n:03d}.json').exists():
        n += 1
    return ROOT / f'{stem}-{n:03d}.json'


def save_event(stream, row):
    row['event_sha256'] = digest(row)
    stream.write(json.dumps(row, sort_keys=True) + '\n'); stream.flush()
    return row


def run():
    verify_freeze()
    design, cards = read(DESIGN), validate_registry(read(REGISTRY)['cards'])
    path = next_attempt('theory278-search-attempt')
    event_path = path.with_suffix('.jsonl')
    state = {'schema': 'Theory278SearchAttempt-v1', 'status': 'started', 'started': time.time(),
             'freeze_sha256': sha(FREEZE), 'events': event_path.name, 'automatic_promotions': 0}
    write_new(path, state)
    driver = None; queue = []; comparison = []
    try:
        driver = UnaryCanonicalDriver(ROOT, design['atlas'])
        driver.policy = 'mixed-arity'; driver.canonicalize_unary = True
        state['cache'] = driver.atlas.cache_report()
        with event_path.open('x') as stream:
            for question in design['questions']:
                req = request(question, design['budget'])
                req['external_checker'] = 'T278-main-receiver-local-review-not-a-native-binding'
                driver.roles = question['roles']; driver.overlay_role = 0
                mount(driver, [], [])
                start = time.perf_counter()
                result = driver.run(AtlasSearchQueryV3.from_dict(req))
                seconds = time.perf_counter() - start
                baseline = parent_cards(driver, result, question, cards)
                portfolios = {'parent-unary': baseline,
                    'reviewed-mechanisms': select_contracts(question, baseline, cards)}
                sections, returned = all_returned(result)
                selected = [c for c in cards if c['receiver'] == question['receiver']]
                compare = {'question': question['id'], 'parent_sections': sections,
                    'mechanisms': [{'id': c['id'], 'aliases_in_parent_portfolio':
                        sorted(set(c['aliases']) & {rid for r in baseline for rid in r['ids']}),
                        'aliases_any_parent_section_or_prebeam': sorted(set(c['aliases']) & returned)} for c in selected]}
                comparison.append(compare)
                for arm in design['arms']:
                    shown = portfolios[arm]
                    event = save_event(stream, {'question': question, 'arm': arm, 'request': req,
                        'portfolio': shown, 'parent_full_result': result,
                        'parent_retrieval_seconds': seconds,
                        'shared_parent_run': True, 'display_cap': 4,
                        'manual_review_slots': 2, 'native_checker_calls': 0,
                        'curation_is_intervention': arm == 'reviewed-mechanisms',
                        'automatic_promotions': 0})
                    first = shown[0] if shown else None
                    unknown = next((r for r in shown if r['semantic_status'] == 'unknown'), None)
                    queue.append({'question': question, 'arm': arm, 'source_event_sha256': event['event_sha256'],
                        'reservations': [{'slot': 'first-card', 'card': first},
                                         {'slot': 'first-unknown', 'card': unknown}],
                        'do_not_replace_unhelpful_or_duplicate_slots': True,
                        'authority': 'fixed advisory queue; main independent receiver review'})
                print(json.dumps({'question': question['id'], 'seconds': seconds,
                                  'mechanisms': compare['mechanisms']}), flush=True)
        state['status'] = 'completed'
    except Exception as error:
        state.update(status='failed-retained', error=repr(error)); raise
    finally:
        if driver is not None:
            driver.close()
        state['elapsed_seconds'] = time.time() - state['started']
        if event_path.exists(): state['events_sha256'] = sha(event_path)
        path.write_text(json.dumps(state, indent=2, sort_keys=True) + '\n')
    write_new(ROOT / 'theory278-search-source-cards.json', {
        'schema': 'Theory278FixedReviewQueue-v1', 'events': event_path.name,
        'events_sha256': sha(event_path), 'cards': queue, 'reservations': len(queue)*2,
        'manual_source_curation_separately_disclosed': True, 'automatic_promotions': 0})
    write_new(ROOT / 'theory278-search-full-sections.json', {
        'schema': 'Theory278ParentContactAccounting-v1', 'questions': comparison,
        'scope': 'all parent sections plus join attempts; no precision/recall judgment',
        'automatic_promotions': 0})
    return {'attempt': path.name, 'events': event_path.name, 'reservations': len(queue)*2}


def check_expected(family, case, result, detector):
    expected = case['expected']
    if result['status'] != expected['status']:
        raise AssertionError(('status', expected['status'], result['status']))
    if result['status'] != 'constructed':
        return
    value = result['result']
    if family == 'root':
        assert value['rank'] == expected['rank'] and value['pdet'] == expected['pdet']
        assert value['analytic_law_proved_by_this_execution'] is False
    elif family == 'chain':
        assert value['homology_ranks'] == expected['homology_ranks']
        assert detector['descends'] == expected['descent']
    elif family == 'roos':
        assert value['identity_hostile']['H0_fiber_kernel_dimension'] == expected['identity_hostile_kernel']
        assert value['nilpotent_shadow']['fiber_vanishes'] == expected['nilpotent_fiber_vanishes']
        assert value['infinite_claim_inferred'] is False


def probes():
    from theory277_live_search_current import AtlasObjectBoundSearch
    verify_freeze()
    source = ROOT / 'theory278-search-attempt-001.jsonl'
    if read(source.with_suffix('.json'))['status'] != 'completed':
        raise ValueError('completed frozen retrieval required')
    inputs, cards = read(INPUTS), read(REGISTRY)['cards']
    by_id = {c['id']: c for c in cards}
    path = next_attempt('theory278-search-probe-attempt')
    events_path = path.with_suffix('.jsonl')
    state = {'schema': 'Theory278ProbeAttempt-v1', 'status': 'started', 'started': time.time(),
             'source_events_sha256': sha(source), 'freeze_sha256': sha(FREEZE), 'outcomes': [],
             'automatic_promotions': 0}
    write_new(path, state)
    try:
        with events_path.open('x') as stream:
            for exposure in [json.loads(line) for line in source.read_text().splitlines()]:
                q, arm = exposure['question'], exposure['arm']
                family = q['probe_family']
                common = {'question': q['id'], 'arm': arm,
                          'exposure_event_sha256': exposure['event_sha256'], 'automatic_promotions': 0}
                if family is None:
                    row = {**common, 'status': 'missing-native-producer', 'native_attempts': 0,
                           'checker_calls': 0, 'residual': q['residual'],
                           'reopening': 'Supply and review the exact native producer/comparison; no finite-shadow substitute'}
                    save_event(stream, row); state['outcomes'].append(row); continue
                data = inputs['families'][family]
                mechanism = by_id[data['mechanism']]
                if not source_exposed(exposure['portfolio'], mechanism):
                    row = {**common, 'status': 'source-not-exposed', 'native_attempts': 0,
                           'checker_calls': 0, 'mechanism': mechanism['id'],
                           'reopening': 'A new frozen source exposure; not a mathematical obstruction'}
                    save_event(stream, row); state['outcomes'].append(row); continue
                for case in data['cases']:
                    live = AtlasObjectBoundSearch(given=case['given'], use_catalogue=False,
                                                 config=read(CONFIG)['data'])
                    envelope = None
                    try:
                        try:
                            envelope = live.propose(data['request'])
                            result = live.run(envelope, goal=data['goal'],
                                reviewer='Theory278 pre-frozen finite-input reviewer',
                                evidence='Read frozen supplied inputs and independent goal; exact finite scope, no source casting',
                                checker_budget=case['checker_budget'])
                        except ValueError as error:
                            result = {'status': 'rejected', 'reason': str(error), 'checker_calls': 0}
                        detector = detector_check(case['given'][0]['value'], data['detector']) if family == 'chain' else None
                        row = {**common, 'family': family, 'case': case['id'], 'given': case['given'],
                               'request': data['request'], 'independent_goal': data['goal'],
                               'proposal': envelope, 'result': result, 'detector': detector,
                               'source_index_materialized': live.source_materialized,
                               'checker_cap': case['checker_budget'], 'native_attempts': 1,
                               'checker_calls': result.get('checker_calls', 0),
                               'status': result['status'], 'origin': inputs['origin']}
                        save_event(stream, row)
                        summary = {k: row[k] for k in ('question', 'arm', 'family', 'case', 'status', 'checker_calls')}
                        summary['detector'] = detector
                        state['outcomes'].append(summary)
                        print(json.dumps(summary), flush=True)
                        assert not live.source_materialized
                        check_expected(family, case, result, detector)
                    finally:
                        live.close()
        state['status'] = 'completed'
    except Exception as error:
        state.update(status='failed-retained', error=repr(error)); raise
    finally:
        state['elapsed_seconds'] = time.time() - state['started']
        if events_path.exists(): state['events_sha256'] = sha(events_path)
        path.write_text(json.dumps(state, indent=2, sort_keys=True) + '\n')
    write_new(ROOT / 'theory278-search-feedback.json', {
        'schema': 'Theory278OneRoundFeedback-v1', 'attempt': path.name,
        'events': events_path.name, 'events_sha256': sha(events_path), 'outcomes': state['outcomes'],
        'native_attempts': sum('case' in r for r in state['outcomes']),
        'checker_calls': sum(r.get('checker_calls', 0) for r in state['outcomes']),
        'detector_probes': sum(r.get('detector') is not None for r in state['outcomes']),
        'independent_calibration_families': 3, 'new_native_interfaces': 0,
        'feedback': ['Retain integer boundary versus fractional spectral input guard.',
                     'Equal ranks do not decide detector descent; retain actual relation columns.',
                     'Periodic nilpotent inverse and identity-bond failure are finite shadows only.',
                     'Missing native solid/Chow producers and nonflat exactness do not become executable by source exposure.'],
        'second_retrieval_round': False, 'outcome_retuning': False,
        'default_promoted': False, 'automatic_promotions': 0})
    return {'attempt': path.name, 'status': state['status'], 'outcomes': len(state['outcomes'])}


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('command', choices=('freeze', 'verify', 'run', 'probes'))
    args = parser.parse_args()
    print(json.dumps({'freeze': freeze, 'verify': verify_freeze, 'run': run, 'probes': probes}[args.command](), sort_keys=True))
