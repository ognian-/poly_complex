#!/usr/bin/env python3
"""Reviewed standalone current metadata arm; no full Source/native owner.

Existing SQLite is read-only/immutable. The public deterministic lexical index
and source projection are used once; complete index seals run only at start/end.
"""
import argparse
from collections import Counter
from copy import deepcopy
import fcntl
from hashlib import sha256
import os
from pathlib import Path
import sqlite3
import sys
import time
from types import SimpleNamespace

from common_v1 import ROOT, OWN, canonical, digest, now, pin, read, Resolver, write_new, zero_invariant

sys.dont_write_bytecode = True


def sha_file(path):
    h = sha256()
    with Path(path).open('rb') as stream:
        for block in iter(lambda:stream.read(1 << 20),b''):
            h.update(block)
    return h.hexdigest()


def verify_external(ref):
    p = Path(ref['path'])
    if not p.is_absolute() or p.is_symlink() or p.stat().st_size != ref['bytes'] or sha_file(p) != ref['sha256']:
        raise ValueError('Changed read-only cache witness: ' + ref['path'])


def seal(index):
    return digest(dict(rows=index.rows,features={k:sorted(v) for k,v in index.features.items()},
                       postings={k:sorted(v) for k,v in index.postings.items()},concepts=index.concepts))


def metadata_query(index, lookup, query, cap):
    # The public implementation decides the complete score order. Request the
    # full eligible pool before either display cap; no historical cap reranking.
    actual = index.search(query,limit=len(index.rows))
    pool = actual['portfolio']
    if len(pool) != actual['before_cap'] or actual['lost_to_cap'] != 0:
        raise ValueError('Public complete metadata pool truncated')
    full, groups, selected, trace = [], {}, [], []
    for rank, card in enumerate(pool,1):
        family = lookup.get(card['id'])
        fid = family['family'] if family else 'occurrence:' + card['id']
        row = dict(source_record=deepcopy(card),raw_rank=rank,display_family_id=fid,
            reviewed_family_reference=deepcopy(family),family_is_mathematical_equivalence=False,
            guard_certificate_supplied_by_metadata=False,native_binding_inferred=False,automatic_promotions=0)
        full.append(row)
        siblings = groups.setdefault(fid,[])
        first = not siblings
        siblings.append(card['id'])
        choose = first and len(selected) < cap
        if choose:
            selected.append(deepcopy(row))
        trace.append(dict(id=card['id'],family=fid,raw_rank=rank,selected=choose,
            reason='first exact display-family representative' if choose else 'retained sibling' if not first else 'review cap exhausted'))
    if pool and selected[0]['source_record']['id'] != pool[0]['id']:
        raise ValueError('Exact family display changed the public top1')
    return dict(schema='Theory368StandaloneCurrentMetadataProposal-v1',question=query,
        full_eligible_metadata=full,raw_cap4=deepcopy(full[:cap]),family_cap4=selected,
        exact_display_groups=groups,selection_trace=trace,public_complete_pool=actual,
        indexed_records=len(index.rows),eligible_pool_count=len(pool),independent_display_families=len(groups),
        top1_preserved=True,abstained=actual['abstained'],cap=cap,
        metadata_premise_authority='Source-addressed lexical metadata with inherited annotations only; no source theorem or native guard is inferred.',
        automatic_promotions=0,native_checker_calls=0)


def run(ready_path):
    ready = read(ready_path)
    if ready.get('schema') != 'Theory368StandaloneCurrentMetadataArmReady-v1' or ready.get('authorized_by') != '/root':
        raise ValueError('Explicit root standalone-arm review required')
    for k in ('root_reviewed','static_import_boundary_reviewed','arm_execution_authorized'):
        if ready.get(k) is not True:
            raise ValueError('Root standalone readiness false: ' + k)
    zero_invariant(ready)
    verifier = Resolver({})
    verifier.verify_pin(ready['plan']); verifier.verify_pin(ready['runner'])
    if ready['runner'] != pin(__file__):
        raise ValueError('Changed reviewed standalone runner')
    plan = read(ready['plan']['path'])
    zero_invariant(plan)
    if plan['total_request_count'] > plan['query_limit'] or plan['display_cap_per_arm'] != 4 or plan['native_checker_budget'] != 0:
        raise ValueError('Changed bounded metadata-arm budget')
    required = [plan['original_full_source_portfolio'],plan['additional_questions'],plan['configuration'],
        plan['complete_context'],plan['execution_scope'],plan['opening_gate'],plan['blind_packet'],
        *plan['code_pins'],*plan['public_helper_import_closure'],*plan['canonical_data_pins']]
    for ref in required:
        verifier.verify_pin(ref)
    for ref in (plan['immutable_database'],plan['existing_entry_owner'],plan['existing_cache_owner']):
        verify_external(ref)
    portfolio = read(plan['original_full_source_portfolio']['path'])
    extras = read(plan['additional_questions']['path'])['requests']
    requests = [*portfolio['requests'],*extras]
    if len(requests) != plan['total_request_count'] or len({r['request_id'] for r in requests}) != len(requests):
        raise ValueError('Complete original293 plus new-discovery5 inventory required')
    out = OWN / 'runs' / 'metadata-arm-v1'
    if (out / 'freeze.json').exists() or not all((out / 'queries' / r['kind']).is_dir() for r in requests):
        raise ValueError('Occupied/unprepared standalone output routes')
    freeze = write_new(out / 'freeze.json',dict(schema='Theory368StandaloneMetadataExecutionFreeze-v1',
        started_utc=now(),plan=ready['plan'],ready=pin(ready_path),requests=plan['original_full_source_portfolio'],
        extra_requests=plan['additional_questions'],total_requests=len(requests),automatic_promotions=0,
        full_Source_instances=0,native_checker_budget=0,complete_question_proposals_frozen_before_constructor_choice=True,
        boundary=plan['authority']))
    # Only the statically inspected public helper import graph is activated.
    # No managed cache, global mechanism index, lowerer, Source or native owner
    # is instantiated; the SimpleNamespace projection exposes only metadata_rows.
    sys.path.insert(0,str(ROOT / 'apoly'))
    from theory267_retrieval import DeterministicTextIndex
    from theory323_source import metadata_rows, annotate
    from theory253_global_index import grammar_chain, coordinate_chain
    lease, connection = None, None
    results, failure, initial, final = [], None, None, None
    started = time.perf_counter()
    try:
        lease = os.open(plan['existing_shared_lease_path'],os.O_RDONLY | os.O_NOFOLLOW)
        fcntl.flock(lease,fcntl.LOCK_SH | fcntl.LOCK_NB)
        db = Path(plan['immutable_database']['path'])
        connection = sqlite3.connect(db.as_uri() + '?mode=ro&immutable=1',uri=True)
        meta = dict(connection.execute('SELECT key,value FROM persistent_meta'))
        if meta['root_digest'] != plan['cache_root_digest']:
            raise ValueError('Read-only DB is not the current367 manifest projection')
        config = read(plan['configuration']['path'])['data']
        grammar, gh = grammar_chain(ROOT,config['grammar'])
        coordinates, ch = coordinate_chain(ROOT,config['coordinates'])
        handles = {**gh,**ch}
        if set(gh) & set(ch):
            raise ValueError('Grammar/coordinate metadata ID collision')
        projection = SimpleNamespace(atlas=SimpleNamespace(connection=connection),grammar=grammar,
            coordinates=coordinates,handle=lambda identity:handles[identity])
        index = DeterministicTextIndex(metadata_rows(projection))
        annotate(SimpleNamespace(metadata=index,reviewed=SimpleNamespace(rows={})),
            read('theory267-coordinate-bindings.json'),read('theory269-source-clarifications.json'))
        family_map = read('theory367-metadata-family-map-v1.json')
        if family_map.get('adjudicated_by') != 'root' or family_map.get('automatic_promotions') != 0:
            raise ValueError('Root-reviewed exact display map required')
        lookup, all_ids = {}, set()
        for family in family_map['families']:
            for identity in family['exact_metadata_ids']:
                if identity in all_ids:
                    raise ValueError('Duplicate exact family binding')
                all_ids.add(identity)
                if identity in index.rows:
                    lookup[identity] = deepcopy(family)
        initial = seal(index)
        for number, request in enumerate(requests,1):
            actual = metadata_query(index,lookup,request['query'],4)
            raw = write_new(out / 'queries' / request['kind'] / (request['identity'] + '.json.gz'),
                dict(schema='Theory368StandaloneActualMetadataRaw-v1',status='PASS',frozen_request=request,
                    proposal=actual,complete_context=request['full_context'],initial_index_digest=initial,
                    root_reviewed_family_map=pin('theory367-metadata-family-map-v1.json'),
                    standalone_metadata_only=True,full_Source_called=False,source_theorem_verified=False,
                    native_checker_calls=0,native_constructor_calls=0,automatic_promotions=0,
                    constructor_choice_still_separate=True))
            results.append(dict(request_id=request['request_id'],kind=request['kind'],identity=request['identity'],
                parents=request['target_parent_ids'],raw=raw,frozen_request_sha256=digest(request),
                eligible_pool_count=actual['eligible_pool_count'],display_families=actual['independent_display_families'],
                raw_cap4_ids=[r['source_record']['id'] for r in actual['raw_cap4']],
                family_cap4_ids=[r['source_record']['id'] for r in actual['family_cap4']],
                top1_preserved=actual['top1_preserved'],automatic_promotions=0))
            if number % 25 == 0 or number == len(requests):
                print('CHECKPOINT standalone metadata ' + str(number) + '/' + str(len(requests)),flush=True)
        final = seal(index)
        if initial != final:
            raise ValueError('Actual metadata rows/features/postings changed during standalone run')
        for ref in required:
            # A new verifier forces actual final pin checks rather than using
            # the initial verified-container memo table.
            Resolver({}).verify_pin(ref)
        for ref in (plan['immutable_database'],plan['existing_entry_owner'],plan['existing_cache_owner']):
            verify_external(ref)
    except BaseException as exc:
        failure = dict(exception_type=type(exc).__name__,reason=str(exc))
    finally:
        if connection is not None:
            connection.close()
        if lease is not None:
            os.close(lease)
    success = failure is None and len(results) == len(requests)
    result = dict(schema='Theory368StandaloneMetadataArmExecutionReceipt-v1',status='PASS' if success else 'FAIL',
        plan=ready['plan'],freeze=freeze,ended_utc=now(),elapsed_seconds=time.perf_counter() - started,
        original_request_count=293,new_discovery_request_count=5,total_request_count=len(requests),completed_requests=len(results),
        requests=results,initial_complete_index_digest=initial,final_complete_index_digest=final,
        complete_index_hashes_run=2,full_Source_instances=0,full_Source_calls=0,
        standalone_public_metadata_query_calls=len(results),native_checker_calls=0,native_constructor_calls=0,
        model_calls=0,automatic_promotions=0,cache_mirror_or_canonical_writes=0,
        equal_display_cap=4,equal_native_checker_budget=0,all_raw_eligible_pools_preserved=success,
        full_Source293_remains_separately_required=True,first_origin_for_inherited_results_claimed=False,
        source_verification_or_mathematical_construction_claimed=False,
        authority='Standalone actual current pinned metadata arm only; owner-wide/permanent mutation checks and all omitted Source arms are not executed here.',
        failure=failure)
    rp = write_new(out / ('receipt.json' if success else 'failure.json'),result)
    print(dict(status=result['status'],completed_requests=len(results),receipt=rp),flush=True)
    return 0 if success else 1


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    parser.add_argument('--ready',required=True)
    args = parser.parse_args()
    raise SystemExit(run(args.ready))
