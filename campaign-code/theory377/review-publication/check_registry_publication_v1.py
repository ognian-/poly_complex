"""Independent current registry reconstruction after Theory377 publication."""
import hashlib, json
from audit_support_v1 import *

def digest(x):
    return hashlib.sha256(json.dumps(x, sort_keys=True, separators=(',', ':'),
                                     ensure_ascii=True, allow_nan=False).encode('ascii')).hexdigest()

def jsonlines(path):
    return [json.loads(line) for line in local(path).read_bytes().splitlines()]

def chain(path):
    reverse, seen = [], set()
    while True:
        assert path not in seen, ('manifest-cycle', path)
        seen.add(path); m = read(path); reverse.append((path,m))
        if 'parent_manifest' not in m: return list(reversed(reverse))
        check_pin(dict(path=m['parent_manifest'], sha256=m['parent_manifest_sha256']))
        path = m['parent_manifest']

pub = read('theory377-scoped-math-publication-v1.json')
cfg = read('theory377-search-current-v1.json')
assert local('search-current.json').read_bytes() == local('theory377-search-current-v1.json').read_bytes()
assert local('search-manual.md').read_bytes() == local('theory377-search-manual-v1.md').read_bytes()
walk_pins(pub)
for c, p in [('current_written_atlas','atlas'),('current_written_grammar','grammar'),('current_written_coordinates','coordinates')]:
    assert cfg[c] == pub[p]
assert cfg['reviewed_frontier']['manifest'] == pub['search_library']
assert cfg['automatic_promotions'] == cfg['reviewed_frontier']['automatic_promotions'] == 0
assert cfg['reviewed_frontier']['native_execution'] is False
assert cfg['data'] == read('theory376-search-current-v1.json')['data']
assert cfg['recurrent_lanes']['corpus'] == [PREFIX+lane+'/advisory-v1.json' for lane in ['analytic','geometry','integral-history']]
for p in cfg['reviewed_frontier']['operator_dependencies']: check_pin(p)

catalog = read(pub['records']['path']); records = catalog['records']
byid = {r['id']: r for r in records}
assert len(byid) == len(records)
assert records == read(PREFIX+'root/selected-records-input-v1.json')['records']
scoped = {r['id']:r for r in records if r['record_kind']=='scoped-result'}
pending = {r['id']:r for r in records if r['record_kind']=='pending-question'}
assert len(scoped) == pub['scoped_mathematical_records']
assert len(pending) == pub['pending_new_questions']
parents = {q['commitment_id'] for q in read(PREFIX+'execution-scope-v1.json')['questions']}
for r in records:
    assert r['parents'] and set(r['parents']) <= parents
    assert r['semantic_executable'] is False and r['full_parent_closed'] is False and r['native_ports']==0
    assert r['automatic_promotions']==0
    walk_pins(r['evidence'])
admission = read(pub['root_admission']['path'])
decisions = {d['id']:d for d in admission['decisions']}
assert set(decisions)==set(byid) and admission['adjudicated_by']=='root'
for ident,r in byid.items():
    assert decisions[ident]['record_sha256']==hashlib.sha256(canonical(r)).hexdigest()
    assert decisions[ident]['authority_class']==r['authority_class']

atlas_chain = chain(pub['atlas']['path']); base=atlas_chain[0][1]
check_pin(dict(path=base['parent'],sha256=base['parent_file_sha256']))
target = json.loads(local(base['parent']).read_bytes())
collections=('nodes','edges','higher_cells','proof_routes','residual_signatures')
previous=None
for path,m in atlas_chain:
    if previous is not None and 'parent_semantic_digest' in m:
        assert m['parent_semantic_digest']==previous['target_semantic_digest']
    for col in collections:
        meta=m['collections'][col]; delta=m['deltas'][col]
        assert len(target[col])==meta['parent_length']
        check_pin(dict(path=delta['path'],sha256=delta['file_sha256']))
        lines=jsonlines(delta['path'])
        assert len(lines)==meta['delta_length']==delta['record_count']
        for row in lines:
            assert row['collection']==col and row['ordinal']==len(target[col])
            target[col].append(row['payload'])
        assert len(target[col])==meta['target_length']
    target=dict(m['top_level_overlay'],**{c:target[c] for c in collections});previous=m
assert digest(target)==atlas_chain[-1][1]['target_semantic_digest']
counts={c:len(target[c]) for c in collections}; assert counts==pub['global_counts']
for col in collections:
    assert len({r['id'] for r in target[col]})==len(target[col])
    assert digest(target[col])==atlas_chain[-1][1]['collections'][col]['target_collection_digest']
newnodes=[r['payload'] for r in jsonlines('atlas-deltas/theory377/atlas/nodes.jsonl')]
assert {r['id'] for r in newnodes}==set(byid)
assert all(r['authority_class']==byid[r['id']]['authority_class'] and r['semantic_executable'] is False and r['native_ports']==0 for r in newnodes)

grammar_chain=chain(pub['grammar']['path']); base=read(grammar_chain[0][1]['parent'])
assert digest(base)==grammar_chain[0][1]['parent_digest']
productions=list(base['productions']);previous=None
for path,m in grammar_chain:
    if previous is not None and 'parent_target_digest' in m: assert m['parent_target_digest']==previous['target_digest']
    assert len(productions)==m['parent_length']
    check_pin(dict(path=m['delta_path'],sha256=m['delta_sha256']))
    rows=jsonlines(m['delta_path']);assert len(rows)==m['delta_length']
    for r in rows:
        assert r['ordinal']==len(productions);productions.append(r['payload'])
    assert len(productions)==m['target_length'];previous=m
assert digest(productions)==grammar_chain[-1][1]['target_digest']
assert len({r['id'] for r in productions})==len(productions)
newgrammar=[r['payload'] for r in jsonlines('atlas-deltas/theory377/grammar.jsonl')]
assert {r['receiver_record_id'] for r in newgrammar}==set(scoped)
assert all(r['native_binding'] is None and r['semantic_executable'] is False and r['automatic_promotions']==0 for r in newgrammar)

# Coordinate history contains legacy semantic self-seals and later byte pins.
reverse=[];seen=set();p=pub['coordinates']['path'];legacy=[]
while True:
    assert p not in seen;seen.add(p);m=read(p);reverse.append((p,m))
    if isinstance(m.get('parent_manifest'),dict):check_pin(m['parent_manifest'])
    if not m.get('parent_delta'):break
    if 'parent_delta_sha256' in m:check_pin(dict(path=m['parent_delta'],sha256=m['parent_delta_sha256']))
    else:
        assert digest({k:v for k,v in m.items() if k!='digest'})==m['digest'];legacy.append(p)
    p=m['parent_delta'].replace('.jsonl','.json')
coord_chain=list(reversed(reverse));base=read('theory196-coordinate-registry.json')
check_pin(dict(path=base['jsonl'],sha256=base['jsonl_sha256']))
coordinates=jsonlines(base['jsonl']);assert len(coordinates)==base['count']
first=int(Path(coord_chain[0][0]).stem.split('-')[0].removeprefix('theory'))
coord_chain=[(f'theory{n}-coordinate-delta.json',read(f'theory{n}-coordinate-delta.json')) for n in range(196,first)]+coord_chain
for path,m in coord_chain:
    assert m.get('parent_count',len(coordinates))==len(coordinates)
    check_pin(dict(path=m['jsonl'],sha256=m['jsonl_sha256']))
    rows=jsonlines(m['jsonl']);assert len(rows)==m.get('new_count',m.get('count'))
    coordinates.extend(rows);assert m.get('target_count',len(coordinates))==len(coordinates)
assert len({r['id'] for r in coordinates})==len(coordinates)
current=read(pub['coordinates']['path']);newcoords=jsonlines(current['jsonl'])
assert newcoords==current['records'] and digest(newcoords)==current['digest']
assert {r['carrier'] for r in newcoords}==set(scoped)
assert all(r['authority']==scoped[r['carrier']]['authority_class'] and r['semantic_executable'] is False and r['automatic_promotions']==0 for r in newcoords)

library=read(pub['search_library']['path']);all_records=[]
for entry in library['libraries']:
    check_pin(entry['records']);check_pin(entry['admission'])
    cat=read(entry['records']['path'])
    assert cat['mathematical_results']==sum(r['record_kind']=='scoped-result' for r in cat['records'])
    assert cat['pending_questions']==sum(r['record_kind']=='pending-question' for r in cat['records'])
    all_records.extend(cat['records'])
assert len(all_records)==len({r['id'] for r in all_records})==pub['cumulative_reviewed_records']
assert sum(r['record_kind']=='scoped-result' for r in all_records)==pub['cumulative_scoped']
assert sum(r['record_kind']=='pending-question' for r in all_records)==pub['cumulative_pending']
handoff=read(PREFIX+'root/residual-handoff-v1.json');links={r['scoped_record']:r for r in handoff['rows']}
assert set(links)==set(scoped)
opening=read(PREFIX+'execution-scope-v1.json')
existing={(q['commitment_id'],f['facet_id']) for q in opening['questions'] for f in q['current_facet_receiver_interpretations']}
done={(r['commitment_id'],r['facet_id']) for r in read(PREFIX+'root/local-debt-lifecycle-v1.json')['completed_bindings']}
decisions=read(PREFIX+'root/root-residual-decisions-v1.json')['residual_targets']
for ident,r in scoped.items():
    link=links[ident]
    assert link['literal_remaining_operand']==r['remaining_operand']
    assert link['existing_bindings'] or link['new_pending_records']
    assert link['full_parent_closed'] is False and link['root_manual_disposition'] is True
    for binding in link['existing_bindings']:
        key=(binding['commitment_id'],binding['facet_id']) if isinstance(binding,dict) else tuple(binding)
        assert key in existing-done,('unregistered-or-completed-residual-target',ident,key)
    for question in link['new_pending_records']:
        assert question in pending
    for field in ('existing_bindings','new_pending_records','completed_subtests','remaining_operands','parent_question_guards','cross_line_guard_bindings','next_action'):
        assert link[field]==decisions[ident].get(field,[] if field!='next_action' else None),('residual-decision-loss',ident,field)
    assert link['remaining_operands'] and link['next_action']
    for operand in link['remaining_operands']:
        assert operand['remaining_operand'] and operand['next_action']
        assert operand.get('existing_bindings') or operand.get('parent_question_guards') or operand.get('new_pending_records'),('unmapped-residual-clause',ident,operand)
freeze=read(PREFIX+'root/reviewed-mathematics-freeze-v1.json')
assert freeze['root_adjudicated'] is True and freeze['unresolved_blocking_issues']==[] and freeze['automatic_promotions']==0
walk_pins(freeze)
receipt=save('registry-publication-receipt-v1.json',dict(
    schema='Theory377IndependentRegistryPublicationAudit-v1',status='PASS',
    authority='Independent registry reconstruction, pins, exact addresses and authority boundaries; mathematical proofs remain root-adjudicated.',
    publication=pin('theory377-scoped-math-publication-v1.json'),configuration=pin('search-current.json'),
    atlas_segments=len(atlas_chain),atlas_counts=counts,atlas_semantic_digest=atlas_chain[-1][1]['target_semantic_digest'],
    grammar_segments=len(grammar_chain),grammar_productions=len(productions),new_written_productions=len(newgrammar),
    coordinate_segments=len(coord_chain),coordinates=len(coordinates),new_coordinates=len(newcoords),legacy_coordinate_semantic_seals=legacy,
    current_scoped=len(scoped),current_pending=len(pending),cumulative_records=len(all_records),literal_residual_handoffs=len(links),
    verified_file_pins=list(FILE_CHECKS.values()),root_adjudicated=False,
    automatic_promotions=0,new_native_rules=0,new_native_interfaces=0,authoritative_mutations=0))
print(json.dumps(dict(status='PASS',receipt=receipt,records=len(records))))
