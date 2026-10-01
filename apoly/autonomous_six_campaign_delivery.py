"""Final six-campaign delivery audit, not a proof-promotion mechanism.

Inspects actual committed closures and executed lossless evidence. No replay
of old mathematics, source mirroring, search mutation or model training.
"""
import argparse
import gzip
import json
import re
import subprocess
from hashlib import sha256

from theory257_adjudication import ROOT, file_sha, install, json_data


RECEIPT = 'autonomous-six-campaigns-delivery.json'
SOURCE_AUDITS = {n: f'theory{n}-evidence-source-audit' +
                 ('.json' if n < 339 else '-v2.json' if n == 339 else '-v3.json')
                 for n in range(336, 342)}
CLIENTS = {'classical-hodge', 'categorical-kahler', 'discrete-lie', 'condensed-perfectoid'}
PROSPECTIVE_FREEZES = {337: 'bb0a34fcb', 338: '67ddc9b8d', 339: '96fd22705',
                      340: '69d4a6e45', 341: '09ab15092'}
EVOLVING_SHARED_SNAPSHOTS = {'search-current.json', 'search-manual.md',
                             'global-relation-complex-roadmap.md'}
LATE_ROADMAP = dict(theory=338, path='global-relation-complex-roadmap.md',
    expected_sha256='dfd8155c291d2e67a9fa6f311b7a03fcceb01f1bf315b206274ae347e2192f29',
    publication_sha256='e4fc5532c67fe34b89a32054e893a4173ebff5c8ce9e781a78d47c3cb65610e5',
    matching_commit='0bf3b5e4c062cf6dea2a504aee0be67dadee5f11')
LATE_CLI_COMMIT = 'e1264655d5101306ff0989996aa358b5b85b6a3a'
LATE_CLI_CASES = (
    'overlap-closed11-compatibility', 'overlap-global-hostile',
    'overlap-graded-projection', 'overlap-secondary-tower', 'overlap-zero-budget',
    'pole-all-orders', 'pole-global-hostile', 'pole-mellin-continuation',
    'pole-top-only-hostile', 'pole-zero-budget',
    'uniform-any-parameter', 'uniform-discrete-control', 'uniform-global-hostile',
    'uniform-shear-action', 'uniform-zero-budget')
LATE_CLI_PATHS = {f'search-examples/t339-{case}-{part}.json'
                  for case in LATE_CLI_CASES for part in ('goal', 'inputs', 'request')}


def need(condition, message):
    if not condition:
        raise ValueError(message)


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    return dict(path=path, sha256=file_sha(ROOT / path))


def verify_pin(item):
    need(file_sha(ROOT / item['path']) == item['sha256'], 'changed pin ' + item['path'])


def git_bytes(commit, path, optional=False):
    run = subprocess.run(['git', 'show', commit + ':' + path], cwd=ROOT, capture_output=True)
    if optional and run.returncode:
        return None
    need(run.returncode == 0, 'missing committed artifact ' + commit + ':' + path)
    return run.stdout


def ancestor(left, right):
    need(subprocess.run(['git', 'merge-base', '--is-ancestor', left, right], cwd=ROOT).returncode == 0,
         'broken commit ancestry ' + left + ' -> ' + right)


def audit():
    head = subprocess.check_output(['git', 'rev-parse', 'HEAD'], cwd=ROOT, text=True).strip()
    rows, first_work, previous = [], 40931, None
    for n in range(336, 342):
        tag = f'theory{n}'
        baseline, spec, publication, closure = (read(tag + suffix) for suffix in
          ('-baseline.json', '-publication-spec.json', '-publication.json', '-closure.json'))
        need(closure['bounded_requested_scope_complete'] is True, 'unclosed scope ' + tag)
        need(closure['automatic_promotions'] == 0 and closure['standing_hard_gates_open'] == 15,
             'closure authority ' + tag)
        validated = closure['validated_commit']
        need(publication['parent'] == baseline['data'], 'baseline publication data ' + tag)
        ancestor(baseline['commit'], validated)
        ancestor(validated, head)
        need(git_bytes(head, tag + '-closure.json') == (ROOT / (tag + '-closure.json')).read_bytes(),
             'closure not committed ' + tag)
        for key in ('baseline', 'validation', 'synthesis', 'successor', 'main_review'):
            verify_pin(closure[key])
        if previous:
            need(publication['parent'] == previous['publication']['current'], 'publication chain ' + tag)
            ancestor(previous['validated'], baseline['commit'])
            need(git_bytes(baseline['commit'], f'theory{n-1}-closure.json') ==
                 (ROOT / f'theory{n-1}-closure.json').read_bytes(), 'predecessor closure at baseline ' + tag)
        pin_classes = []
        for item in baseline['pins']:
            verify_pin(item)
            inherited = git_bytes(baseline['commit'], item['path'], optional=True)
            classification = dict(provenance_class='inherited-at-baseline')
            if inherited is None:
                need(n in PROSPECTIVE_FREEZES and item['path'] == tag + '-scope-plan.json',
                     'undeclared missing inherited pin ' + item['path'])
                freeze = subprocess.check_output(['git', 'rev-parse', PROSPECTIVE_FREEZES[n]], cwd=ROOT, text=True).strip()
                ancestor(baseline['commit'], freeze); ancestor(freeze, validated)
                need(sha256(git_bytes(freeze, item['path'])).hexdigest() == item['sha256'],
                     'prospective freeze bytes ' + item['path'])
                classification = dict(provenance_class='declared prospective scope-plan; not inherited', freeze_commit=freeze)
            else:
                need(sha256(inherited).hexdigest() == item['sha256'], 'changed inherited baseline pin ' + item['path'])
            need(sha256(git_bytes(validated, item['path'])).hexdigest() == item['sha256'],
                 'baseline/prospective pin absent at validation ' + item['path'])
            pin_classes.append(dict(**item, **classification))
        validation = read(tag + '-validation.json')
        need(validation['status'] == 'passed' and validation['automatic_promotions'] == 0, 'validation ' + tag)
        need(git_bytes(validated, tag + '-validation.json') == (ROOT / (tag + '-validation.json')).read_bytes(),
             'uncommitted validation ' + tag)
        capture = validation['full_capture']; verify_pin(capture)
        raw = gzip.decompress((ROOT / capture['path']).read_bytes())
        need(len(raw) == capture['uncompressed_bytes'] and sha256(raw).hexdigest() == capture['uncompressed_sha256'],
             'lossless capture ' + tag)
        full = json.loads(raw)
        for key in ('status', 'Python_tests', 'formal_kernels', 'actual_CLI_recipes', 'source_pins', 'automatic_promotions'):
            need(validation[key] == full[key], 'capture inventory ' + tag + ':' + key)
        need(all(run['exit_code'] == 0 and run['output'].rstrip().endswith('OK') for run in full['tests']),
             'actual Python results ' + tag)
        need(sum(run['observed_tests'] for run in full['tests']) == validation['Python_tests'], 'test inventory ' + tag)
        need(full['formal_run']['exit_code'] == 0 and 'sorryAx' not in full['formal_run']['output'], 'actual Lean ' + tag)
        formal_source = git_bytes(validated, f'env-lean/EnvLean/Theory{n}Core.lean').decode()
        need(re.findall(r'^theorem\s+(\w+)', formal_source, re.MULTILINE) == validation['formal_kernels'],
             'Lean declaration inventory ' + tag)
        need(not re.search(r'\bsorry\b|Prop\s*:=\s*True', formal_source), 'formal shadow authority ' + tag)
        config = read(tag + '-current-config.json')
        need(len(full['CLI']) == validation['actual_CLI_recipes'], 'CLI inventory ' + tag)
        for run in full['CLI']:
            response = run['response']
            need(run['exit_code'] == 0 and response['data'] == config['data'] and response['backend'] == config['backend'],
                 'CLI routing ' + tag + ':' + run['name'])
            need(response['automatic_promotions'] == 0 and response['atlas_mutated'] is False, 'CLI authority ' + tag)
        source_commit_exceptions = []
        for item in validation['source_pins']:
            committed = git_bytes(validated, item['path'], optional=True)
            committed_hash = None if committed is None else sha256(committed).hexdigest()
            if committed_hash != item['sha256']:
                if n == 339 and item['path'] in LATE_CLI_PATHS:
                    need(committed is None, 'late CLI fixture had different published bytes')
                    ancestor(validated, LATE_CLI_COMMIT)
                    ancestor(LATE_CLI_COMMIT, read('theory340-baseline.json')['commit'])
                    need(sha256(git_bytes(LATE_CLI_COMMIT, item['path'])).hexdigest() == item['sha256'],
                         'unrecovered validated CLI fixture ' + item['path'])
                    source_commit_exceptions.append(dict(theory=339, **item,
                      publication_sha256=None, matching_commit=LATE_CLI_COMMIT,
                      validated_commit=validated,
                      disposition='validated CLI fixture absent at publication; exact bytes committed at campaign closure',
                      authority='lossless executed validation and exact recovered bytes; no mathematical replay or historical rewrite'))
                else:
                    need(n == LATE_ROADMAP['theory'] and item['path'] == LATE_ROADMAP['path'] and
                     item['sha256'] == LATE_ROADMAP['expected_sha256'] and
                     committed_hash == LATE_ROADMAP['publication_sha256'],
                     'unexplained historically committed validated input ' + tag + ':' + item['path'])
                    late = LATE_ROADMAP['matching_commit']
                    ancestor(validated, late); ancestor(late, read('theory339-baseline.json')['commit'])
                    need(sha256(git_bytes(late, item['path'])).hexdigest() == item['sha256'], 'unrecovered validated roadmap')
                    need(subprocess.check_output(['git', 'diff-tree', '--no-commit-id', '--name-only', '-r', late],
                     cwd=ROOT, text=True).splitlines() == [item['path']], 'late phase changed other inputs')
                    source_commit_exceptions.append(dict(**LATE_ROADMAP, validated_commit=validated,
                  disposition='validated worktree roadmap committed in later routing phase; not present in declared publication commit',
                  authority='exact recovered bytes and commit provenance; no mathematical replay or rewritten historical evidence'))
            if item['path'] not in EVOLVING_SHARED_SNAPSHOTS:
                verify_pin(item)
        if n == 339:
            need({item['path'] for item in source_commit_exceptions} == LATE_CLI_PATHS,
                 'named late CLI fixture inventory')
            changed = set(subprocess.check_output(['git', 'diff-tree', '--no-commit-id', '--name-only', '-r',
                                                   LATE_CLI_COMMIT], cwd=ROOT, text=True).splitlines())
            need(changed == LATE_CLI_PATHS | {'autonomous-six-campaigns.md', 'theory339-closure.json',
                                             'theory339-closure.md'}, 'late CLI phase changed other inputs')
        content = read(tag + '-content-audit.json')
        need(content['status'] == 'passed' and content['automatic_promotions'] == 0, 'content audit ' + tag)
        verify_pin(content['executed_validation'])
        need(git_bytes(validated, tag + '-content-audit.json') == (ROOT / (tag + '-content-audit.json')).read_bytes(),
             'content audit not in publication commit ' + tag)
        need(spec['first_work'] == first_work and len(spec['works']) == publication['work_addresses'] == 16,
             'consecutive work scope ' + tag)
        need(closure['work_range'] == [first_work, first_work + 15], 'closure work boundary ' + tag)
        work_pins = []
        for work in range(first_work, first_work + 16):
            for path in (f'work-{work}.md', f'evidence/Theory{n}-work-{work}-v1.json'):
                need(git_bytes(validated, path) == (ROOT / path).read_bytes(), 'uncommitted work evidence ' + path)
                work_pins.append(pin(path))
        first_work += 16
        manifest = read(publication['current']['atlas'])
        need(manifest['parent_manifest'] == publication['parent']['atlas'], 'atlas parent ' + tag)
        need(file_sha(ROOT / manifest['parent_manifest']) == manifest['parent_manifest_sha256'], 'atlas parent pin ' + tag)
        for collection, item in manifest['deltas'].items():
            need(file_sha(ROOT / item['path']) == item['file_sha256'], 'atlas shard ' + tag)
            count = sum(bool(line.strip()) for line in (ROOT / item['path']).read_text().splitlines())
            need(count == item['record_count'] == publication['new_counts'][collection], 'atlas delta ' + tag)
            need(manifest['collections'][collection]['target_length'] == publication['global_counts'][collection], 'atlas size ' + tag)
        grammar = read(publication['current']['grammar'])
        need(grammar['parent_manifest'] == publication['parent']['grammar'], 'grammar parent ' + tag)
        need(file_sha(ROOT / grammar['parent_manifest']) == grammar['parent_manifest_sha256'], 'grammar parent pin ' + tag)
        need(file_sha(ROOT / grammar['delta_path']) == grammar['delta_sha256'], 'grammar delta pin ' + tag)
        declarations = [json.loads(line) for line in (ROOT / grammar['delta_path']).read_text().splitlines() if line.strip()]
        need(len(declarations) == grammar['delta_length'] == publication['grammar_added'], 'grammar additions ' + tag)
        need(grammar['parent_length'] + grammar['delta_length'] == grammar['target_length'] == publication['grammar_total'],
             'grammar size ' + tag)
        coordinates = read(publication['current']['coordinates'])
        verify_pin(coordinates['parent_manifest'])
        need(coordinates['parent_manifest']['path'] == publication['parent']['coordinates'], 'coordinate parent ' + tag)
        need(file_sha(ROOT / coordinates['jsonl']) == coordinates['jsonl_sha256'], 'coordinate shard ' + tag)
        coordinate_rows = [json.loads(line) for line in (ROOT / coordinates['jsonl']).read_text().splitlines() if line.strip()]
        need(coordinate_rows == coordinates['records'] and len(coordinate_rows) == coordinates['new_count'] == publication['coordinates_added'],
             'coordinate additions ' + tag)
        need(coordinates['parent_count'] + coordinates['new_count'] == coordinates['target_count'] == publication['coordinate_total'],
             'coordinate size ' + tag)
        from atlas_delta_adapter import digest_value
        for coordinate in coordinate_rows:
            core = {key: value for key, value in coordinate.items() if key != 'semantic_hash'}
            need(digest_value(core) == coordinate['semantic_hash'] and digest_value(coordinate['values']) == coordinate['raw_value_hash'],
                 'coordinate value/semantic integrity ' + coordinate['id'])
            need(coordinate['automatic_promotions'] == 0, 'coordinate authority ' + coordinate['id'])
        published_paths = [publication['current']['atlas'], publication['current']['grammar'],
                           publication['current']['coordinates'], grammar['delta_path'], coordinates['jsonl']]
        published_paths.extend(item['path'] for item in manifest['deltas'].values())
        for path in published_paths:
            need(git_bytes(validated, path) == (ROOT / path).read_bytes(), 'current committed publication bytes ' + path)
        halo = read(tag + '-conditioned-halo.json')
        need({c['client_id'] for c in halo['clients']} == CLIENTS and len(halo['clients']) == 4, 'four clients ' + tag)
        verify_pin(halo['blind'])
        gate_ids = []
        for client in halo['clients']:
            verify_pin(client['spec_file'])
            need(client['standing_obligation_ASTs_unchanged'] is True, 'changed gate AST ' + tag)
            need(client['standing_residual_after'] == client['residual_before'], 'changed standing residual ' + tag)
            need(all(o['status'] == 'open' for o in client['obligations']), 'unjustified gate discharge ' + tag)
            gate_ids.extend(o['id'] for o in client['obligations'])
        need(len(gate_ids) == len(set(gate_ids)) == 15, 'hard-gate inventory ' + tag)
        corpus = read(tag + '-corpus.json'); verify_pin(corpus['blind_before_conditioning'])
        need(corpus['mirror_modified'] is False and corpus['sources_redownloaded'] is False, 'corpus ownership ' + tag)
        source = read(SOURCE_AUDITS[n])
        need(source['status'] == 'passed' and source['automatic_promotions'] == 0, 'source audit ' + tag)
        for item in source['files_checked']:
            verify_pin(item)
        for item in source['passages_checked']:
            lo, hi = item['lines']
            data = ''.join((ROOT / item['path']).read_text().splitlines(keepends=True)[lo-1:hi]).encode()
            need(sha256(data).hexdigest() == item['sha256'], 'source passage ' + item['path'])
        policy = read(tag + '-policy.json'); verify_pin(policy['trajectories'])
        need(policy['automatic_promotions'] == 0 and policy['origin_group_count'] == 3 and policy['companions_grouped_not_independent'] is True,
             'trajectory grouping ' + tag)
        need(all(policy[k] is False for k in ('training_enabled', 'RL_enabled', 'weights_written')) and
             policy['readiness_gate'] == 'closed' and policy['effective_sample_size'] is None and
             policy['equal_checker_budget_learned_gain'] is None, 'learned authority ' + tag)
        need('not run' in policy['temporal_and_lineage_learned_holdouts'], 'unmeasured holdout boundary ' + tag)
        episodes = [json.loads(line) for line in (ROOT / policy['trajectories']['path']).read_text().splitlines() if line.strip()]
        need(len(episodes) == policy['raw_episodes'], 'trajectory inventory ' + tag)
        rows.append(dict(theory=n, closure=pin(tag + '-closure.json'), validated_commit=validated,
          baseline_pin_classes=pin_classes, publication=pin(tag + '-publication.json'),
          source_commit_exceptions=source_commit_exceptions,
          complete_input_reconstruction_at_declared_validated_commit=not source_commit_exceptions,
          validation=pin(tag + '-validation.json'), content_audit=pin(tag + '-content-audit.json'),
          source_audit=pin(SOURCE_AUDITS[n]), halo=pin(tag + '-conditioned-halo.json'),
          corpus=pin(tag + '-corpus.json'), policy=pin(tag + '-policy.json'),
          synthesis=closure['synthesis'], successor=closure['successor'], work_range=closure['work_range'],
          work_and_evidence=work_pins, capture=capture,
          inventory=dict(Python_tests=validation['Python_tests'], Lean_kernels=len(validation['formal_kernels']),
            CLI_recipes=validation['actual_CLI_recipes'], works=16, constructors=len(spec['components']),
            grammar_declarations=publication['grammar_added'], coordinates=publication['coordinates_added'])))
        previous = dict(publication=publication, validated=validated)
        del raw, full
    need(first_work == 41027, 'final work boundary')
    need(read('search-current.json') == read('theory341-current-config.json'), 'current data drift')
    need((ROOT / 'search-manual.md').read_bytes() == (ROOT / 'theory341-search-manual-snapshot.md').read_bytes(), 'current manual drift')
    from theory341_interfaces import pins
    pins()
    totals = {key: sum(r['inventory'][key] for r in rows) for key in rows[0]['inventory']}
    need(totals == dict(Python_tests=231, Lean_kernels=22, CLI_recipes=122, works=96,
                      constructors=18, grammar_declarations=84, coordinates=41), 'six-campaign totals')
    result = dict(schema='SixAutonomousCampaignDelivery-v1', status='passed',
      requested_campaigns=list(range(336, 342)), campaigns=rows, inventories=totals,
      audited_input_head=head, work_range=[40931, 41026], all_six_closed=True,
      final_synthesis=pin('autonomous-six-campaigns-synthesis.md'), sequence_journal=pin('autonomous-six-campaigns.md'),
      wording_clarifications=pin('autonomous-six-campaigns-final-clarifications.md'),
      checker=pin('apoly/autonomous_six_campaign_delivery.py'), current_configuration=pin('search-current.json'),
      current_manual=pin('search-manual.md'), roadmap=pin('global-relation-complex-roadmap.md'),
      historical_interruption_receipts=[pin('continuation-checkpoints/theory341/checkpoint-receipt.json'),
        pin('continuation-checkpoints/theory341/delivery-preflight.json')],
      standing_hard_gates_open=15, automatic_promotions=0,
      authority='inspected committed scoped proofs and executed evidence; no new theorem or automatic promotion',
      counts_not_independent_theorems_or_samples=True,
      final_delivery_commit_required=True,
      nonclaims=['No global benchmark conjecture solved', 'No automatic or first-origin discovery attribution',
                 'No learned-ranking gain or deep analytic Lean verification',
                 'No conversion of historical partial checks into full validation'])
    roadmap_corrections = [item for row in rows if row['theory'] == 338 for item in row['source_commit_exceptions']]
    fixture_corrections = [item for row in rows if row['theory'] == 339 for item in row['source_commit_exceptions']]
    need(len(roadmap_corrections) == 1 and len(fixture_corrections) == 45, 'named late-publication inventory')
    errata = dict(schema='HistoricalPublicationProvenanceCorrection-v1',
      corrections=roadmap_corrections + [dict(theory=339, matching_commit=LATE_CLI_COMMIT,
        validated_commit=rows[3]['validated_commit'], paths=fixture_corrections,
        disposition='45 validated CLI fixtures first committed at closure, not at declared publication',
        complete_input_reconstruction_at_declared_validated_commit=False)],
      original_validation_and_closure_unchanged=True, automatic_promotions=0,
      mathematical_claims_unchanged=True, checker=result['checker'])
    need(len(errata['corrections']) == 2, 'named grouped publication corrections')
    install('autonomous-six-campaigns-publication-errata.json', json_data(errata))
    result['publication_provenance_correction'] = pin('autonomous-six-campaigns-publication-errata.json')
    install(RECEIPT, json_data(result))
    print(json.dumps(dict(status='passed', all_six_closed=True, inventories=totals,
                         audited_input_head=head, automatic_promotions=0)))


if __name__ == '__main__':
    argparse.ArgumentParser(description=__doc__).parse_args()
    audit()
