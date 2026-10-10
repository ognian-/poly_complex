"""Pure final-review template preparation from ACTUAL closed receipts.

Does not import Source/index code, install artifacts, or infer root adoption.
Root must review and save a separate immutable adopted review before publishing.
"""
import argparse
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
OWN = Path(__file__).resolve().parent
DESC = 'campaign-code/theory368/postchange/root-supplement-descriptor-v5.json'
MATH = 'campaign-code/theory368/postchange/root-supplement-mathematical-review-v1.json'


def path(value):
    p = Path(value)
    p = (p if p.is_absolute() else ROOT / p).resolve()
    if not p.is_relative_to(ROOT):
        raise ValueError('Repository receipt path required')
    return p


def pin(value):
    p = path(value)
    b = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(b), sha256=hashlib.sha256(b).hexdigest())


def read(value):
    return json.loads(path(value).read_bytes())


def canonical_digest(obj):
    #Supplement atlas-plan convention; continuity pointers use a different UTF8 convention.
    b = json.dumps(obj, sort_keys=True, separators=(',', ':'), ensure_ascii=True).encode()
    return hashlib.sha256(b).hexdigest()


def verified(ref):
    actual = pin(ref['path'])
    if actual != {k: ref[k] for k in ('path', 'bytes', 'sha256')}:
        raise ValueError('Changed actual receipt: ' + ref['path'])


def prepare(source293_path, closed_path):
    desc, math, full, closed = map(read, (DESC, MATH, source293_path, closed_path))
    if math.get('adjudicated_by') != 'root' or math.get('automatic_promotions') != 0:
        raise ValueError('Actual root mathematical review required')
    if math['descriptor'] != pin(DESC):
        raise ValueError('Root math review does not bind exact v5 descriptor')
    verified(desc['source_packet'])
    if not (full.get('status') == 'PASS' and full.get('request_count') == 293
            and full.get('expected_request_count') == 293
            and full.get('all_actual_owners_closed') is True
            and full.get('all_frozen_requests_executed_with_complete_branch_capture') is True
            and full.get('automatic_promotions') == 0
            and full.get('native_constructor_calls') == 0
            and full.get('actual_backend') == 'theory368_batch_planned_live_search'
            and not full.get('pending_request_ids') and not full.get('unexpected_error_branches')):
        raise ValueError('Actual complete, closed, qualified original293 Source receipt required')
    requests = full.get('requests', [])
    if len(requests) != 293 or len({r['request_id'] for r in requests}) != 293:
        raise ValueError('Missing or duplicate actual original293 request captures')
    verified(full['portfolio'])
    verified(full['freeze'])
    expected, actual = closed.get('expected_source_owner_ids'), closed.get('closed_source_owner_ids')
    if not (closed.get('schema') == 'Theory368RootClosedSourceOwners-v1'
            and closed.get('attested_by') == 'root'
            and closed.get('active_source_owner_count') == 0
            and closed.get('all_expected_owners_closed') is True
            and isinstance(expected, list) and isinstance(actual, list) and expected
            and all(isinstance(owner, str) and owner for owner in expected + actual)
            and len(expected) == len(set(expected)) and len(actual) == len(set(actual))
            and set(expected) == set(actual)):
        raise ValueError('Actual root-attested complete closed owner inventory required')
    if closed.get('full_source293') != pin(source293_path):
        raise ValueError('Closed owner inventory must bind this exact fullSource293 receipt')
    questions = desc['questions']
    if [q['id'] for q in questions] != math['accepted_pending_question_ids']:
        raise ValueError('Exact root accepted question order differs')
    local = {q['scoped_local_result']['id']: q['scoped_local_result'] for q in questions}
    if set(local) != {r['id'] for r in math['accepted_scoped_local_results']}:
        raise ValueError('Missing separately reviewed local result')
    for r in math['accepted_scoped_local_results']:
        if r['guards'] != local[r['id']]['guards'] or r['proof'] != local[r['id']]['proof']:
            raise ValueError('Local mathematical review does not bind exact proof/guards')
    return dict(schema='Theory368SupplementRootAdjudication-v2',
        adjudicated_by=None, root_adoption_required=True, automatic_promotions=0,
        admission_kind='pending-questions-and-bounded-receiver-local-results-only',
        descriptor=pin(DESC), source_packet=desc['source_packet'],
        mathematical_review=pin(MATH), closed_owners_receipt=pin(closed_path),
        full_source293=pin(source293_path),
        accepted_question_ids=[q['id'] for q in questions],
        accepted_question_digests={q['id']: canonical_digest(q) for q in questions},
        accepted_local_result_digests={k: canonical_digest(v) for k, v in local.items()},
        nonclaims=['No current publication, watch execution, native port or broader parent closure.',
                   'Actual raw Source captures are retained; root reviews them separately.',
                   'This helper supplies digests and a rejected-until-root-adopted template, never an adjudication.'])


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--source293', required=True)
    parser.add_argument('--closed-owners', required=True)
    parser.add_argument('--out', required=True)
    args = parser.parse_args()
    out = path(args.out)
    if out.parent != OWN or not out.name.startswith('root-supplement-publication-review-template-'):
        raise ValueError('New child template output required')
    result = prepare(args.source293, args.closed_owners)
    with out.open('x') as f:
        json.dump(result, f, sort_keys=True, indent=2)
        f.write('\n')
    print(json.dumps(dict(status='PREPARED-NOT-ROOT-ADOPTED', output=pin(out), Source_instances=0,
                          actual_current_publication=False, automatic_promotions=0)))
