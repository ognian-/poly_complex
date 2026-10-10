"""Verified, read-only search of four written refinements of existing questions.

This service supplements the frozen Theory368 Source index. It creates no owner,
native input, proof, promotion, or atlas mutation.
"""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import re

ROOT = Path(__file__).resolve().parents[1]
ADMISSION = {
    'path': 'campaign-code/theory368/postchange/root-existing-frontier-refinement-adjudication-v1.json',
    'bytes': 11466,
    'sha256': '60a373c5577afd93cf734f7fc60d3acd669cd6e70711a5196ec4104c8b433b7f',
}


def verify_bytes(expected, content):
    if len(content) != expected['bytes'] or sha256(content).hexdigest() != expected['sha256']:
        raise ValueError('Changed written-refinement evidence: ' + expected['path'])


def checked_read(ref):
    path = (ROOT / ref['path']).resolve()
    if not path.is_relative_to(ROOT) or not path.is_file():
        raise ValueError('Refinement evidence must be a contained repository file')
    content = path.read_bytes()
    verify_bytes(ref, content)
    return content


def library():
    packet = json.loads(checked_read(ADMISSION))
    if (packet['schema'] != 'Theory368RootExistingFrontierRefinementAdjudication-v1'
            or packet['adjudicated_by'] != 'root'
            or packet['status'] != 'PASS-SCOPED-WRITTEN-REFINEMENTS'
            or packet['automatic_promotions'] != 0 or len(packet['refinements']) != 4):
        raise ValueError('Unreviewed written-refinement packet')
    rows = packet['refinements']
    tests = json.loads(checked_read(packet['existing_tests']))
    original_tests = {r['id']: r for r in tests['subtests']}
    for row in rows:
        if (row['complete_subtest_closed'] is not False or row['full_original_parent_closed'] is not False
                or row['new_native_ports'] != 0 or row['automatic_promotions'] != 0):
            raise ValueError('Written refinement exceeds admitted authority')
        for proof in row['proofs']:
            checked_read(proof)
        original = original_tests[row['existing_subtest_id']]
        if original['completion_test'] != row['original_question_and_completion_test']:
            raise ValueError('Refinement lost its original completion test')
        row['full_original_guarded_subtest'] = original
    return rows


def search(question, limit=4):
    if not isinstance(question, str) or not question.strip() or len(question) > 4096:
        raise ValueError('Supply a nonempty query of at most4096 characters')
    if type(limit) is not int or not 1 <= limit <= 4:
        raise ValueError('Refinement display limit must be an integer1..4')
    rows = library()
    terms = set(re.findall(r'[a-z0-9]+', question.casefold()))
    exact = question.strip()
    matches = []
    for row in rows:
        addresses = [row['existing_subtest_id']] + row['existing_facet_ids'] + row['parent_ids']
        if exact in addresses:
            score, route = len(terms) + 1000, 'exact-existing-address'
        else:
            body = ' '.join([row['root_admitted_scoped_written_statement'],
                             row['remaining_operand'], row['original_question_and_completion_test']])
            words = set(re.findall(r'[a-z0-9]+', body.casefold()))
            if not terms or not terms <= words:
                continue
            score, route = len(terms), 'literal-all-term-written-search'
        matches.append(dict(id=row['existing_subtest_id'], score=score, retrieval_route=route,
                            full_root_admitted_record=row, admission=ADMISSION))
    matches.sort(key=lambda x: (-x['score'], x['id']))
    return dict(schema='Theory368ReviewedExistingQuestionRefinementSearch-v1',
        query=question, library_records=4, eligible_records=len(matches), matches=matches[:limit],
        scope='Four root-adjudicated written local refinements; frozen Source index and native ports remain separate.',
        empty_result_bound='This four-record literal library and the supplied query; no mathematical no-path conclusion.',
        authority='Root-adjudicated independently reconstructed written mathematics; complete original tests remain pending.',
        native_input_inferred=False, native_checker_calls=0, native_constructor_calls=0,
        Source_instances=0, automatic_promotions=0, atlas_mutations=0)


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('info')
    query = sub.add_parser('query')
    query.add_argument('question')
    query.add_argument('--limit', type=int, default=4)
    args = parser.parse_args()
    if args.command == 'info':
        rows = library()
        result = dict(schema='Theory368ReviewedExistingQuestionRefinementLibrary-v1',
            admission=ADMISSION, records=len(rows),
            existing_subtest_ids=[r['existing_subtest_id'] for r in rows],
            root_written_only=True, complete_original_tests_pending=True,
            native_constructor_calls=0, Source_instances=0, automatic_promotions=0)
    else:
        result = search(args.question, args.limit)
    print(json.dumps(result, sort_keys=True, indent=2, ensure_ascii=False))


if __name__ == '__main__':
    main()
