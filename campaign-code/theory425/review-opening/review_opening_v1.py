"""Independent bounded ADMIN review; only this directory may receive writes.

Actual-input prepare uses TWO in-memory fixture documents, a synthetic admission
and synthetic review. They are never authorization and never installed. All
mathematical/predecessor/ledger data and all checkers remain actual and pinned.
"""
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
from tempfile import TemporaryDirectory
from unittest.mock import patch
import importlib.util
import json
import os
import sys
import time
import traceback

sys.dont_write_bytecode = True
HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[2]
OWNED = str(HERE.relative_to(ROOT)) + '/'
ENGINEER = 'campaign-code/theory425/opening-engineering/'
BASELINE = '34321fbae9f68d615ee8d5b54e7eccd189ba6a63'
EXPECTED = {
 'opening_adapter_v1.py': '84291a694a18749db09df4854c536dbb245f273aa5a95861f7a9b1f6b19fbab5',
 'materialize_tests_v1.py': 'c75100285840e1033b425a64d1edc153724711fbe77bd56f8c08abf8ba1ef691',
 'dependency-pins-v1.json': '7ee8e765026dec47043bd495b37b5f91c663309fe8f4aa0803fc8984e0f0340b'}
controls = []
blocked_writes = []
phase_seconds = {}


def audit(event, args):
    if event == 'open' and isinstance(args[0], (str, bytes, os.PathLike)):
        mode, flags = args[1:3]
        writing = (isinstance(mode, str) and any(c in mode for c in 'wax+')) or (isinstance(flags, int) and flags & (os.O_WRONLY | os.O_RDWR | os.O_CREAT | os.O_TRUNC | os.O_APPEND))
        if writing and Path(args[0]).resolve() != Path(os.devnull) and not Path(args[0]).resolve().is_relative_to(HERE):
            blocked_writes.append(str(args[0]))
            raise AssertionError('Independent review forbids outside-owned write: ' + str(args[0]))


sys.addaudithook(audit)


def pin(path, raw=None):
    raw = (ROOT / path).read_bytes() if raw is None else raw
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())


def load(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    mod = importlib.util.module_from_spec(spec)
    sys.modules[name] = mod
    spec.loader.exec_module(mod)
    return mod


def passed(name, **data):
    controls.append(dict(control=name, status='PASS', **data))
    print(name + ': PASS', flush=True)


def rejects(name, fn, message):
    try:
        fn()
    except (ValueError, AssertionError, KeyError) as error:
        assert message in str(error), (name, str(error), message)
        passed(name, rejection=str(error))
    else:
        raise AssertionError(name + ': unexpectedly accepted')


def main():
    frozen = {key: pin(ENGINEER + key) for key in EXPECTED}
    assert all(frozen[k]['sha256'] == v for k, v in EXPECTED.items())
    A = load('independent_theory425_opening', ENGINEER + 'opening_adapter_v1.py')
    M = load('independent_theory425_materializer', ENGINEER + 'materialize_tests_v1.py')
    inputs_ref = pin('campaign-code/theory425/root/opening-inputs-v1.json')
    assert inputs_ref['sha256'] == 'd21096ae9f2ad3831ba9c730dc8bd8fb1ac7ffe366e75431abea798426942d7b'
    inputs = json.loads((ROOT / inputs_ref['path']).read_bytes())
    watchpaths = [A.T.LEGACY, A.T.ALIAS, inputs['manifest_pin']['path'],
                  'research-frontier-current.json', 'search-current.json', 'search-manual.md']
    before = {path: dict(pin=pin(path), metadata=A.T.metadata(ROOT / path)) for path in watchpaths}
    assert before[A.T.LEGACY]['pin']['bytes'] == 99934546
    assert before[A.T.LEGACY]['pin']['sha256'] == '1ab14dbb2a106f8eece427e35242680722aa476c666f87db542027995c1384c9'
    passed('frozen-implementation-dependencies-materializer-and-root-inputs')

    # Only the circular admission/review records are synthetic. Their exact
    # bytes are returned by the same pin checks; all other reads are untouched.
    review = dict(status='PASS-ADVISORY', root_adjudicated=False, automatic_promotions=0,
        synthetic_fixture_only=True, implementation=frozen['opening_adapter_v1.py'],
        dependency_pins=frozen['dependency-pins-v1.json'], materializer=frozen['materialize_tests_v1.py'])
    virtual = {}
    def virtual_doc(name, value):
        path = OWNED + 'SYNTHETIC-IN-MEMORY-ONLY-' + name + '.json'
        raw = A.canonical(value)
        virtual[path] = raw
        return pin(path, raw)
    review_ref = virtual_doc('review', review)
    admission = dict(schema='Theory425OpeningAdapterAdmission-v1', campaign=425,
        root_adjudicated=True, adjudicated_by='root', authorize_opening=True,
        automatic_promotions=0, repository_commit=BASELINE, inputs=inputs_ref,
        synthetic_fixture_only=True, independent_review=review_ref,
        implementation=frozen['opening_adapter_v1.py'], dependency_pins=frozen['dependency-pins-v1.json'],
        materializer=frozen['materialize_tests_v1.py'])
    admission_ref = virtual_doc('admission', admission)
    RealInputs = A.Inputs
    class FixtureAdmissionInputs(RealInputs):
        def raw(self, ref):
            if ref['path'] in virtual:
                raw = virtual[ref['path']]
                assert pin(ref['path'], raw) == ref
                return raw
            return super().raw(ref)

    print('Actual-input full read-only prepare begins; admission boundary synthetic only', flush=True)
    def timed(name, fn):
        def call(*args, **kwargs):
            print(name + ': begins', flush=True)
            started = time.monotonic()
            result = fn(*args, **kwargs)
            phase_seconds[name] = round(time.monotonic() - started, 3)
            print(name + ': PASS in ' + str(phase_seconds[name]) + ' seconds', flush=True)
            return result
        return call
    with patch.object(A, 'Inputs', FixtureAdmissionInputs), patch.object(A.L.CampaignLedger, 'install_staged', side_effect=AssertionError('No actual install allowed')), patch.object(A, 'predecessor_guards', timed('actual-predecessor-guards', A.predecessor_guards)), patch.object(A.C, 'build_candidate', timed('actual-candidate-build', A.C.build_candidate)), patch.object(A, 'canonical_overlay_check', timed('actual-canonical-overlay', A.canonical_overlay_check)):
        preview, artifacts, ledger, store = A.prepare(inputs_ref, admission_ref)
    assert preview['status'] == 'PASS-READY-FOR-ROOT-APPLY'
    assert preview['actual_opening'] is False and preview['global_writes'] == 0
    assert preview['canonical_validation']['status'] == 'PASS'
    assert preview['canonical_validation']['mode'] == 'exact-planned-overlay-before-install'
    assert all(not (ROOT / path).exists() for path in artifacts)
    assert all(len(raw) < 100000000 for raw in artifacts.values())
    passed('actual-input-readonly-prepare-and-canonical-staged-validation', synthetic_admission_only=True,
           evidence_artifacts=len(artifacts), largest_evidence_bytes=max(map(len, artifacts.values())))
    candidate = preview['candidate']
    counts = candidate['inventory']['counts']
    assert counts == A.C.EXPECTED_CURRENT424
    passed('actual-complete-inventory', counts=counts)
    guard = json.loads(artifacts[A.OUT + 'opening/predecessor-validation-v1.json'])
    passed('actual-semantic-sourcegrowth-qualifiedcoverage-service-native-guards', receipt=guard)

    view = candidate['execution_view']
    portfolio_ref = view['inherited_portfolio']
    portfolio = store.checked(portfolio_ref)
    original = portfolio['tests']
    materialized = M.materialize_tests(view, store)
    assert len(materialized) == 89
    for index, (test, orig) in enumerate(zip(materialized, original)):
        expected = dict(orig, source=dict(manifest=portfolio_ref, json_pointer='/tests/' + str(index), full_record_preserved=True))
        assert test == expected and set(test) == set(orig) | {'source'}
    passed('all89-full-original-test-fields-order-and-exact-source-pointer')
    class OverlayStore:
        def checked(self, ref):
            if ref['path'] in artifacts:
                assert pin(ref['path'], artifacts[ref['path']]) == ref
                return json.loads(artifacts[ref['path']])
            return store.checked(ref)
        def finish(self): store.finish()
    role_counts = {}
    for role, ordinals in inputs['role_test_ordinals'].items():
        roleview = json.loads(artifacts[A.OUT + 'opening/role-' + role + '-v1.json'])
        selected = M.materialize_role(roleview, OverlayStore())
        assert selected == [materialized[n - 1] for n in ordinals]
        role_counts[role] = len(selected)
    assert role_counts == A.ROLE_COUNTS
    passed('six-roles-full-payload-equality', counts=role_counts)

    # These two exact actual-payload overlays reproduce old candidate limits.
    # They are memory overlays after physical verification, never admitted files.
    class PortfolioOverlay:
        root = ROOT
        def __init__(self, changed): self.changed = changed
        def checked(self, ref): return self.changed if ref == portfolio_ref else store.checked(ref)
        def semantic(self, ref): return store.semantic(ref)
    for kind in ('source-current-result-substitution', 'dropped-literal-obligation'):
        changed = dict(portfolio, tests=list(original))
        index = next(i for i, t in enumerate(original) if t['source_specific_consumer_followups'] and t['complete_literal_binding_obligations'])
        changed['tests'][index] = deepcopy(original[index])
        test = changed['tests'][index]
        if kind.startswith('source'):
            result = test['source_specific_consumer_followups'][0]['current_result']
            result['json_pointer'] = '/rows/' + str((int(result['json_pointer'].rsplit('/', 1)[1]) + 1) % counts['source_consumer_pairs'])
            message = 'Source current_result projection differs'
        else:
            test['complete_literal_binding_obligations'].pop()
            message = 'Literal obligation projection differs'
        inherited = A.C.derive_inventory(PortfolioOverlay(changed), inputs['refs'], inputs['role_test_ordinals'])
        assert inherited['counts'] == counts
        passed('old-candidate-accepts-synthetic-post-pin-' + kind, authority='bounded-negative-control')
        rejects('new-projection-rejects-' + kind, lambda: A.exact_source_projection(changed, store), message)

    # Tiny physical fixtures test re-pinning rather than stale-digest rejection.
    # Only the committed-byte reader is substituted with this synthetic baseline.
    fixture_paths = {
      'roles': inputs['refs']['root_input_versions']['path'],
      'scope': inputs['refs']['complete_successor_scope']['path'],
      'portfolio-source-substitution': portfolio_ref['path'],
      'source-payload': portfolio['source_consumer_probes']['path'],
      'literal-payload': 'campaign-code/theory424/review-continuity/literal-routing-fixture.json'}
    with TemporaryDirectory(dir=HERE) as temp:
        fixture_root = Path(temp)
        old = A.canonical(dict(original=True))
        new = A.canonical(dict(original=False, current_result='/rows/1', complete_literal_binding_obligations=[]))
        for label, path in fixture_paths.items():
            target = fixture_root / path
            target.parent.mkdir(parents=True, exist_ok=True)
            target.write_bytes(new)
            with patch.object(A, 'blob', return_value=old):
                rejects('repinned-' + label + '-rejected-before-candidate-or-write',
                    lambda path=path: RealInputs(fixture_root).checked(pin(path, new)), 'Predecessor differs from committed baseline')
        # The new425 pointer copy has a separate exact-committed-pointer gate.
        pointer_path = inputs['refs']['predecessor_pointer']['path']
        target = fixture_root / pointer_path
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(new)
        pointer_inputs = dict(repository_commit=BASELINE, refs=dict(predecessor_pointer=pin(pointer_path, new)))
        with patch.object(A, 'ROOT', fixture_root), patch.object(A, 'blob', return_value=old):
            rejects('repinned-new425-pointer-rejected-before-role-chain',
                lambda: A.predecessor_guards(RealInputs(fixture_root), pointer_inputs), 'Predecessor pointer differs from exact committed pointer')
        # Cached reads must reject physical changes during the invocation.
        livepath = 'campaign-code/theory425/fixture.json'
        (fixture_root / livepath).parent.mkdir(parents=True, exist_ok=True)
        (fixture_root / livepath).write_bytes(old)
        checked = RealInputs(fixture_root)
        checked.checked(pin(livepath, old))
        (fixture_root / livepath).write_bytes(new)
        rejects('changed-cached-input', lambda: checked.checked(pin(livepath, old)), 'Input changed during invocation')

    for field, value in [('adjudicated_by', 'subagent'), ('root_adjudicated', False), ('authorize_opening', False)]:
        changed = dict(admission, **{field: value})
        rejects('admission-rejects-' + field, lambda: A.check_admission(changed, FixtureAdmissionInputs(), inputs_ref), 'Explicit root opening admission required')
    for field in ('implementation', 'dependency_pins', 'materializer'):
        changed = deepcopy(admission)
        changed[field]['sha256'] = '0' * 64
        rejects('admission-rejects-changed-' + field, lambda: A.check_admission(changed, FixtureAdmissionInputs(), inputs_ref), 'differ')
    rejects('apply-requires-explicit-root-flag', lambda: A.apply_opening({}, {}, {}, False), 'Explicit --root-only')
    rejects('legacy-cannot-be-opening-artifact', lambda: A.add_artifact({}, A.T.LEGACY, {}), 'admitted new425 root path')
    rejects('manifest-alias-cannot-be-opening-artifact', lambda: A.add_artifact({}, A.T.ALIAS, {}), 'admitted new425 root path')
    rejects('strict-cap-rejects-equality', lambda: A.canonical({}, max_bytes=3), 'reaches strict cap')
    rejects('strict-physical-pin-cap', lambda: A.T.valid_pin(dict(path='tiny.json', bytes=100000000, sha256='0' * 64)), 'Invalid physical pin')
    changed_view = deepcopy(view)
    changed_view['test_occurrences'][0]['exact_inherited_test']['json_pointer'] = '/tests/1'
    rejects('materializer-rejects-wrong-test-pointer', lambda: M.materialize_tests(changed_view, store), 'Test occurrence identity/order differs')
    changed_view = deepcopy(view)
    changed_view['test_occurrences'].pop()
    rejects('materializer-rejects-test-omission', lambda: M.materialize_tests(changed_view, store), 'Test view count differs')

    store.finish()
    ledger.finish()
    assert not blocked_writes
    after = {path: dict(pin=pin(path), metadata=A.T.metadata(ROOT / path)) for path in watchpaths}
    assert before == after
    assert frozen == {key: pin(ENGINEER + key) for key in EXPECTED}
    assert all(not (ROOT / path).exists() for path in artifacts)
    passed('immutable-legacy-manifest-alias-search-manual-research-pointer-unchanged')
    passed('no-actual-install-no-global-write-and-frozen-files-unchanged')
    report = dict(schema='Theory425IndependentOpeningReview-v1', status='PASS-ADVISORY',
      repository_commit=BASELINE, root_adjudicated=False, automatic_promotions=0,
      implementation=frozen['opening_adapter_v1.py'], dependency_pins=frozen['dependency-pins-v1.json'],
      materializer=frozen['materialize_tests_v1.py'], review_implementation=pin(OWNED + 'review_opening_v1.py'),
      author_seal=pin(ENGINEER + 'seal-v1.json'), actual_inputs=inputs_ref,
      actual_input_references=inputs['refs'], installed_manifest=inputs['manifest_pin'],
      immutable_legacy=before[A.T.LEGACY]['pin'], original_portfolio=portfolio_ref,
      counts=counts, role_counts=role_counts, controls=controls, phase_seconds=phase_seconds,
      predecessor_guards=guard, canonical_validation=preview['canonical_validation'],
      actual425_opening_executed=False, actual_root_admission_exercised=False,
      actual_input_prepare_exercised=True, synthetic_admission_documents=2,
      synthetic_documents_written=False, actual_install_exercised=False,
      global_writes=0, mathematical_execution_credit=0, source_execution_credit=0,
      protected_paper_to_execution_credit=0,
      qualifications=[
        'Administrative transport review only; no mathematical claims are promoted or reconstructed.',
        'Full prepare used actual root inputs, actual committed predecessor evidence, actual qualified coverage/source/native/service guards and the actual canonical logical-ledger overlay checker. Only admission and independent-review documents were supplied by an in-memory synthetic fixture.',
        'The synthetic admission is not root authorization. Root must create an actual exact-pin admission after this seal, run actual read-only preview, review it, and explicitly invoke apply under the root lock.',
        'No actual install was attempted. Evidence-before-alias, shared lock and retry semantics were inspected in unchanged pinned transport; existing independent successor-adapter fixture evidence remains its execution authority.',
        'The transport supports exact same-plan retry. A fresh whole-CLI invocation after successful alias advancement rejects because preparation starts from manifest-v000001; it does not silently report success. Root explicitly accepted this limitation.',
        'Original89 tests preserve every parsed field and add only an exact source pointer. Counts are a separately checked consequence, not a substitute for payload equality.',
        'Two previously accepted post-pin overlays were independently reproduced and rejected by the new exact projection predicate. Tiny freshly re-pinned fixtures were separately rejected by exact committed-byte equality before candidate construction or write.',
        'Exact historical external references copied from committed predecessor scope remain inherited declarations. The overlay exception does not authorize new external evidence or perform new source intake.',
        'Future publication consumers must explicitly use the materializer and count-field bridge; unchanged older consumers are not automatically compatible with compact views.'
      ])
    out = HERE / 'independent-opening-review-v1.json'
    assert not out.exists()
    out.write_bytes(A.canonical(report))
    seal = dict(schema='Theory425IndependentOpeningReviewSeal-v1', root_adjudicated=False,
        automatic_promotions=0, artifacts=[pin(OWNED + 'review_opening_v1.py'), pin(OWNED + out.name)],
        reviewed_implementation=frozen, policy='Frozen independent ADMIN advisory; actual root admission required; no install authorization.')
    (HERE / 'seal-v1.json').write_bytes(A.canonical(seal))
    print(json.dumps(dict(status=report['status'], controls=len(controls), review=pin(OWNED + out.name), seal=pin(OWNED + 'seal-v1.json'))), flush=True)


if __name__ == '__main__':
    try:
        main()
    except BaseException:
        traceback.print_exc()
        raise
