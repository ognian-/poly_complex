"""Guarded public-boundary tests in ephemeral fixtures; no live mutations."""
from __future__ import annotations

from hashlib import sha256
import importlib.util
import json
from pathlib import Path
import tempfile

ROOT = Path(__file__).resolve().parents[4]
CODE = ROOT / 'apoly/reviewed_frontier_search.py'


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def module(path):
    spec = importlib.util.spec_from_file_location('isolated_reviewed_frontier', path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


def fixture(path):
    def write(name, value):
        raw = canonical(value)
        (path / name).write_bytes(raw)
        return dict(path=name, bytes=len(raw), sha256=sha256(raw).hexdigest())
    evidence = write('proof.json', {'scope': 'local fixture proof only'})
    row = dict(id='fixture-row', parents=['fixture-parent'], evidence=[evidence],
               guards=['No native binding'], authority='independently reconstructed fixture',
               automatic_promotions=0, semantic_executable=False,
               full_parent_closed=False, native_ports=0)
    records = write('records.json', {'schema': 'ReviewedFrontierRecords-v1', 'records': [row]})
    admission = write('admission.json', dict(schema='ReviewedFrontierAdmission-v1',
                      adjudicated_by='root', automatic_promotions=0,
                      status='ADMITTED-SCOPED-WITH-GUARDS',
                      decisions=[dict(id=row['id'], record_sha256=sha256(canonical(row)).hexdigest())]))
    manifest = write('manifest.json', dict(schema='ReviewedFrontierManifest-v1',
                     automatic_promotions=0, libraries=[dict(records=records, admission=admission)]))
    return dict(reviewed_frontier=dict(automatic_promotions=0, native_execution=False,
                                      entrypoint='apoly/reviewed_frontier_search.py', manifest=manifest))


def run_case(name, mutation=None):
    with tempfile.TemporaryDirectory(prefix='theory369-runtime-audit-') as directory:
        path = Path(directory)
        copied = path / 'implementation.py'
        copied.write_bytes(CODE.read_bytes())
        config = fixture(path)
        impl = module(copied)
        owner = impl.ReviewedFrontier(config, root=path)
        # The maintained wrapper verifies independently before publishing.
        # A mutation cannot replace this already-retained verification boundary.
        verification_boundary = owner.verify
        assert owner.query('fixture-parent')['matches'][0]['id'] == 'fixture-row'
        assert owner.info()['records'] == 1
        restore = mutation(impl, owner, config, path) if mutation else None
        def call():
            try:
                result = owner.query('fixture-parent')
                verification_boundary()
                return dict(rejected=False, result=result)
            except Exception as error:
                return dict(rejected=True, error=type(error).__name__, reason=str(error))
        first = call()
        if restore:
            restore()
        second = call()
        owner.close()
        return dict(case=name, first=first, after_restore=second,
                    permanent_rejection=first['rejected'] and second['rejected'])


def constants_mutation(impl, owner, config, path):
    method = impl.ReviewedFrontier.query
    old = method.__code__
    changed = tuple(7 if type(value) is int and value == 0 else value for value in old.co_consts)
    method.__code__ = old.replace(co_consts=changed)
    assert method.__code__.co_code == old.co_code
    return lambda: setattr(method, '__code__', old)


def defaults_mutation(impl, owner, config, path):
    method = impl.ReviewedFrontier.query
    old = method.__defaults__
    method.__defaults__ = (5,)
    return lambda: setattr(method, '__defaults__', old)


def row_mutation(impl, owner, config, path):
    owner._records[0]['automatic_promotions'] = 1
    return lambda: owner._records[0].__setitem__('automatic_promotions', 0)


def file_mutation(name):
    def mutate(impl, owner, config, path):
        file = path / name
        old = file.read_bytes()
        file.write_bytes(old + b'\nchanged')
        return lambda: file.write_bytes(old)
    return mutate


def configuration_mutation(impl, owner, config, path):
    old = owner._configuration
    changed = json.loads(old)
    changed['reviewed_frontier']['automatic_promotions'] = 1
    owner._configuration = canonical(changed)
    return lambda: setattr(owner, '_configuration', old)


def pins_mutation(impl, owner, config, path):
    old = owner._pins
    owner._pins = []
    return lambda: setattr(owner, '_pins', old)


def callable_mutation(impl, owner, config, path):
    old = impl.ReviewedFrontier.query
    impl.ReviewedFrontier.query = lambda self, question, limit=4: {'automatic_promotions': 9}
    return lambda: setattr(impl.ReviewedFrontier, 'query', old)


def input_controls():
    with tempfile.TemporaryDirectory(prefix='theory369-runtime-inputs-') as directory:
        path = Path(directory)
        copied = path / 'implementation.py'
        copied.write_bytes(CODE.read_bytes())
        impl = module(copied)
        owner = impl.ReviewedFrontier(fixture(path), root=path)
        rejected = []
        for question, limit in [('', 4), ('x' * 4097, 4), ('fixture', 0), ('fixture', 17),
                                ('fixture', True), (None, 4)]:
            try:
                owner.query(question, limit)
            except ValueError:
                rejected.append(True)
            else:
                rejected.append(False)
            assert owner.query('fixture-parent')['matches'][0]['id'] == 'fixture-row'
        empty = owner.query('qzxvuniquelyabsent')
        assert empty['eligible_records'] == 0 and empty['full_eligible_order'] == []
        detached = owner.query('fixture-parent')
        detached['matches'][0]['record']['automatic_promotions'] = 12
        assert owner.query('fixture-parent')['matches'][0]['record']['automatic_promotions'] == 0
        owner.close()
        closed_rejected = False
        try:
            owner.query('fixture-parent')
        except ValueError:
            closed_rejected = True
        return dict(invalid_inputs_rejected=rejected, empty_search_bounded=True,
                    returned_records_detached=True, closed_owner_rejected=closed_rejected)


def main():
    cases = [run_case('unchanged-repeated-query')] + [
        run_case(name, mutation) for name, mutation in [
            ('changed-code-constants-same-opcodes', constants_mutation),
            ('changed-callable-default', defaults_mutation),
            ('changed-record-authority', row_mutation),
            ('changed-contained-proof', file_mutation('proof.json')),
            ('changed-manifest', file_mutation('manifest.json')),
            ('changed-implementation-copy', file_mutation('implementation.py')),
            ('changed-owner-configuration-policy', configuration_mutation),
            ('changed-owner-pin-policy', pins_mutation),
            ('replaced-query-callable-before-independent-publication-boundary', callable_mutation),
        ]]
    controls = input_controls()
    passed = (not cases[0]['first']['rejected'] and not cases[0]['after_restore']['rejected']
              and all(c['permanent_rejection'] for c in cases[1:])
              and all(controls['invalid_inputs_rejected']) and controls['closed_owner_rejected'])
    output = dict(schema='Theory369ContainedRuntimeHostiles-v2', status='PASS' if passed else 'FAIL',
                  implementation=dict(path=str(CODE.relative_to(ROOT)), bytes=CODE.stat().st_size,
                                      sha256=sha256(CODE.read_bytes()).hexdigest()),
                  fixture_scope='Ephemeral contained copies and isolated Python module instances only',
                  boundary='Retained owner verification before output, as required by maintained wrapper',
                  Source_instances=0, native_checker_calls=0, live_mutations=0,
                  cases=cases, input_controls=controls)
    target = Path(__file__).with_name('hostile-receipt-v2.json')
    target.write_text(json.dumps(output, sort_keys=True, indent=2) + '\n')
    print(json.dumps({'status': output['status'], 'receipt': str(target.relative_to(ROOT)),
                      'cases': [{'case': c['case'], 'permanent_rejection': c['permanent_rejection']}
                                for c in cases]}, indent=2))


if __name__ == '__main__':
    main()
