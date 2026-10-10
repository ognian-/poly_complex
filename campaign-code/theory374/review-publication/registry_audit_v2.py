"""Independent read-only reconstruction; writes only its bounded advisory receipt."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from datetime import datetime
import gzip
import json
import subprocess

R = Path(__file__).resolve().parents[3]
OUT = R / 'campaign-code/theory374/review-publication/registry-audit-v2.json'
PINS = {}
RESULTS = {}
BLOCKERS = []


def canonical(x, ascii=True):
    return json.dumps(x, sort_keys=True, separators=(',', ':'), ensure_ascii=ascii,
                      allow_nan=False).encode('ascii' if ascii else 'utf-8')


def require(ok, message):
    if not ok:
        raise ValueError(message)


def literal_path(p):
    f = (R / p).resolve()
    require(f.is_relative_to(R), 'Input outside repository: ' + str(p))
    return f


def raw(p):
    f = literal_path(p)
    b = f.read_bytes()
    key = str(f.relative_to(R))
    ref = dict(path=key, bytes=len(b), sha256=sha256(b).hexdigest())
    require(key not in PINS or PINS[key] == ref, 'Input changed during audit: ' + key)
    PINS[key] = ref
    return b


def read(p):
    b = raw(p)
    return json.loads(gzip.decompress(b) if str(p).endswith('.gz') else b)


def checked(ref, relative_only=False):
    require(isinstance(ref, dict) and isinstance(ref.get('path'), str), 'Malformed input pin')
    require(not relative_only or not Path(ref['path']).is_absolute(), 'Absolute operational evidence pin')
    f = literal_path(ref['path'])
    key = str(f.relative_to(R))
    if key not in PINS:
        raw(key)
    require(PINS[key]['sha256'] == ref['sha256'], 'Pin digest mismatch: ' + key)
    if 'bytes' in ref:
        require(PINS[key]['bytes'] == ref['bytes'], 'Pin byte count mismatch: ' + key)
    return key


def digest(x):
    return sha256(canonical(x)).hexdigest()


def run(name, fn):
    try:
        RESULTS[name] = fn()
    except Exception as e:
        BLOCKERS.append(dict(lane=name, error=type(e).__name__, message=str(e)))
        print(json.dumps(dict(blocking_issue=BLOCKERS[-1]), sort_keys=True), flush=True)


def config_publication():
    cfg = read('theory374-search-current-v1.json')
    require(raw('search-current.json') == raw('theory374-search-current-v1.json'), 'Current config differs from immutable374 config')
    require(raw('search-manual.md') == raw('theory374-search-manual-v1.md'), 'Current manual differs from immutable374 manual')
    pub = read('theory374-scoped-math-publication-v1.json')
    for key in ('atlas', 'grammar', 'coordinates', 'records', 'root_admission', 'search_library'):
        checked(pub[key], True)
    for key in ('current_written_atlas', 'current_written_grammar', 'current_written_coordinates'):
        checked(cfg[key], True)
    require(cfg['current_written_atlas'] == pub['atlas'] and cfg['current_written_grammar'] == pub['grammar'] and cfg['current_written_coordinates'] == pub['coordinates'], 'Config/publication registry mismatch')
    require(cfg['reviewed_frontier']['manifest'] == pub['search_library'], 'Config/library mismatch')
    require(cfg['automatic_promotions'] == 0 and cfg['reviewed_frontier']['automatic_promotions'] == 0 and cfg['reviewed_frontier']['native_execution'] is False, 'Config authority boundary changed')
    require(cfg['data'] == read('theory373-search-current-v2.json')['data'], 'Frozen native data routing changed')
    require(cfg['recurrent_lanes']['corpus'][1] == 'campaign-code/theory374/geometry/advisory-packet-v2.json', 'Geometry corpus path is not actual v2 packet')
    raw(cfg['recurrent_lanes']['corpus'][1])
    for p in cfg['reviewed_frontier']['operator_dependencies']:
        checked(p, True)
    return dict(status='PASS', byte_identical_configuration=True, byte_identical_manual=True, new_native_rules=pub['new_native_rules'], new_native_interfaces=pub['new_native_interfaces'], runtime_recipes_run=False)


def manifest_chain(latest):
    chain = []
    seen = set()
    p = latest
    while True:
        require(p not in seen, 'Manifest cycle: ' + p)
        seen.add(p)
        m = read(p)
        chain.append((p, m))
        if 'parent_manifest' not in m:
            return list(reversed(chain))
        checked(dict(path=m['parent_manifest'], sha256=m['parent_manifest_sha256']))
        p = m['parent_manifest']


def atlas():
    chain = manifest_chain('atlas-deltas/theory374/atlas/manifest.json')
    first = chain[0][1]
    checked(dict(path=first['parent'], sha256=first['parent_file_sha256']))
    target = read(first['parent'])
    cols = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')
    previous = None
    for path, m in chain:
        if previous is not None and 'parent_semantic_digest' in m:
            require(m['parent_semantic_digest'] == previous['target_semantic_digest'], 'Atlas semantic link mismatch: ' + path)
        for col in cols:
            meta = m['collections'][col]
            require(len(target[col]) == meta['parent_length'], 'Atlas parent length: ' + path + ':' + col)
            checked(dict(path=m['deltas'][col]['path'], sha256=m['deltas'][col]['file_sha256']))
            lines = raw(m['deltas'][col]['path']).splitlines()
            require(len(lines) == meta['delta_length'] == m['deltas'][col]['record_count'], 'Atlas delta count: ' + path + ':' + col)
            for line in lines:
                item = json.loads(line)
                require(item['collection'] == col and item['ordinal'] == len(target[col]), 'Atlas ordinal/collection: ' + path + ':' + col)
                target[col].append(item['payload'])
            require(len(target[col]) == meta['target_length'], 'Atlas target length: ' + path + ':' + col)
        target = dict(m['top_level_overlay'], **{c: target[c] for c in cols})
        previous = m
    latest = chain[-1][1]
    require(digest(target) == latest['target_semantic_digest'], 'Atlas final semantic digest')
    counts = {c: len(target[c]) for c in cols}
    require(counts == read('theory374-scoped-math-publication-v1.json')['global_counts'], 'Atlas publication counts')
    for col in cols:
        require(len({x['id'] for x in target[col]}) == len(target[col]), 'Duplicate atlas IDs: ' + col)
        require(digest(target[col]) == latest['collections'][col]['target_collection_digest'], 'Atlas collection digest: ' + col)
    scoped = {r['id']: r for r in read('atlas-deltas/theory374/reviewed-records-v1.json')['records']}
    new_nodes = [json.loads(b)['payload'] for b in raw('atlas-deltas/theory374/atlas/nodes.jsonl').splitlines()]
    require({r['id'] for r in new_nodes} == set(scoped), 'Atlas new record addresses')
    require(all(r['authority_class'] == scoped[r['id']]['authority_class'] and r['semantic_executable'] is False and r['native_ports'] == 0 and r['full_parent_closed'] is False for r in new_nodes), 'Atlas authority metadata')
    return dict(status='PASS', segments=len(chain), counts=counts, semantic_digest=latest['target_semantic_digest'], new_records=len(new_nodes))


def grammar():
    chain = manifest_chain('atlas-deltas/theory374/grammar-manifest.json')
    base = read(chain[0][1]['parent'])
    require(digest(base) == chain[0][1]['parent_digest'], 'Grammar base semantic digest')
    rows = list(base['productions'])
    previous = None
    for path, m in chain:
        if previous is not None and 'parent_target_digest' in m:
            require(m['parent_target_digest'] == previous['target_digest'], 'Grammar semantic link: ' + path)
        require(len(rows) == m['parent_length'], 'Grammar parent count: ' + path)
        checked(dict(path=m['delta_path'], sha256=m['delta_sha256']))
        lines = raw(m['delta_path']).splitlines()
        require(len(lines) == m['delta_length'], 'Grammar delta count: ' + path)
        for line in lines:
            item = json.loads(line)
            require(item['ordinal'] == len(rows), 'Grammar ordinal: ' + path)
            rows.append(item['payload'])
        require(len(rows) == m['target_length'], 'Grammar target count: ' + path)
        previous = m
    require(digest(rows) == chain[-1][1]['target_digest'], 'Grammar final semantic digest')
    require(len({r['id'] for r in rows}) == len(rows), 'Duplicate grammar IDs')
    new = [json.loads(b)['payload'] for b in raw('atlas-deltas/theory374/grammar.jsonl').splitlines()]
    scoped = {r['id']: r for r in read('atlas-deltas/theory374/reviewed-records-v1.json')['records'] if r['record_kind'] == 'scoped-result'}
    require(len(new) == 33 and {r['receiver_record_id'] for r in new} == set(scoped), 'Written grammar scope')
    require(all(r['semantic_executable'] is False and r['native_binding'] is None and r['automatic_promotions'] == 0 and r['authority_class'] == scoped[r['receiver_record_id']]['authority_class'] for r in new), 'Written grammar authority')
    return dict(status='PASS', segments=len(chain), productions=len(rows), new_written=33, target_digest=chain[-1][1]['target_digest'], native_bindings=0)


def coordinates():
    consumer = raw('apoly/theory253_global_index.py').decode()
    consumer = consumer[consumer.index('def coordinate_chain('):consumer.index('class GlobalMechanismIndex:')]
    require('data["jsonl_sha256"]' in consumer and 'parent_delta_sha256' not in consumer, 'Inspected legacy coordinate consumer changed')
    legacy_semantic_seals = []
    explicit_parent_byte_pins = []
    backward = []
    seen = set()
    p = 'theory374-coordinate-delta.json'
    while True:
        require(p not in seen, 'Coordinate metadata cycle')
        seen.add(p)
        m = read(p)
        backward.append((p, m))
        if 'parent_manifest' in m and isinstance(m['parent_manifest'], dict):
            checked(m['parent_manifest'])
        if not m.get('parent_delta'):
            break
        if 'parent_delta_sha256' in m:
            checked(dict(path=m['parent_delta'], sha256=m['parent_delta_sha256']))
            explicit_parent_byte_pins.append(p)
        else:
            require(m['schema'] and digest({k: v for k, v in m.items() if k != 'digest'}) == m['digest'], 'Legacy coordinate metadata semantic self-seal: ' + p)
            legacy_semantic_seals.append(dict(path=p, schema=m['schema'], digest=m['digest']))
        p = m['parent_delta'].replace('.jsonl', '.json')
    chain = list(reversed(backward))
    bm = read('theory196-coordinate-registry.json')
    checked(dict(path=bm['jsonl'], sha256=bm['jsonl_sha256']))
    rows = [json.loads(b) for b in raw(bm['jsonl']).splitlines()]
    require(len(rows) == bm['count'], 'Coordinate base count')
    first_number = int(Path(chain[0][0]).stem.split('-')[0].removeprefix('theory'))
    chain = [(f'theory{n}-coordinate-delta.json', read(f'theory{n}-coordinate-delta.json')) for n in range(196, first_number)] + chain
    for path, m in chain:
        require(m.get('parent_count', len(rows)) == len(rows), 'Coordinate parent count: ' + path)
        checked(dict(path=m['jsonl'], sha256=m['jsonl_sha256']))
        new = [json.loads(b) for b in raw(m['jsonl']).splitlines()]
        require(len(new) == m.get('new_count', m.get('count')), 'Coordinate delta count: ' + path)
        rows.extend(new)
        require(m.get('target_count', len(rows)) == len(rows), 'Coordinate target count: ' + path)
    require(len({r['id'] for r in rows}) == len(rows), 'Duplicate coordinate IDs')
    latest = read('theory374-coordinate-delta.json')
    new = [json.loads(b) for b in raw(latest['jsonl']).splitlines()]
    require(new == latest['records'] and digest(new) == latest['digest'] and len(rows) == 1628, 'Current coordinate digest/count')
    scoped = {r['id']: r for r in read('atlas-deltas/theory374/reviewed-records-v1.json')['records'] if r['record_kind'] == 'scoped-result'}
    require({r['carrier'] for r in new} == set(scoped), 'Coordinate scoped carriers')
    require(all(r['authority'] == scoped[r['carrier']]['authority_class'] and r['semantic_executable'] is False and r['automatic_promotions'] == 0 for r in new), 'Coordinate authority')
    return dict(status='PASS', segments=len(chain), count=len(rows), new_count=len(new), current_delta_digest=latest['digest'], reconstructed_cumulative_digest=digest(rows), explicit_child_parent_byte_pin_count=len(explicit_parent_byte_pins), legacy_optional_parent_hash_absent_count=len(legacy_semantic_seals), legacy_metadata_semantic_seals=legacy_semantic_seals, legacy_policy='Missing optional parent_delta_sha256 is supported by the inspected historical consumer. Each legacy metadata self-seal and every JSONL segment hash/count/ordinal ancestry are checked; no absent historical byte pin is invented.')


def reviewed_library():
    manifest = read('atlas-deltas/theory374/reviewed-frontier-manifest-v1.json')
    all_rows = []
    for lib in manifest['libraries']:
        checked(lib['records'], True)
        checked(lib['admission'], True)
        catalog = read(lib['records']['path'])
        admission = read(lib['admission']['path'])
        require(admission['adjudicated_by'] == 'root' and admission['status'] == 'ADMITTED-SCOPED-WITH-GUARDS' and admission['automatic_promotions'] == 0, 'Library admission boundary')
        if 'root_mathematics' in admission:
            checked(admission['root_mathematics'], True)
        decisions = {d['id']: d for d in admission['decisions']}
        require(len(decisions) == len(admission['decisions']) and set(decisions) == {r['id'] for r in catalog['records']}, 'Admission address set')
        for r in catalog['records']:
            require(sha256(canonical(r, False)).hexdigest() == decisions[r['id']]['record_sha256'], 'Admission record digest: ' + r['id'])
            require(r['automatic_promotions'] == 0 and r['semantic_executable'] is False and r['native_ports'] == 0 and r['full_parent_closed'] is False, 'Reviewed authority boundary: ' + r['id'])
            require(decisions[r['id']]['authority_class'] == r['authority_class'], 'Admission authority class: ' + r['id'])
            for p in r['evidence']:
                checked(p, True)
        require(catalog['mathematical_results'] == sum(r['record_kind'] == 'scoped-result' for r in catalog['records']), 'Scoped catalog count')
        require(catalog['pending_questions'] == sum(r['record_kind'] == 'pending-question' for r in catalog['records']), 'Pending catalog count')
        all_rows.extend(catalog['records'])
    require(len({r['id'] for r in all_rows}) == len(all_rows), 'Duplicate cumulative records')
    require(len(all_rows) == 383 and sum(r['record_kind'] == 'scoped-result' for r in all_rows) == 205 and sum(r['record_kind'] == 'pending-question' for r in all_rows) == 178, 'Cumulative counts')
    records = read('atlas-deltas/theory374/reviewed-records-v1.json')['records']
    require(records == read('campaign-code/theory374/root/selected-records-input-v2.json')['records'], 'Selected/published record mismatch')
    scoped = {r['id']: r for r in records if r['record_kind'] == 'scoped-result'}
    pending = {r['id']: r for r in records if r['record_kind'] == 'pending-question'}
    whitelist = read('campaign-code/theory374/root/explicit-root-whitelist-v1.json')
    require(len(records) == 85 and len(scoped) == 33 and len(pending) == 52, 'Current record counts')
    require(set(scoped) == set(whitelist['authority_by_id']), 'Scoped authority whitelist set')
    scope = read('campaign-code/theory374/execution-scope-v1.json')
    parents = {q['commitment_id'] for q in scope['questions']}
    require(len(parents) == 63 and all(r['parents'] and set(r['parents']) <= parents for r in records), 'Registered parent authority scope')
    for ident, r in scoped.items():
        require(r['authority_class'] == whitelist['authority_by_id'][ident], 'Whitelist authority mismatch: ' + ident)
        q = pending.get(ident + '-remaining-operand')
        require(q is not None and q['parent_scoped_record'] == ident and q['statement'] == r['remaining_operand'] == q['remaining_operand'] and q['parents'] == r['parents'] and q['guards'] == r['guards'] and q['evidence'] == r['evidence'] and q['authority_class'] == 'accepted-research-question', 'Literal residual companion mismatch: ' + ident)
    companion_ids = {i + '-remaining-operand' for i in scoped}
    require((set(records_by_id := {r['id']: r for r in records}) - companion_ids) == set(whitelist['accepted_record_ids']), 'Explicit whitelist/current-record set')
    handoff = read('campaign-code/theory374/root/residual-handoff-v1.json')
    require({r['scoped_record']: r['pending_record'] for r in handoff['rows']} == {i: i + '-remaining-operand' for i in scoped}, 'Residual handoff addresses')
    root_freeze = read('campaign-code/theory374/root/reviewed-mathematics-freeze-v1.json')
    require(root_freeze['root_adjudicated'] is True and root_freeze['unresolved_blocking_issues'] == [] and root_freeze['automatic_promotions'] == 0, 'Root mathematics freeze boundary')
    for p in root_freeze['reviews'] + root_freeze['review_seals'] + root_freeze['corrective_evidence'] + root_freeze['lane_advisories'] + [root_freeze['root_mathematical_adjudication']]:
        checked(p, True)
    return dict(status='PASS', cumulative_records=383, cumulative_scoped=205, cumulative_pending=178, new_records=85, new_scoped=33, new_pending=52, literal_residual_companions=33, registered_parents=63, authority_counts=dict(Counter(r['authority_class'] for r in scoped.values())), mathematical_authority_reassessed=False)


def works_trajectory():
    w = read('theory374-work-evidence-manifest-v1.json')
    require(w['parent']['path'] == 'theory373-work-evidence-manifest-v2.json', 'Work parent tip')
    checked(w['parent'], True)
    checked(w['publication'], True)
    require({p['path'] for p in w['works']} == {f'work-{n}.md' for n in range(41925, 41929)}, 'Work IDs')
    union = []
    for p in w['works']:
        checked(p, True)
        n = Path(p['path']).stem.split('-')[1]
        ev = read(f'evidence/Theory374-work-{n}-v1.json')
        union.extend(ev['records'])
        for q in ev['evidence'] + ev['reviews'] + [ev['admission']]:
            checked(q, True)
    expected = {r['id'] for r in read('atlas-deltas/theory374/reviewed-records-v1.json')['records']}
    require(len(union) == len(set(union)) and set(union) == expected, 'Work family partition coverage')
    old = read('theory373-work-evidence-manifest-v2.json')
    for p in old['works'] + old['evidence']:
        checked(p, True)
    t = read('campaign-code/theory374/trajectory/manifest-v1.json')
    require(t['parent']['path'] == 'campaign-code/theory373/trajectory/manifest-v2.json', 'Trajectory parent tip')
    for p in (t['parent'], t['dataset'], t['model_card']):
        checked(p, True)
    d = read(t['dataset']['path'])
    require(d['parent'] == t['parent'], 'Trajectory dataset parent tip')
    require({r['record_id'] for r in d['rows']} == expected and len(d['rows']) == 85, 'Trajectory references coverage')
    require(all(r['evaluation_only'] is True and r['independent_training_episode'] is False and r['native_transition_inferred'] is False for r in d['rows']), 'Trajectory reference authority')
    card = read(t['model_card']['path'])
    checked(card['current_evaluation'], True)
    require(t['ESS'] == 0 and t['readiness_gate'] is False and card['training'] is False and card['learned_inference'] is False and card['RL'] is False, 'Trajectory training boundary')
    return dict(status='PASS', work_ids=[41925, 41926, 41927, 41928], work_parent='Theory373-v2', old41924_preserved=True, trajectory_parent='Theory373-v2', trajectory_references=85, training_ESS=0, readiness_gate=False)


def halo_chronology():
    h = read('halo-deltas/theory374/manifest.json')
    for p in [h['blind'], h['blind_adjudication'], h['inhouse_lineage_conditioned_comparison']] + h['conditioned'] + h['reviews']:
        checked(p, True)
    require(len(h['conditioned']) == 1 and h['conditioned'][0]['path'] == 'campaign-code/theory374/review-geometry/conditioned-standing-client-sentinels-v1.json', 'Standing-client conditioned evidence')
    c = read(h['conditioned'][0]['path'])
    checked(c['blind_packet_seal'])
    blind = read(c['blind_packet_seal']['path'])
    require(c['blind_sealed_utc'] == blind['sealed_utc'] and datetime.fromisoformat(c['time_utc']) > datetime.fromisoformat(blind['sealed_utc']), 'Conditioned/blind chronology')
    clients = {r['client_id']: r for r in c['clients']}
    require(set(clients) == set(h['clients']) == {'classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid'}, 'Standing client identities')
    gates = []
    for name, row in clients.items():
        actualpath = checked(row['standing_spec_pin'])
        spec = read(actualpath)
        require(row['standing_spec_digest'] == spec['digest'], 'Standing spec semantic address: ' + name)
        require(raw(actualpath) == raw('campaign-code/theory374/blind/frozen/benchmark-clients/' + name + '-v31.json'), 'Standing spec changed from blind: ' + name)
        require(row['unchanged_spec_from_blind'] is True and not row['hard_discharges'], 'Standing discharge boundary: ' + name)
        require([(r['id'], r['expected_type'], r['status']) for r in row['hard_obligation_statuses']] == [(r['id'], r['expected_type'], r['status']) for r in spec['hard_obligations']], 'Standing hard obligations: ' + name)
        require(all(r['status'] == 'open' and r['discharge_certificate_produced'] is False for r in row['hard_obligation_statuses']), 'Hard gate closure: ' + name)
        gates.extend(row['hard_obligation_statuses'])
        for p in row['evidence']:
            checked(p)
    require(len(gates) == 15 and h['hard_gates_closed'] == 0 and c['hard_discharge_count'] == 0 and c['benchmark_registry_mutated'] is False, 'Halo hard gate totals')
    s = read('theory374-source-context-manifest-v1.json')
    for p in s['phase_separated_lane_advisories'] + s['fresh_reviews'] + s['receiver_and_action_corrections'] + [s['current_fullpool_metadata'], s['mathematical_adjudication']]:
        checked(p, True)
    require('source_before_constructor' not in s and 'Full bulk searches may finish afterwards' in s['source_before_constructor_qualification'], 'Source phase distinction')
    require(s['phase_separated_lane_advisories'][1]['path'] == 'campaign-code/theory374/geometry/advisory-packet-v2.json', 'Source geometry path')
    q = read('campaign-code/theory374/review-analytic/review-qualifications-v2.json')
    require({r['id'] for r in q['corrections']} >= {'conditioned-halo-actual-client-identities', 'source-first-finish-versus-initial-exposure'}, 'Analytic chronology controls')
    portfolio = read('campaign-code/theory374/analytic/frontier-proposals-frozen-v1.json')
    search = read('campaign-code/theory374/analytic/questions-proposals-frozen-v1.json.gz')
    require('initial primary reading and actual reviewed queries precede this portfolio' in portfolio['source_first_search_in_progress'] and portfolio['constructors_executed'] is False, 'Initial exposure documentary boundary')
    require(search['constructor_execution'] is False and search['finished_unix'] > search['freeze_unix'] and len(search['queries']) == 678, 'Bulk query boundary')
    note = raw('campaign-code/theory374/root/mathematical-adjudication-v1.md').decode()
    require('full analytic bulk search was still running then' in note and 'four in-house lineages, not the four standing benchmark clients' in note, 'Root chronology/client controls')
    return dict(status='PASS', standing_clients=sorted(clients), hard_gates_open=15, standing_specs_byte_identical_to_blind=True, geometry_actual_v2_path=True, inhouse_lineage_receipt_separate=True, source_phase_qualification_present=True, all678_finished_before_choice_certified=False, chronology_authority='Exact frozen documentary controls checked; independent prechoice timing of all queries is not asserted.')


for name, fn in [('configuration_publication', config_publication), ('atlas', atlas), ('grammar', grammar), ('coordinates', coordinates), ('reviewed_library_authority', reviewed_library), ('work_trajectory_conservation', works_trajectory), ('halo_source_chronology', halo_chronology)]:
    run(name, fn)

raw(str(Path(__file__).relative_to(R)))
prior_failure = read('campaign-code/theory374/review-publication/registry-audit-v1.json')
raw('campaign-code/theory374/review-publication/registry_audit_v1.py')
require(prior_failure['status'] == 'FAIL' and prior_failure['blocking_issues'] == [dict(error='KeyError', lane='coordinates', message="'parent_delta_sha256'")], 'Unexpected prior auditor failure')
prior_failure_ref = dict(PINS['campaign-code/theory374/review-publication/registry-audit-v1.json'])
for p in list(PINS):
    raw(p)
receipt = dict(schema='Theory374IndependentRegistryPinAuthorityAudit-v2',
               status='PASS' if not BLOCKERS else 'FAIL', role='Fresh independent registry and authority-boundary auditor',
               repository_commit=subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=R, text=True).strip(),
               checks=RESULTS, blocking_issues=BLOCKERS, preserved_previous_attempt=prior_failure_ref, previous_failure_qualification='Independent v1 coordinate walker required a modern optional child-parent byte hash on 34 legacy manifests. This was an auditor compatibility failure, not an observed registry defect. Original v1 receipt and script bytes are retained; v2 checks explicit byte pins where present and legacy metadata semantic self-seals otherwise.', exact_input_pins=[PINS[k] for k in sorted(PINS)],
               pin_count=len(PINS), inputs_reverified_before_freeze=True,
               root_scaffolds_executed=False, runtime_manual_recipes_run=False,
               mathematical_coverage_promoted=False, authoritative_writes=0,
               permitted_advisory_outputs_only=True, commits=0, mirror_writes=0,
               automatic_promotions=0)
b = json.dumps(receipt, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False).encode() + b'\n'
require(len(b) < 100_000_000, 'Receipt exceeds size bound')
if OUT.exists():
    require(OUT.read_bytes() == b, 'Existing receipt differs; append-only audit requires a new version')
else:
    OUT.write_bytes(b)
print(json.dumps(dict(status=receipt['status'], checks=list(RESULTS), blockers=BLOCKERS,
                      pins=len(PINS), receipt=str(OUT.relative_to(R)), bytes=len(b),
                      sha256=sha256(b).hexdigest()), sort_keys=True), flush=True)
