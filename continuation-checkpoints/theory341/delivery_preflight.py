"""Read-only delivery checks plus an explicitly incomplete preflight receipt.

Checks stored executed evidence; does not replay past mathematical work, run
global retrieval, write Git, waive current validation or complete the goal.
"""
import gzip
import json
import subprocess
from hashlib import sha256

from theory257_adjudication import ROOT, file_sha, install, json_data


DEST = 'continuation-checkpoints/theory341/'


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return dict(path=path, sha256=file_sha(ROOT / path))


def verify_pin(item):
    assert file_sha(ROOT / item['path']) == item['sha256'], item['path']


def git_bytes(commit, path):
    return subprocess.check_output(['git', 'show', commit + ':' + path], cwd=ROOT)


def main():
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    assert head == '4dd907df7a0533499fe0494b37d23b3ef08f810a'
    rows = []
    first_work = 40931
    for number in range(336, 342):
        tag = f'theory{number}'
        baseline, spec, publication = (read(tag + suffix) for suffix in
                                      ('-baseline.json', '-publication-spec.json', '-publication.json'))
        assert baseline['automatic_promotions'] == spec['automatic_promotions'] == publication['automatic_promotions'] == 0
        for item in baseline['pins']:
            verify_pin(item)
        assert publication['parent'] == baseline['data']
        assert spec['first_work'] == first_work and len(spec['works']) == publication['work_addresses'] == 16
        works = []
        for work in range(first_work, first_work + 16):
            works.extend((pin(f'work-{work}.md'), pin(f'evidence/Theory{number}-work-{work}-v1.json')))
        first_work += 16
        manifest = read(publication['current']['atlas'])
        assert manifest['parent_manifest'] == publication['parent']['atlas']
        assert file_sha(ROOT / manifest['parent_manifest']) == manifest['parent_manifest_sha256']
        for collection, delta in manifest['deltas'].items():
            assert file_sha(ROOT / delta['path']) == delta['file_sha256']
            count = sum(1 for line in (ROOT / delta['path']).read_text().splitlines() if line.strip())
            assert count == delta['record_count'] == publication['new_counts'][collection]
            assert manifest['collections'][collection]['target_length'] == publication['global_counts'][collection]
        halo = read(tag + '-conditioned-halo.json')
        assert halo['all_fifteen_hard_gates_remain_open'] is True and halo['automatic_promotions'] == 0
        assert len(halo['clients']) == 4
        assert sum(len(client['obligations']) for client in halo['clients']) == 15
        assert all(obligation['status'] == 'open' for client in halo['clients'] for obligation in client['obligations'])
        verify_pin(halo['blind'])
        policy = read(tag + '-policy.json')
        assert policy['automatic_promotions'] == 0 and policy['training_enabled'] is False
        assert policy['RL_enabled'] is False and policy['weights_written'] is False
        assert policy['companions_grouped_not_independent'] is True
        verify_pin(policy['trajectories'])
        row = dict(theory=number, baseline=pin(tag + '-baseline.json'),
          publication=pin(tag + '-publication.json'), work_and_evidence_pins=works,
          grammar_added=publication['grammar_added'], coordinates_added=publication['coordinates_added'],
          constructors=len(spec['components']), halo=pin(tag + '-conditioned-halo.json'),
          trajectory=pin(tag + '-policy.json'), successor=pin(tag + '-successor-seed.md'),
          authority='stored scoped evidence and guards; no new proof or global gate discharge')
        if number < 341:
            closure, summary = read(tag + '-closure.json'), read(tag + '-validation.json')
            assert closure['bounded_requested_scope_complete'] is True
            assert summary['status'] == 'passed' and summary['automatic_promotions'] == 0
            for key in ('baseline', 'validation', 'synthesis', 'successor', 'main_review'):
                verify_pin(closure[key])
            assert git_bytes(closure['validated_commit'], tag + '-validation.json') == (ROOT / (tag + '-validation.json')).read_bytes()
            capture = summary['full_capture']
            verify_pin(capture)
            raw = gzip.decompress((ROOT / capture['path']).read_bytes())
            assert len(raw) == capture['uncompressed_bytes'] and sha256(raw).hexdigest() == capture['uncompressed_sha256']
            full = json.loads(raw)
            for key in ('status', 'Python_tests', 'formal_kernels', 'actual_CLI_recipes', 'source_pins', 'automatic_promotions'):
                assert summary[key] == full[key]
            assert all(run['exit_code'] == 0 and run['output'].rstrip().endswith('OK') for run in full['tests'])
            assert sum(run['observed_tests'] for run in full['tests']) == full['Python_tests']
            assert full['formal_run']['exit_code'] == 0 and 'sorryAx' not in full['formal_run']['output']
            assert len(full['CLI']) == full['actual_CLI_recipes']
            config = read(tag + '-current-config.json')
            for run in full['CLI']:
                assert run['exit_code'] == 0
                response = run['response']
                assert response['data'] == config['data'] and response['backend'] == config['backend']
                assert response['automatic_promotions'] == 0 and response['atlas_mutated'] is False
            content = read(tag + '-content-audit.json')
            assert content['status'] == 'passed' and content['automatic_promotions'] == 0
            verify_pin(content['executed_validation'])
            row.update(closed=True, closure=pin(tag + '-closure.json'),
              validated_commit=closure['validated_commit'], validation=pin(tag + '-validation.json'),
              content_audit=pin(tag + '-content-audit.json'), full_capture=capture,
              executed_inventory=dict(Python_tests=full['Python_tests'],
                Lean_kernels=len(full['formal_kernels']), CLI_recipes=full['actual_CLI_recipes']))
            del raw, full
        else:
            missing = [tag + suffix for suffix in ('-validation.json', '-content-audit.json', '-closure.json')
                       if not (ROOT / (tag + suffix)).is_file()]
            assert len(missing) == 3
            assert read('search-current.json') == read(tag + '-current-config.json')
            assert (ROOT / 'search-manual.md').read_bytes() == (ROOT / (tag + '-search-manual-snapshot.md')).read_bytes()
            row.update(closed=False, missing_required_receipts=missing,
                       current_routing_consistent=True, partial_checks=pin(DEST + 'checkpoint-receipt.json'))
        rows.append(row)
    result = dict(schema='SixCampaignDeliveryPreflight-v1', head=head,
      status='five closed; sixth full validation, committed closure and final delivery incomplete',
      goal_complete=False, campaigns=rows, closed_campaigns=5,
      prepared_publication_inventory=dict(works=96, constructors=sum(r['constructors'] for r in rows),
        grammar_declarations=sum(r['grammar_added'] for r in rows),
        coordinates=sum(r['coordinates_added'] for r in rows)),
      independent_theorem_count_not_claimed=True, standing_hard_gates_open=15,
      automatic_promotions=0, checker=pin(DEST + 'delivery_preflight.py'),
      remaining=['Theory341 unchanged full validation and content audit',
                 'Theory341 validated publication commit', 'Theory341 closure receipt and commit',
                 'six-campaign final delivery audit, finalized synthesis and commit'],
      nonclaims=['No full Theory341 validation or six-campaign completion',
                 'No new mathematical proof from stored-output inspection',
                 'No measured learned search gain or automatic promotion'])
    install(DEST + 'delivery-preflight.json', json_data(result))
    print(json.dumps({key: result[key] for key in ('status', 'closed_campaigns',
                     'prepared_publication_inventory', 'goal_complete', 'automatic_promotions')}))


if __name__ == '__main__':
    main()
