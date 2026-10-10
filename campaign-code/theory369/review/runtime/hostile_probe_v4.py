"""Fresh bounded checks of corrected installed369 code in contained fixtures.

No Source owner or mathematical checker is constructed. All mutation controls
affect temporary copies or their isolated module instances. Prior receipts are
read and pinned, never rerun or overwritten.
"""
from __future__ import annotations

from contextlib import contextmanager, redirect_stderr, redirect_stdout
from hashlib import sha256
import importlib.util
import io
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import types

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
OPERATORS = ('apoly/current_atlas_search.py', 'apoly/reviewed_frontier_search.py',
             'apoly/theory368_search.py')
HISTORICAL = ('hostile_probe_v1.py', 'hostile_probe_v2.py',
              'hostile-receipt-v1.json', 'hostile-receipt-v2.json',
              'wrapper_validation_v1.py', 'wrapper-validation-receipt-v1.json',
              'runtime-review-v1.md', 'detached_return_probe_v3.py',
              'detached-return-receipt-v3.json')


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def pin(path, root=ROOT):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(root)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def load_module(name, path):
    spec = importlib.util.spec_from_file_location(name, path)
    result = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(result)
    return result


@contextmanager
def aliases(values):
    prior = {name: sys.modules.get(name) for name in values}
    sys.modules.update(values)
    try:
        yield
    finally:
        for name, value in prior.items():
            if value is None:
                sys.modules.pop(name, None)
            else:
                sys.modules[name] = value


@contextmanager
def fixture(snapshot):
    with tempfile.TemporaryDirectory(prefix='theory369-corrected-runtime-v4-') as directory:
        root = Path(directory)
        for name, raw in snapshot.items():
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(raw)
        def write(name, value):
            path = root / name
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(canonical(value))
            return pin(path, root)
        evidence = write('proof.json', {'scope': 'contained local fixture only'})
        row = dict(id='fixture-row', parents=['fixture-parent'], evidence=[evidence],
                   guards=['No native or receiver binding'], authority='root-reviewed fixture',
                   automatic_promotions=0, semantic_executable=False,
                   full_parent_closed=False, native_ports=0)
        records = write('records.json', dict(schema='ReviewedFrontierRecords-v1', records=[row]))
        admission = write('admission.json', dict(schema='ReviewedFrontierAdmission-v1',
                          adjudicated_by='root', automatic_promotions=0,
                          status='ADMITTED-SCOPED-WITH-GUARDS',
                          decisions=[dict(id=row['id'], record_sha256=sha256(canonical(row)).hexdigest())]))
        manifest = write('manifest.json', dict(schema='ReviewedFrontierManifest-v1',
                         automatic_promotions=0, libraries=[dict(records=records, admission=admission)]))
        data = dict(atlas='atlas-deltas/theory368/atlas/manifest.json',
                    grammar='atlas-deltas/theory368/grammar-manifest.json',
                    coordinates='theory368-coordinate-delta.json',
                    registry='adjudication/theory267/operational-records-v1.jsonl.gz')
        for name in data.values():
            write(name, {'contained_fixture_only': True})
        # No fake Source API exists: accidental backend construction is a failure.
        (root / 'apoly/theory368_live_search_current.py').write_text(
            "raise AssertionError('No Source or native backend may be constructed in this fixture')\n")
        config = dict(backend='theory368_live_search_current', data=data,
                      reviewed_frontier=dict(automatic_promotions=0, native_execution=False,
                          entrypoint='apoly/reviewed_frontier_search.py', manifest=manifest,
                          operator_dependencies=[pin(root / name, root) for name in OPERATORS]))
        write('search-current.json', config)
        service = load_module('contained_service_v4', root / OPERATORS[1])
        yield root, config, service


def observed(call):
    try:
        value = call()
    except Exception as error:
        return dict(rejected=True, error=type(error).__name__, reason=str(error))
    return dict(rejected=False, schema=value.get('schema') if type(value) is dict else None)


def run_mutation(snapshot, name, mutate):
    with fixture(snapshot) as (root, config, service):
        owner = service.ReviewedFrontier(config, root=root)
        boundary = owner.verify
        assert owner.query('fixture-parent')['matches'][0]['id'] == 'fixture-row'
        assert owner.info()['records'] == 1
        restore = mutate(service, owner, root)
        def access():
            result = owner.query('fixture-parent')
            boundary()
            return result
        first = observed(access)
        restore()
        after = observed(access)
        poisoned = owner.poisoned
        owner.close()
        passed = first['rejected'] and after['rejected'] and poisoned
        return dict(case=name, first=first, after_restore=after, poisoned=poisoned,
                    permanent_rejection=passed, status='PASS' if passed else 'FAIL')


def file_change(name):
    def mutate(service, owner, root):
        path = root / name
        before = path.read_bytes()
        path.write_bytes(before + b'\nfixture mutation\n')
        return lambda: path.write_bytes(before)
    return mutate


def code_constants(service, owner, root):
    method = service.ReviewedFrontier.query
    before = method.__code__
    method.__code__ = before.replace(co_consts=tuple(
        9 if type(value) is int and value == 0 else value for value in before.co_consts))
    assert method.__code__.co_code == before.co_code and method.__code__ is not before
    return lambda: setattr(method, '__code__', before)


def defaults(service, owner, root):
    method = service.ReviewedFrontier.query
    before = method.__defaults__
    method.__defaults__ = (5,)
    return lambda: setattr(method, '__defaults__', before)


def record(service, owner, root):
    owner._records[0]['automatic_promotions'] = 1
    return lambda: owner._records[0].__setitem__('automatic_promotions', 0)


def policy(service, owner, root):
    before = owner._configuration
    value = json.loads(before)
    value['reviewed_frontier']['automatic_promotions'] = 1
    owner._configuration = canonical(value)
    return lambda: setattr(owner, '_configuration', before)


def pins(service, owner, root):
    before = owner._pins
    owner._pins = []
    return lambda: setattr(owner, '_pins', before)


def query_callable(service, owner, root):
    cls = service.ReviewedFrontier
    before = cls.query
    cls.query = lambda self, question, limit=4: {'automatic_promotions': 9}
    return lambda: setattr(cls, 'query', before)


def controls(snapshot):
    with fixture(snapshot) as (root, config, service):
        owner = service.ReviewedFrontier(config, root=root)
        repeated = []
        for _ in range(4):
            query = owner.query('fixture-parent')
            info = owner.info()
            repeated.append(query['matches'][0]['id'] == 'fixture-row' and info['records'] == 1)
        invalid = []
        for question, limit in [('', 4), ('x' * 4097, 4), ('fixture', 0), ('fixture', 17),
                                ('fixture', True), (None, 4)]:
            out = observed(lambda: owner.query(question, limit))
            valid_after = owner.query('fixture-parent')['matches'][0]['id'] == 'fixture-row'
            invalid.append(dict(question_kind=type(question).__name__, question_length=len(question)
                                if type(question) is str else None, limit=limit,
                                rejected=out['rejected'], unchanged_owner_survives=valid_after))
        query = owner.query('fixture-parent')
        query['matches'][0]['record']['automatic_promotions'] = 10
        query['matches'][0]['record']['evidence'][0]['sha256'] = '0' * 64
        query['full_eligible_order'].append('invented')
        q_again = owner.query('fixture-parent')
        query_detached = (q_again['matches'][0]['record']['automatic_promotions'] == 0
                          and q_again['full_eligible_order'] == ['fixture-row'])
        info = owner.info()
        manifest_detached = info['manifest'] is not owner._manifest_ref
        info['manifest']['sha256'] = '0' * 64
        info['ids'].append('invented')
        info_again = owner.info()
        info_detached = (manifest_detached and info_again['ids'] == ['fixture-row']
                         and info_again['manifest']['sha256'] == config['reviewed_frontier']['manifest']['sha256'])
        empty = owner.query('qzxvuniquelyabsent')
        bounded_empty = empty['eligible_records'] == 0 and empty['full_eligible_order'] == []
        scopes = [q_again[k] is False for k in
                  ('receiver_scope_binding', 'Source_receiver_scope_applies_to_this_arm')]
        owner.close()
        closed = observed(lambda: owner.query('fixture-parent'))['rejected']
        passed = (all(repeated) and all(x['rejected'] and x['unchanged_owner_survives'] for x in invalid)
                  and query_detached and info_detached and bounded_empty and all(scopes) and closed)
        return dict(status='PASS' if passed else 'FAIL', unchanged_repeated_query_info=repeated,
                    invalid_inputs=invalid, query_records_detached=query_detached,
                    info_manifest_and_ids_detached=info_detached, bounded_empty=bounded_empty,
                    receiver_scope_flags_false=all(scopes), closed_owner_rejected=closed)


def install_after_construction_patch(service, method_name):
    """Patch only the requested method after its original constructor seals it.

    The initializer shim has no closure/default mutation, so the rejection must
    observe the changed query/info method rather than a changing test closure.
    """
    cls = service.ReviewedFrontier
    original_init, original_method = cls.__init__, getattr(cls, method_name)
    owners = []
    namespace = dict(original_init=original_init, owners=owners, cls=cls,
                     method_name=method_name)
    exec("def replacement(self, *args, **kwargs):\n"
         "    original_init(self, *args, **kwargs)\n"
         "    owners.append(self)\n"
         "    setattr(cls, method_name, lambda *a, **k: {'automatic_promotions': 7})\n", namespace)
    cls.__init__ = namespace['replacement']
    def restore():
        cls.__init__ = original_init
        setattr(cls, method_name, original_method)
    return owners, restore


def publication_control(snapshot, route, command, mutate=False):
    with fixture(snapshot) as (root, config, service):
        frozen = load_module('contained_frozen_operator_v4', root / OPERATORS[2])
        with aliases({'reviewed_frontier_search': service, 'theory368_search': frozen}):
            wrapper = load_module('contained_current_operator_v4', root / OPERATORS[0])
        # Info needs only a dispatch return for this outer-boundary unit control.
        # This explicit stub prevents Source loading; query uses reviewed-only.
        dispatch_calls = []
        def dispatch(args, configuration):
            dispatch_calls.append(args.command)
            return {'fixture_dispatch': True}
        if route == 'wrapper':
            frozen.dispatch = dispatch
            frozen.attach_declaration_cautions = lambda result, args, configuration: result
        owners, restore = install_after_construction_patch(service, command) if mutate else ([], lambda: None)
        argv = ['info'] if command == 'info' else ['query', 'fixture-parent']
        if route == 'wrapper' and command == 'query':
            argv += ['--reviewed-only']
        stdout, stderr = io.StringIO(), io.StringIO()
        previous_argv = sys.argv
        raised, code = None, None
        try:
            with redirect_stdout(stdout), redirect_stderr(stderr):
                if route == 'standalone':
                    sys.argv = ['contained-reviewed-frontier', *argv]
                    try:
                        service.main()
                    except Exception as error:
                        raised = dict(error=type(error).__name__, reason=str(error))
                else:
                    code = wrapper.main(argv)
        finally:
            sys.argv = previous_argv
            restore()
        if mutate:
            rejected = bool(raised) if route == 'standalone' else code == 2
            passed = (rejected and not stdout.getvalue() and len(owners) == 1
                      and owners[0].poisoned and owners[0].closed)
        else:
            decoded = json.loads(stdout.getvalue()) if stdout.getvalue() else {}
            rejected = bool(raised) or code == 2
            passed = not rejected and decoded.get('automatic_promotions') == 0
        return dict(case=route + '-' + command + ('-replaced-method' if mutate else '-unchanged'),
                    status='PASS' if passed else 'FAIL', rejected=rejected,
                    stdout_empty=not stdout.getvalue(), stderr=stderr.getvalue(), raised=raised,
                    exit_code=code, owner_poisoned=owners[0].poisoned if owners else None,
                    owner_closed=owners[0].closed if owners else None,
                    fixture_dispatch_calls=dispatch_calls,
                    boundary='Exact copied main() publication route; no live Source dispatch')


def default_rejection(snapshot):
    with fixture(snapshot) as (root, config, service):
        frozen = load_module('contained_frozen_default_v4', root / OPERATORS[2])
        with aliases({'reviewed_frontier_search': service, 'theory368_search': frozen}):
            wrapper = load_module('contained_current_default_v4', root / OPERATORS[0])
        # Default --config path is copied ROOT/search-current.json. Mutation is
        # rejected by the actual owner constructor before frozen dispatch.
        path = root / OPERATORS[0]
        path.write_bytes(path.read_bytes() + b'\nfixture mutation\n')
        stdout, stderr = io.StringIO(), io.StringIO()
        with redirect_stdout(stdout), redirect_stderr(stderr):
            code = wrapper.main(['query', 'fixture-parent', '--reviewed-only'])
        out = json.loads(stderr.getvalue())
        passed = code == 2 and not stdout.getvalue() and 'Changed reviewed evidence' in out['reason']
        return dict(case='wrapper-default-config-changed-operator-rejected',
                    status='PASS' if passed else 'FAIL', exit_code=code, rejection=out,
                    stdout_empty=not stdout.getvalue())


def installed_checks(snapshot):
    current = ROOT / 'search-current.json'
    config = json.loads(current.read_bytes())
    immutable = ROOT / config['immutable_configuration']
    rows = []
    for ref in config['reviewed_frontier']['operator_dependencies']:
        actual = pin(ROOT / ref['path'])
        rows.append(dict(expected=ref, actual=actual, matches=actual == ref))
    historical_generic = subprocess.run(['git', 'show',
        'a26e93146fba7d326b9f2ae5b3431576b8ec926d:apoly/atlas_search.py'],
        cwd=ROOT, capture_output=True, check=True).stdout
    return dict(configuration=pin(current), immutable_configuration=pin(immutable),
                active_equals_immutable=current.read_bytes() == immutable.read_bytes(),
                configured_dependencies=rows, all_operator_pins_match=all(r['matches'] for r in rows),
                historical_generic_restored=(ROOT / 'apoly/atlas_search.py').read_bytes() == historical_generic,
                address_qualification=pin(ROOT / 'campaign-code/theory369/root/entrypoint-address-qualification-v1.json'),
                current_entrypoint=config['entrypoint'], service_records_are_written_only=True)


def main():
    target = HERE / 'hostile-receipt-v4.json'
    if target.exists():
        raise FileExistsError('Review evidence is append-only: ' + str(target))
    before = [pin(HERE / name) for name in HISTORICAL]
    snapshot = {name: (ROOT / name).read_bytes() for name in OPERATORS}
    installed = installed_checks(snapshot)
    mutations = [(f'configured-operator-dependency:{name}', file_change(name)) for name in OPERATORS]
    mutations += [('same-opcodes-changed-constants', code_constants), ('changed-callable-defaults', defaults),
                  ('changed-record-authority', record), ('changed-evidence', file_change('proof.json')),
                  ('changed-manifest', file_change('manifest.json')), ('changed-owner-configuration', policy),
                  ('changed-owner-pins', pins), ('replaced-query-before-retained-outer-verification', query_callable)]
    cases = [run_mutation(snapshot, name, mutation) for name, mutation in mutations]
    inputs = controls(snapshot)
    publications = [publication_control(snapshot, route, command, mutate)
                    for route in ('standalone', 'wrapper')
                    for command in ('query', 'info') for mutate in (False, True)]
    defaults_case = default_rejection(snapshot)
    after = [pin(HERE / name) for name in HISTORICAL]
    implementation_unchanged = all((ROOT / name).read_bytes() == raw for name, raw in snapshot.items())
    passed = (all(row['status'] == 'PASS' for row in cases + publications + [inputs, defaults_case])
              and installed['active_equals_immutable'] and installed['all_operator_pins_match']
              and installed['historical_generic_restored'] and before == after and implementation_unchanged)
    output = dict(schema='Theory369CorrectedContainedRuntimeReview-v4', status='PASS' if passed else 'FAIL',
                  review_script=pin(Path(__file__)), installed=installed,
                  exact_code_snapshots=[dict(path=name, bytes=len(raw), sha256=sha256(raw).hexdigest())
                                        for name, raw in snapshot.items()],
                  mutation_cases=cases, input_and_detachment_controls=inputs,
                  outer_publication_controls=publications, default_configuration_control=defaults_case,
                  earlier_evidence_pins=before, earlier_evidence_immutable=before == after,
                  installed_operator_files_unchanged=implementation_unchanged,
                  Source_instances=0, native_checker_calls=0, live_mutations=0,
                  fixture_scope='Temporary copied operator/service files with synthetic admitted record and contained evidence',
                  publication_scope='Standalone exact main() and wrapper exact main(); wrapper info uses an explicit fixture dispatch return',
                  non_claims=['No replay of live Source indexing or native mathematics',
                              'No proof of arbitrary process sandboxing or whole-interpreter integrity',
                              'File pins are checked at public boundaries; transient changes restored before any check are unobserved'])
    target.write_text(json.dumps(output, sort_keys=True, indent=2) + '\n')
    print(json.dumps(dict(status=output['status'], receipt=str(target.relative_to(ROOT)),
                          mutation_cases=len(cases), publication_cases=len(publications),
                          failed=[r.get('case', 'input-controls') for r in cases + publications + [inputs, defaults_case]
                                  if r['status'] != 'PASS']), indent=2))


if __name__ == '__main__':
    main()
