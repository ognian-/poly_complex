"""Independent read-only reconstruction; writes only its bounded advisory receipt."""
from pathlib import Path
from hashlib import sha256
from collections import Counter
from datetime import datetime
import gzip
import json
import subprocess

R = Path(__file__).resolve().parents[3]
OUT = R / 'campaign-code/theory375/review-publication/registry-audit-v1.json'
PINS = {}
SIGNATURES = {}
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


def raw(p, force=False):
    f = literal_path(p)
    st=f.stat(); sig=(st.st_dev,st.st_ino,st.st_size,st.st_mtime_ns,st.st_ctime_ns)
    k=str(f.relative_to(R))
    if not force and SIGNATURES.get(k)==sig:return f.read_bytes()
    b = f.read_bytes()
    key = str(f.relative_to(R))
    ref = dict(path=key, bytes=len(b), sha256=sha256(b).hexdigest())
    require(key not in PINS or PINS[key] == ref, 'Input changed during audit: ' + key)
    PINS[key] = ref
    SIGNATURES[key] = sig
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
    cfg = read('theory375-search-current-v1.json')
    require(raw('search-current.json') == raw('theory375-search-current-v1.json'), 'Current config differs from immutable374 config')
    require(raw('search-manual.md') == raw('theory375-search-manual-v1.md'), 'Current manual differs from immutable374 manual')
    pub = read('theory375-scoped-math-publication-v1.json')
    for key in ('atlas', 'grammar', 'coordinates', 'records', 'root_admission', 'search_library'):
        checked(pub[key], True)
    for key in ('current_written_atlas', 'current_written_grammar', 'current_written_coordinates'):
        checked(cfg[key], True)
    require(cfg['current_written_atlas'] == pub['atlas'] and cfg['current_written_grammar'] == pub['grammar'] and cfg['current_written_coordinates'] == pub['coordinates'], 'Config/publication registry mismatch')
    require(cfg['reviewed_frontier']['manifest'] == pub['search_library'], 'Config/library mismatch')
    require(cfg['automatic_promotions'] == 0 and cfg['reviewed_frontier']['automatic_promotions'] == 0 and cfg['reviewed_frontier']['native_execution'] is False, 'Config authority boundary changed')
    require(cfg['data'] == read('theory374-search-current-v1.json')['data'], 'Frozen native data routing changed')
    require(cfg['recurrent_lanes']['corpus'][1] == 'campaign-code/theory375/geometry/advisory-v1.json', 'Geometry corpus path is not actual sealed375 packet')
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
    chain = manifest_chain('atlas-deltas/theory375/atlas/manifest.json')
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
    require(counts == read('theory375-scoped-math-publication-v1.json')['global_counts'], 'Atlas publication counts')
    for col in cols:
        require(len({x['id'] for x in target[col]}) == len(target[col]), 'Duplicate atlas IDs: ' + col)
        require(digest(target[col]) == latest['collections'][col]['target_collection_digest'], 'Atlas collection digest: ' + col)
    scoped = {r['id']: r for r in read('atlas-deltas/theory375/reviewed-records-v1.json')['records']}
    new_nodes = [json.loads(b)['payload'] for b in raw('atlas-deltas/theory375/atlas/nodes.jsonl').splitlines()]
    require({r['id'] for r in new_nodes} == set(scoped), 'Atlas new record addresses')
    require(all(r['authority_class'] == scoped[r['id']]['authority_class'] and r['semantic_executable'] is False and r['native_ports'] == 0 and r['full_parent_closed'] is False for r in new_nodes), 'Atlas authority metadata')
    return dict(status='PASS', segments=len(chain), counts=counts, semantic_digest=latest['target_semantic_digest'], new_records=len(new_nodes))


def grammar():
    chain = manifest_chain('atlas-deltas/theory375/grammar-manifest.json')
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
    new = [json.loads(b)['payload'] for b in raw('atlas-deltas/theory375/grammar.jsonl').splitlines()]
    scoped = {r['id']: r for r in read('atlas-deltas/theory375/reviewed-records-v1.json')['records'] if r['record_kind'] == 'scoped-result'}
    require(len(new) == read('theory375-scoped-math-publication-v1.json')['scoped_mathematical_records'] and {r['receiver_record_id'] for r in new} == set(scoped), 'Written grammar scope')
    require(all(r['semantic_executable'] is False and r['native_binding'] is None and r['automatic_promotions'] == 0 and r['authority_class'] == scoped[r['receiver_record_id']]['authority_class'] for r in new), 'Written grammar authority')
    return dict(status='PASS', segments=len(chain), productions=len(rows), new_written=len(new), target_digest=chain[-1][1]['target_digest'], native_bindings=0)


def coordinates():
    consumer = raw('apoly/theory253_global_index.py').decode()
    consumer = consumer[consumer.index('def coordinate_chain('):consumer.index('class GlobalMechanismIndex:')]
    require('data["jsonl_sha256"]' in consumer and 'parent_delta_sha256' not in consumer, 'Inspected legacy coordinate consumer changed')
    legacy_semantic_seals = []
    explicit_parent_byte_pins = []
    backward = []
    seen = set()
    p = 'theory375-coordinate-delta.json'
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
    latest = read('theory375-coordinate-delta.json')
    new = [json.loads(b) for b in raw(latest['jsonl']).splitlines()]
    require(new == latest['records'] and digest(new) == latest['digest'] and len(rows) == latest['target_count'], 'Current coordinate digest/count')
    scoped = {r['id']: r for r in read('atlas-deltas/theory375/reviewed-records-v1.json')['records'] if r['record_kind'] == 'scoped-result'}
    require({r['carrier'] for r in new} == set(scoped), 'Coordinate scoped carriers')
    require(all(r['authority'] == scoped[r['carrier']]['authority_class'] and r['semantic_executable'] is False and r['automatic_promotions'] == 0 for r in new), 'Coordinate authority')
    return dict(status='PASS', segments=len(chain), count=len(rows), new_count=len(new), current_delta_digest=latest['digest'], reconstructed_cumulative_digest=digest(rows), explicit_child_parent_byte_pin_count=len(explicit_parent_byte_pins), legacy_optional_parent_hash_absent_count=len(legacy_semantic_seals), legacy_metadata_semantic_seals=legacy_semantic_seals, legacy_policy='Missing optional parent_delta_sha256 is supported by the inspected historical consumer. Each legacy metadata self-seal and every JSONL segment hash/count/ordinal ancestry are checked; no absent historical byte pin is invented.')



def reviewed_library():
    pub=read('theory375-scoped-math-publication-v1.json')
    manifest=read(pub['search_library']['path']); all_rows=[]
    require(manifest['libraries'][-1]['campaign']=='Theory375','Current library tip')
    predecessor=read('atlas-deltas/theory374/reviewed-frontier-manifest-v1.json')
    require(manifest['libraries'][:-1]==predecessor['libraries'],'Historical library prefix')
    for lib in manifest['libraries']:
        checked(lib['records'],True);checked(lib['admission'],True)
        cat=read(lib['records']['path']);admission=read(lib['admission']['path'])
        require(admission['adjudicated_by']=='root' and admission['status']=='ADMITTED-SCOPED-WITH-GUARDS' and admission['automatic_promotions']==0,'Admission authority')
        decisions={d['id']:d for d in admission['decisions']}
        require(len(decisions)==len(admission['decisions']) and set(decisions)=={r['id']for r in cat['records']},'Admission address set')
        if 'root_mathematics'in admission:checked(admission['root_mathematics'],True)
        for r in cat['records']:
            require(sha256(canonical(r,False)).hexdigest()==decisions[r['id']]['record_sha256'],'Record admission digest: '+r['id'])
            require(r['authority_class']==decisions[r['id']]['authority_class'] and r['automatic_promotions']==0 and r['semantic_executable'] is False and r['native_ports']==0 and r['full_parent_closed'] is False,'Record authority boundary: '+r['id'])
            for p in r['evidence']:checked(p,True)
        require(cat['mathematical_results']==sum(r['record_kind']=='scoped-result'for r in cat['records']),'Scoped catalog count')
        require(cat['pending_questions']==sum(r['record_kind']=='pending-question'for r in cat['records']),'Pending catalog count')
        all_rows.extend(cat['records'])
    require(len({r['id']for r in all_rows})==len(all_rows)==pub['cumulative_reviewed_records'],'Cumulative unique addresses')
    require(sum(r['record_kind']=='scoped-result'for r in all_rows)==pub['cumulative_scoped'] and sum(r['record_kind']=='pending-question'for r in all_rows)==pub['cumulative_pending'],'Cumulative authority counts')
    records=read('atlas-deltas/theory375/reviewed-records-v1.json')['records']
    require(records==read('campaign-code/theory375/root/selected-records-input-v1.json')['records'],'Explicit selected/published equality')
    scoped={r['id']:r for r in records if r['record_kind']=='scoped-result'}
    pending={r['id']:r for r in records if r['record_kind']=='pending-question'}
    whitelist=read('campaign-code/theory375/root/explicit-root-whitelist-v1.json')
    require(len(scoped)==pub['scoped_mathematical_records'] and len(pending)==pub['pending_new_questions'],'Current mathematical counts')
    require(set(scoped)==set(whitelist['authority_by_id']),'Explicit scoped authority whitelist')
    for i,r in scoped.items():require(r['authority_class']==whitelist['authority_by_id'][i],'Root authority class: '+i)
    parents={q['commitment_id']for q in read('campaign-code/theory375/execution-scope-v1.json')['questions']}
    require(len(parents)==63 and all(r['parents'] and set(r['parents'])<=parents for r in records),'Original registered parent scope')
    handoff=read('campaign-code/theory375/root/residual-handoff-v1.json')
    links={r['scoped_record']:r for r in handoff['rows']}
    require(set(links)==set(scoped) and len(links)==len(handoff['rows']),'Every scoped result has exact residual')
    generated=set()
    for i,r in scoped.items():
        link=links[i];q=pending[link['pending_record']]
        require(link['literal_remaining_operand']==q['remaining_operand']==r['remaining_operand'],'Literal remaining-operand equality: '+i)
        require(set(q['parents'])==set(r['parents']) and q['authority_class']=='accepted-research-question','Residual receiver/authority: '+i)
        if 'parent_scoped_record'in q:
            require(q['parent_scoped_record']==i and q['statement']==r['remaining_operand'] and q['guards']==r['guards'] and q['evidence']==r['evidence'],'Generated exact residual: '+i)
            generated.add(q['id'])
        else:
            require(q['original_advisory_record'].get('local_input')==i,'Existing distinct residual reuse: '+i)
    require(set(r['id']for r in records)-generated==set(whitelist['accepted_record_ids']),'Explicit accepted set plus generated exact residuals')
    require(set(handoff['standalone_pending'])==set(pending)-{l['pending_record']for l in links.values()},'Standalone new leads persisted')
    freeze=read('campaign-code/theory375/root/reviewed-mathematics-freeze-v1.json')
    require(freeze['root_adjudicated'] is True and freeze['unresolved_blocking_issues']==[] and freeze['automatic_promotions']==0,'Root mathematics freeze')
    for p in freeze['reviews']+freeze['review_seals']+freeze['corrective_evidence']+freeze['lane_advisories']+[freeze['root_mathematical_adjudication']]:checked(p,True)
    return dict(status='PASS',cumulative_records=len(all_rows),cumulative_scoped=pub['cumulative_scoped'],cumulative_pending=pub['cumulative_pending'],new_records=len(records),new_scoped=len(scoped),new_pending=len(pending),literal_residuals=len(links),new_generated_residuals=len(generated),existing_distinct_residuals_reused=len(links)-len(generated),registered_parents=63,mathematical_authority_reassessed=False)

def works_trajectory():
    w=read('theory375-work-evidence-manifest-v1.json')
    require(w['parent']['path']=='theory374-work-evidence-manifest-v1.json','Current work parent tip')
    checked(w['parent'],True);checked(w['publication'],True)
    require({p['path']for p in w['works']}=={f'work-{n}.md'for n in range(41929,41933)},'Fresh work IDs')
    union=[]
    for p in w['works']:
        checked(p,True);n=Path(p['path']).stem.split('-')[1]
        ev=read(f'evidence/Theory375-work-{n}-v1.json');union.extend(ev['records'])
        for q in ev['evidence']+ev['reviews']+[ev['admission']]:checked(q,True)
    expected={r['id']for r in read('atlas-deltas/theory375/reviewed-records-v1.json')['records']}
    require(len(union)==len(set(union)) and set(union)==expected,'Fine-grain work family coverage')
    t=read('campaign-code/theory375/trajectory/manifest-v1.json')
    require(t['parent']['path']=='campaign-code/theory374/trajectory/manifest-v1.json','Trajectory parent tip')
    for p in [t['parent'],t['dataset'],t['model_card']]:checked(p,True)
    data=read(t['dataset']['path']);require(data['parent']==t['parent'],'Trajectory data parent')
    require(len(data['rows'])==len(expected) and {r['record_id']for r in data['rows']}==expected,'All current canonical references')
    require(all(r['evaluation_only'] is True and r['independent_training_episode'] is False and r['native_transition_inferred'] is False for r in data['rows']),'Trajectory authority')
    card=read(t['model_card']['path']);checked(card['current_evaluation'],True)
    require(t['ESS']==0 and t['prototype_ESS']==1 and t['readiness_gate'] is False and card['training'] is False and card['learned_inference'] is False and card['RL'] is False and card['return_conditioning'] is False,'Readiness/training boundary')
    return dict(status='PASS',work_ids=list(range(41929,41933)),work_parent='Theory374-v1',trajectory_parent='Theory374-v1',trajectory_references=len(data['rows']),training_ESS=0,prototype_ESS=1,readiness_gate=False)

def halo_chronology():
    h=read('halo-deltas/theory375/manifest.json')
    require(len(h['conditioned'])==1 and h['conditioned'][0]['path']=='campaign-code/theory375/review-geometry/conditioned-halo-v1.json','Actual fresh conditioned packet path')
    for p in [h['blind'],h['blind_adjudication'],h['inhouse_lineage_conditioned_comparison']]+h['conditioned']+h['reviews']:checked(p,True)
    c=read(h['conditioned'][0]['path']);checked(c['blind_packet']);checked(c['blind_seal'])
    blind=read(c['blind_packet']['path']);seal=read(c['blind_seal']['path'])
    require(datetime.fromisoformat(c['utc'])>datetime.fromisoformat(seal['sealed_utc']),'Blind then conditioned chronology')
    bs={r['client_id']:r for r in blind['clients']};cs={r['client_id']:r for r in c['clients']}
    expected={'classical-hodge','categorical-kahler','discrete-lie','condensed-perfectoid'}
    require(set(bs)==set(cs)==set(h['clients'])==expected,'Four actual standing clients')
    total=0
    for name,row in cs.items():
        actual=checked(row['baseline_spec']);old=checked(bs[name]['client_spec_pin'])
        require(PINS[actual]==PINS[old],'Standing byte pin changed from blind: '+name)
        spec=read(actual)
        require(row['baseline_digest']==bs[name]['declared_client_digest']==spec['digest'],'Client semantic digest: '+name)
        require(row['residual_before']==row['residual_after'] and row['unchanged_client_digest_verified'] is True,'Client hard residual boundary: '+name)
        hard={r['id']:r for r in row['all_hard_obligations']}
        require(set(hard)=={r['id']for r in spec['hard_obligations']},'Full client hard gates: '+name)
        require(all(v['status']=='OPEN' and not v['discharge_certificates']for v in hard.values()),'No discharge: '+name)
        require(all(v['status']=='open'for v in spec['hard_obligations']),'Original hard statuses: '+name)
        require(row['native_checker_calls']==row['native_actions']==row['Source_boots']==0,'No imaginary native execution: '+name)
        total+=len(hard)
    require(total==c['hard_gates_open']==15 and c['hard_discharges']==h['hard_gates_closed']==0,'Total hard gates remain open')
    s=read('theory375-source-context-manifest-v1.json')
    for p in s['phase_separated_lane_advisories']+s['fresh_reviews']+s['receiver_and_action_corrections']+[s['current_fullpool_metadata'],s['mathematical_adjudication']]:checked(p,True)
    require([p['path']for p in s['phase_separated_lane_advisories']]==['campaign-code/theory375/'+l+'/advisory-v1.json'for l in ['analytic','geometry','integral-history']],'Actual source author packets')
    require('source_before_constructor'not in s and 'Full bulk searches may finish afterwards'in s['source_before_constructor_qualification'],'Source phase qualification')
    for path in ['campaign-code/theory375/analytic/phase-and-source-authority-v1.json','campaign-code/theory375/analytic/afterfeedback-v1-timing-qualification.json','campaign-code/theory375/geometry/before-constructor-seal-v1.json','campaign-code/theory375/integral-history/source-first-receipt-v1.json']:raw(path)
    return dict(status='PASS',standing_clients=sorted(cs),hard_gates_open=15,standing_specs_byte_identical_to_blind=True,source_phase_qualification_present=True,full_bulk_before_choice_inferred=False)

for name,fn in [('configuration_publication',config_publication),('atlas',atlas),('grammar',grammar),('coordinates',coordinates),('reviewed_library_authority',reviewed_library),('work_trajectory_conservation',works_trajectory),('halo_source_chronology',halo_chronology)]:run(name,fn)
raw(str(Path(__file__).relative_to(R)))
for p in list(PINS):raw(p,force=True)
receipt=dict(schema='Theory375IndependentRegistryPinAuthorityAudit-v1',status='PASS'if not BLOCKERS else'FAIL',role='Fresh independent engineering registry and authority-boundary auditor',repository_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=R,text=True).strip(),checks=RESULTS,blocking_issues=BLOCKERS,exact_input_pins=[PINS[k]for k in sorted(PINS)],pin_count=len(PINS),inputs_reverified_before_freeze=True,runtime_manual_recipes_run=False,mathematical_coverage_promoted=False,authoritative_writes=0,permitted_advisory_outputs_only=True,commits=0,mirror_writes=0,automatic_promotions=0)
b=json.dumps(receipt,ensure_ascii=False,sort_keys=True,indent=2,allow_nan=False).encode()+b'\n';require(len(b)<100_000_000,'Receipt size')
require(not OUT.exists(),'Append-only output already exists');OUT.write_bytes(b)
print(json.dumps(dict(status=receipt['status'],checks=list(RESULTS),blockers=BLOCKERS,pins=len(PINS),receipt=str(OUT.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest()),sort_keys=True),flush=True)
