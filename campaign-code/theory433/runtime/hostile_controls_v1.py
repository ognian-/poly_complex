"""Small isolated fixtures test guards, not mathematical promotion."""
from pathlib import Path
from hashlib import sha256
import copy
import importlib.util
import json
import tempfile

R = Path(__file__).resolve().parents[3]
D = Path(__file__).resolve().parent
spec = importlib.util.spec_from_file_location('staged433', D / 'reviewed_frontier_qualified_433.py')
M = importlib.util.module_from_spec(spec)
spec.loader.exec_module(M)
controls = []


def put(root, name, value):
    path = root / name
    path.write_text(json.dumps(value, sort_keys=True) + '\n')
    return ref(root, name)


def ref(root, name):
    raw = (root / name).read_bytes()
    return dict(path=name, bytes=len(raw), sha256=sha256(raw).hexdigest())


def fixture(root):
    (root / 'evidence.txt').write_text('evidence initially fixed\n')
    (root / 'operator.py').write_text('# fixture dependency\n')
    evidence = ref(root, 'evidence.txt')
    row = dict(id='fixture-row', parents=['fixture-parent'], statement='historical statement',
               guards=['historical guard'], actual_receiver='historical actual',
               original_receiver='historical original', record_kind='pending-question',
               status='pending', remaining_operand='historical remaining', next_exact_test='historical next',
               evidence=[evidence, evidence], automatic_promotions=0, semantic_executable=False,
               full_parent_closed=False, native_ports=0)
    records = put(root, 'records.json', dict(schema='ReviewedFrontierRecords-v1', records=[row]))
    admission = put(root, 'admission.json', dict(schema='ReviewedFrontierAdmission-v1', adjudicated_by='root',
                    automatic_promotions=0, status='ADMITTED-SCOPED-WITH-GUARDS',
                    decisions=[dict(id=row['id'], record_sha256=sha256(M.canonical(row)).hexdigest())]))
    manifest = put(root, 'manifest.json', dict(schema='ReviewedFrontierManifest-v1', automatic_promotions=0,
                                             libraries=[dict(records=records, admission=admission)]))
    q = dict(record_id=row['id'], historical_record_sha256=sha256(M.canonical(row)).hexdigest(),
             current_statement='current statement', current_guards=['current guard'],
             current_actual_receiver='current actual', current_original_receiver='current original',
             current_remaining_operand='current remaining', current_next_exact_test='current next',
             current_local_status='completed-local-test',
             completed_local_bindings=[dict(commitment_id='fixture-parent', facet_id=row['id'])],
             native_execution=False, automatic_promotions=0, evidence=[evidence])
    qref = put(root, 'qualifications.json', dict(schema='ReviewedRecordReceiverQualifications-v1',
               adjudicated_by='root', root_adjudicated=True, automatic_promotions=0, qualifications=[q]))
    return dict(reviewed_frontier=dict(automatic_promotions=0, native_execution=False,
                entrypoint='apoly/reviewed_frontier_qualified_433.py', manifest=manifest,
                operator_dependencies=[ref(root, 'operator.py')], current_receiver_qualifications=qref,
                required_qualification_record_ids=[row['id']])), row


def reject(name, action, owner=None):
    try:
        action()
    except (ValueError, TypeError, KeyError, OSError) as error:
        controls.append(dict(name=name, rejected=True, reason=str(error),
                             owner_poisoned=owner.poisoned if owner is not None else None))
    else:
        raise AssertionError(name + ' unexpectedly passed')


with tempfile.TemporaryDirectory(prefix='runtime-fixtures-', dir=D) as tmp:
    root = Path(tmp)
    config, original = fixture(root)
    owner = M.QualifiedReviewedFrontier(config, root=root)
    view = owner.get('fixture-row')['record']
    assert view == owner.query('fixture-row', 1)['matches'][0]['record']
    assert owner.get('fixture-parent')['found'] is False
    assert owner.get('unknown-record')['record'] is None
    assert view['actual_receiver'] == 'current actual'
    assert view['historical_actual_receiver'] == 'historical actual'
    assert view['original_receiver'] == 'current original'
    assert view['historical_original_receiver'] == 'historical original'
    assert view['historical_statement'] == original['statement']
    assert view['historical_guards'] == original['guards']
    assert view['status'] == 'completed-local-test'
    assert view['broader_original_parents_pending'] is True
    assert owner.query('unmatchedtoken', 1)['matches'] == []
    assert owner.query('fixture-parent', 1)['matches'][0]['exact_address'] is True
    controls.append(dict(name='current-historical-projection-and-parent-exact-address', passed=True))
    for name, action in [
        ('empty-question', lambda: owner.query('', 1)),
        ('question-over-cap', lambda: owner.query('x' * 4097, 1)),
        ('boolean-limit', lambda: owner.query('fixture-row', True)),
        ('limit-over-cap', lambda: owner.query('fixture-row', 17)),
    ]:
        reject(name, action)
    reject('empty-identifier', lambda: owner.get(''))
    reject('nonstring-identifier', lambda: owner.get(True))
    reject('over-cap-identifier', lambda: owner.get('x' * 4097))
    owner.close()
    reject('closed-owner', lambda: owner.get('fixture-row'))

    for name in ('evidence.txt', 'operator.py', 'qualifications.json', 'records.json', 'admission.json', 'manifest.json'):
        config, _ = fixture(root)
        owner = M.QualifiedReviewedFrontier(config, root=root)
        path = root / name
        before = path.read_bytes()
        path.write_bytes(before + b' ')
        reject('changed-' + name, lambda: owner.get('fixture-row'), owner)
        assert owner.poisoned
        path.write_bytes(before)
        reject('restored-after-poison-' + name, lambda: owner.get('fixture-row'), owner)

    config, _ = fixture(root)
    qdoc = json.loads((root / 'qualifications.json').read_text())
    qdoc['qualifications'][0]['current_actual_receiver'] = 'explicit replacement receiver'
    qdoc['qualifications'][0]['current_statement'] = 'explicit replacement statement'
    config['reviewed_frontier']['current_receiver_qualifications'] = put(root, 'qualifications.json', qdoc)
    owner = M.QualifiedReviewedFrontier(config, root=root)
    view = owner.query('fixture-row')['matches'][0]['record']
    assert view['actual_receiver'] == 'explicit replacement receiver'
    assert view['statement'] == 'explicit replacement statement'
    assert view['historical_actual_receiver'] == 'historical actual'
    owner.close()
    controls.append(dict(name='new-valid-qualified-owner-reflects-explicit-replacement', passed=True,
                         fixture_only_not_actual_root_admission=True))

    for attack in ('records', 'qualifications', 'pins', 'callable'):
        config, _ = fixture(root)
        owner = M.QualifiedReviewedFrontier(config, root=root)
        old_view = M.QualifiedReviewedFrontier.current_view
        if attack == 'records':
            owner._records[0]['statement'] = 'mutated'
        elif attack == 'qualifications':
            owner._qualifications['fixture-row']['current_statement'] = 'mutated'
        elif attack == 'pins':
            owner._pins.clear()
        else:
            M.QualifiedReviewedFrontier.current_view = lambda self, row: row
        try:
            reject('in-memory-' + attack, lambda: owner.get('fixture-row'), owner)
            assert owner.poisoned
        finally:
            M.QualifiedReviewedFrontier.current_view = old_view

    config, row = fixture(root)
    altered = copy.deepcopy(row)
    altered['evidence'].append(dict(row['evidence'][0], sha256='0' * 64))
    records = put(root, 'records.json', dict(schema='ReviewedFrontierRecords-v1', records=[altered]))
    admission = put(root, 'admission.json', dict(schema='ReviewedFrontierAdmission-v1', adjudicated_by='root',
                    automatic_promotions=0, status='ADMITTED-SCOPED-WITH-GUARDS',
                    decisions=[dict(id=altered['id'], record_sha256=sha256(M.canonical(altered)).hexdigest())]))
    config['reviewed_frontier']['manifest'] = put(root, 'manifest.json', dict(schema='ReviewedFrontierManifest-v1',
                  automatic_promotions=0, libraries=[dict(records=records, admission=admission)]))
    reject('same-path-conflicting-pin', lambda: M.QualifiedReviewedFrontier(config, root=root))

    config, _ = fixture(root)
    actual_read = M.checked_read
    observed = []
    def mutating_read(directory, evidence):
        raw = actual_read(directory, evidence)
        if evidence['path'] == 'evidence.txt' and not observed:
            observed.append(True)
            (root / 'evidence.txt').write_bytes(raw + b'changed during construction')
        return raw
    M.checked_read = mutating_read
    try:
        reject('persistent-change-during-constructor', lambda: M.QualifiedReviewedFrontier(config, root=root))
    finally:
        M.checked_read = actual_read

    config, _ = fixture(root)
    for name, literal in [('absolute', str(root / 'evidence.txt')),
                          ('escape', '../question-proposal-freeze-v1.json')]:
        reject('path-' + name, lambda literal=literal: M.checked_read(root, dict(path=literal, bytes=0, sha256='0' * 64)))
    outside = root.parent / 'question-proposal-freeze-v1.json'
    (root / 'escape-link').symlink_to(outside)
    reject('symlink-escape', lambda: M.checked_read(root, dict(path='escape-link', bytes=outside.stat().st_size,
                sha256=sha256(outside.read_bytes()).hexdigest())))
    (root / 'inside-link').symlink_to(root / 'evidence.txt')
    assert M.checked_read(root, dict(ref(root, 'evidence.txt'), path='inside-link')) == (root / 'evidence.txt').read_bytes()
    controls.append(dict(name='contained-symlink-resolves', passed=True))

result = dict(schema='Theory433RuntimeHostileControls-v1', status='PASS', controls=controls,
              count=len(controls), limitations=['No atomic snapshot or restored A-B-A mutation guarantee; unchanged inherited boundary.',
                'Synthetic fixtures test software guards and supply no mathematical evidence or independent research families.'],
              automatic_promotions=0, root_adjudicated=False)
(D / 'hostile-controls-v1.json').write_text(json.dumps(result, indent=2) + '\n')
print(json.dumps(dict(status='PASS', controls=len(controls))))
