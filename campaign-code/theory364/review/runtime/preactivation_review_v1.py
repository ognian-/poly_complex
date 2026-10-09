"""Independent changed4 staged closure review; never constructs a live backend."""
from datetime import datetime, timezone
from hashlib import sha256
from pathlib import Path
import ast
import gzip
import json

ROOT = Path(__file__).resolve().parents[4]
OWN = Path(__file__).resolve().parent


def read(path):
    file = ROOT / path
    raw = file.read_bytes()
    return json.loads(gzip.decompress(raw) if file.suffix == '.gz' else raw)


def pin(path):
    raw = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def main():
    staged_path = 'campaign-code/theory364/search-prep/theory364-search-revision-dependencies.staged.json'
    staged = read(staged_path)
    assert staged['automatic_promotions'] == staged['new_native_rules'] == staged['new_native_interfaces'] == 0
    assert staged['external_source_cards_are_native_inputs'] is False
    assert staged['mirrored_corpus_counts_changed'] is False
    backend = staged['reviewed_unactivated_backend']['path']
    source = (ROOT / backend).read_text()
    assert source.count("EXTENSION_SHA='PENDING'") == 1
    assert pin(backend)['sha256'] == staged['reviewed_unactivated_backend']['sha256']
    assert source == (ROOT / 'campaign-code/theory364/search-prep/backend-draft.py').read_text()
    assert (ROOT / 'apoly/theory364_search.py').read_bytes() == (ROOT / 'campaign-code/theory364/search-prep/cli-draft.py').read_bytes()
    ast.parse(source)
    refs = {row['path']: row['sha256'] for row in staged['pins']}
    assert len(refs) == len(staged['pins'])
    for row in staged['pins'] + staged['parent_manifests']:
        assert pin(row['path'])['sha256'] == row['sha256'], ('changed-staged-pin', row['path'])
    old = read('theory363-search-revision-dependencies-v2.json')
    expected3 = {row['path']: row['sha256'] for row in old['pins'] + old['parent_manifests']}
    for name in ('theory363-search-revision-dependencies-v2.json', 'apoly/theory363_live_search_current_v2.py'):
        expected3[name] = pin(name)['sha256']
    assert all(refs.get(path) == digest for path, digest in expected3.items()), 'full3 extension missing from new4 closure'
    assert staged['parent_manifests'] == [{k: v for k, v in pin('theory363-search-revision-dependencies-v2.json').items() if k != 'bytes'}]
    for name in ('contract', 'filesystem_guard'):
        path = staged['verification_profile'][name]
        assert refs.get(path) == pin(path)['sha256'], ('current4-profile-unpinned', path)
    for path in ('campaign-code/theory364/root/graph_pair_guard.py',
                 'campaign-code/theory364/root/graph-pair-guard-receipt-v1.json',
                 'theory364-discovery-candidates-v2.json'):
        assert refs.get(path) == pin(path)['sha256']
    assert staged['verification_profile']['native_rules'] == 420
    assert staged['verification_profile']['native_interfaces'] == 432
    assert staged['verification_profile']['native_verifier_accelerated'] is False
    actual_config = read('search-current.json')
    assert actual_config['backend'] == 'theory363_live_search_current_v2', 'current3 must remain active before root activation'
    publication = read('theory364-publication.json')
    assert staged['current'] == publication['current']
    context = read('theory364-question-context-v1.json')
    scope = read('campaign-code/theory364/execution-scope-v1.json')
    parents = {row['commitment_id']: row for row in scope['questions']}
    assert len(context['rows']) == len(parents) == 63
    assert {row['commitment_id'] for row in context['rows']} == set(parents)
    for row in context['rows']:
        parent = parents[row['commitment_id']]
        for key in ('question', 'completion_test', 'original_registered_next_action'):
            assert row[key] == parent[key]
        assert row['full_opening_record']['json_pointer'] == '/questions/' + str(scope['questions'].index(parent))
        assert row['full_opening_record']['scope']['sha256'] == pin('campaign-code/theory364/execution-scope-v1.json')['sha256']
    adjudication = read('theory364-commitment-adjudication-v1.json')
    assert adjudication['adjudicated_by'] == 'root' and adjudication['automatic_promotions'] == 0
    assert adjudication['full_parent_closures'] == 0
    assert {row['commitment_id'] for row in adjudication['rows']} == set(parents)
    sources = read('theory364-source-context-manifest-v1.json')
    assert len(sources['new_sources']) == sources['current_selected_source_entries'] == 19
    assert sources['mirrors_read_only'] is True and sources['source_paper_theorems_are_not_receiver_maps'] is True
    index = read('campaign-code/theory364/review/runtime/external-index-receipt-v1.json')
    assert index['status'] == 'PASS' and index['cards'] == 9
    assert index['pins'][0] == pin('theory364-external-sourcecards-v1.json')
    output = dict(schema='Theory364IndependentPreactivationRuntimeReview-v1', status='ACCEPTED_PENDING_ROOT_SOLE_ACTIVATION',
                  created_utc=datetime.now(timezone.utc).isoformat(), authority='Independent exact staged-pin and changed-data/guard review; root solely activates/adjudicates',
                  automatic_promotions=0, reviewed_staged=pin(staged_path), reviewed_pending_backend=pin(backend),
                  retained3_closure_pins=len(expected3), exact_staged_pins=len(refs),
                  original63_question_contexts=True, original63_full_parent_closures=0,
                  new_source_context_rows=19, external_card_count=9, new_local_facets=19,
                  profile_reference_finding_resolved=True, immutable_profile_documents_pinned=True,
                  root_graph_pair_guard_pinned=True, source_card_actual_index_pass=True,
                  current3_still_active=True, current4_backend_constructed=False,
                  mathematical_constructors_replayed=0, Source_query_calls=0,
                  no_automatic_input_inference=True, inherited_native_counts=[420, 432],
                  pending_actual_controls=['Root sole digest activation and actual4 configuration/manual readiness',
                                           'Changed actual4 documented recipes including one native compatibility checker',
                                           'One bounded actual4 pin/eager/card/source-extension/receiver guard control',
                                           'Root all63 captured watched branches and final continuity successor'],
                  evidence=[pin(p) for p in ('campaign-code/theory364/review/runtime/static-runtime-receipt-v1.json',
                             'campaign-code/theory364/review/runtime/root-qualification-review-v1.json',
                             'campaign-code/theory364/review/runtime/external-index-receipt-v1.json',
                             'campaign-code/theory364/review/continuity/prepared-conservation-receipt-v2.json',
                             'campaign-code/theory364/search-prep/freeze_extension.py',
                             'campaign-code/theory364/review/runtime/preactivation_review_v1.py')])
    with (OWN / 'preactivation-review-v1.json').open('x') as stream:
        stream.write(json.dumps(output, sort_keys=True, indent=2)+'\n')
    print(json.dumps(dict(status=output['status'], exact_staged_pins=len(refs), retained3_pins=len(expected3))))


if __name__ == '__main__':
    main()
