"""Theory367 compact metadata references. Importing does no source/search I/O."""
from __future__ import annotations
from hashlib import sha256
from pathlib import Path
import importlib.util
import json
import sys

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
sys.dont_write_bytecode = True
spec = importlib.util.spec_from_file_location('t366_readonly_metadata_common', ROOT / 'campaign-code/theory366/discovery-prep/common.py')
metadata = importlib.util.module_from_spec(spec)
spec.loader.exec_module(metadata)
canonical, digest, walk, pointer = metadata.canonical, metadata.digest, metadata.walk, metadata.pointer
short_query, lexical_bounds = metadata.short_query, metadata.lexical_bounds
now, exact_zero, assert_zero_tree = metadata.now, metadata.exact_zero, metadata.assert_zero_tree

def pin(path):
    path = Path(path)
    target = path if path.is_absolute() else ROOT / path
    raw = target.read_bytes()
    return dict(path=str(target.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def read(path):
    p = Path(path)
    return json.loads((p if p.is_absolute() else ROOT / p).read_bytes())

def verify_pin(ref):
    if pin(ref['path']) != {k: ref[k] for k in ('path','bytes','sha256')}:
        raise ValueError('Changed metadata pin: ' + ref['path'])

def reference(pointer_, value, scope_key='opening'):
    return dict(scope_key=scope_key, json_pointer=pointer_, canonical_sha256=digest(value), full_record_preserved=True)

def resolve_ref(registry, ref, cache):
    key = ref['scope_key']
    if key not in cache:
        verify_pin(registry[key])
        cache[key] = read(registry[key]['path'])
    value = pointer(cache[key], ref['json_pointer'])
    if digest(value) != ref['canonical_sha256']:
        raise ValueError('Changed full context: ' + ref['json_pointer'])
    return value

def write(name, value, directory=OWN):
    p = (directory / name).resolve()
    if not p.is_relative_to(OWN):
        raise ValueError('Only scope-design outputs are owned')
    p.parent.mkdir(parents=True, exist_ok=True)
    with p.open('x') as h:
        json.dump(value, h, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False)
        h.write('\n')
    return pin(p)

def compact_inventory(scope):
    """Walk every whole parent, retaining all full variants and occurrences."""
    parents, facets, operative, candidates = {}, {}, {}, {}
    for qi, q in enumerate(scope['questions']):
        cid, qp = q['commitment_id'], '/questions/' + str(qi)
        if cid in parents:
            raise ValueError('Duplicate parent')
        ids = set()
        for p, row in walk(q, qp):
            if 'facet_id' not in row:
                continue
            fid, h = row['facet_id'], digest(row)
            f = facets.setdefault(fid, dict(facet_id=fid, variants={}, parents=set(), occurrences=[]))
            f['variants'].setdefault(h, reference(p, row))
            f['parents'].add(cid)
            f['occurrences'].append(dict(parent=cid,json_pointer=p,canonical_sha256=h))
            ids.add(fid)
        latest = {}
        for fi, row in enumerate(q.get('current_facet_receiver_interpretations', [])):
            if not row.get('current_remaining_operand'):
                raise ValueError('Missing operative remaining operand')
            latest[row['facet_id']] = (fi, row)
        for fid, (fi, row) in latest.items():
            f = operative.setdefault(fid, dict(facet_id=fid,parents=[],interpretations=[],operand_refs=[]))
            ip = qp + '/current_facet_receiver_interpretations/' + str(fi)
            f['parents'].append(cid)
            f['interpretations'].append(dict(parent=cid,full_interpretation=reference(ip,row)))
            rr = reference(ip+'/current_remaining_operand',row['current_remaining_operand'])
            if rr['canonical_sha256'] not in {v['canonical_sha256'] for v in f['operand_refs']}:
                f['operand_refs'].append(rr)
        for fi, row in enumerate(q.get('pending_candidate_extensions', [])):
            fid, h = row['facet_id'], digest(row)
            c = candidates.setdefault(fid,dict(facet_id=fid,parents=[],variants={}))
            c['parents'].append(cid)
            c['variants'].setdefault(h,reference(qp+'/pending_candidate_extensions/'+str(fi),row))
        categories = {
            'question_and_completion': ('question','completion_test','original_registered_next_action','next_action','exact_missing_operand','current_parent_remaining_operand','remaining_full_question','concrete_new_probe'),
            'guards_and_authority': tuple(k for k in q if 'guard' in k or k in ('authority','facet_state_note','local_debt_transition_note')),
            'proof_and_local_inputs': tuple(k for k in q if k.startswith('current_local_inputs_') or k in ('local_evidence','integrated_local_advances','accepted_actual_math_facets','accepted_source_facets','accepted_cross_facets','complete_proposal_addenda_from_theory366')),
            'attempt_and_root_review': ('last_attempt_evidence','last_root_result','final_root_adjudication'),
            'producer_and_source_inputs': ('dependencies','source_ids','source_context_refs','historical_source_context_refs','current_source_context_manifest','pending_candidate_extensions','accepted_discussion_routes_from_theory366','retained_pending_cross_line_routes'),
            'reopening_and_watches': ('watch_inputs','watch_lines','accepted_discussion_route_watch_inputs'),
        }
        parents[cid] = dict(commitment_id=cid,question=q['question'],completion_test=q['completion_test'],full_parent=reference(qp,q),
            field_references={group:{k:reference(qp+'/'+k,q[k])for k in keys if k in q}for group,keys in categories.items()},
            current_operative_facet_ids=sorted(latest),all_facet_ids=sorted(ids),pending_candidate_ids=sorted({r['facet_id']for r in q.get('pending_candidate_extensions',[])}),
            dependencies=q.get('dependencies',[]),watch_lines=q.get('watch_lines',[]),lines=q.get('lines',[]),all_other_fields_preserved_by_full_parent=True)
    for f in facets.values():
        f['parents'] = sorted(f['parents'])
        f['variants'] = [dict(canonical_sha256=h,full_record=r)for h,r in sorted(f['variants'].items())]
    for c in candidates.values():
        c['parents'] = sorted(set(c['parents']))
        c['variants'] = [dict(canonical_sha256=h,full_record=r)for h,r in sorted(c['variants'].items())]
    return parents,facets,operative,candidates

def check_references(document, registry, cache):
    unique = {}
    for _, row in walk(document):
        if {'scope_key','json_pointer','canonical_sha256'} <= set(row):
            unique[(row['scope_key'],row['json_pointer'],row['canonical_sha256'])] = row
    for row in unique.values():
        resolve_ref(registry,row,cache)
    return len(unique)
