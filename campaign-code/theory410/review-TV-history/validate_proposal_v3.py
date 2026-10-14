"""Check explicit current operands, immutable predecessor fields and v4 linkage."""
from pathlib import Path
from hashlib import sha256
import json
import importlib.util
import ast
import copy

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
BACKEND = ROOT / 'apoly/reviewed_frontier_qualified.py'
ASSEMBLER = ROOT / 'campaign-code/theory410/publication-engineering/assemble_authorized_inputs_v4.py'
spec = importlib.util.spec_from_file_location('tv_history_current_backend_v3', BACKEND)
backend = importlib.util.module_from_spec(spec)
spec.loader.exec_module(backend)


def read(path):
    return json.loads(path.read_text())


def digest(value):
    return sha256(backend.canonical(value)).hexdigest()


def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def main():
    path = HERE / 'historical-TV-qualification-adoption-proposal-v3.json'
    proposal = read(path)
    prior = json.loads(backend.checked_read(ROOT, proposal['prior_qualifications']))
    previous = {q['record_id']: q for q in prior['qualifications']}
    rows = {q['record_id']: q for q in proposal['qualifications']}
    replacements = set(proposal['replacement_record_ids'])
    additions = set(proposal['new_record_ids'])
    cumulative = {**previous, **rows}
    checks = []

    def require(name, condition):
        assert condition, name
        checks.append(name)

    require('expected exact current counts', len(rows) == 18 and len(replacements) == 6 and
            len(additions) == 12 and len(cumulative) == 38 and not replacements & additions)
    require('all 26 old qualification rows remain exactly pinned',
            {key: digest(q) for key, q in previous.items()} == proposal['prior_qualification_hashes'])
    require('20 unrelated prior current rows remain identical',
            len(set(previous) - replacements) == 20 and
            all(cumulative[key] == previous[key] for key in set(previous) - replacements))
    require('backend is the independently reviewed explicit-operand version',
            pin(BACKEND)['sha256'] == 'e0fa1c21226526031aef621f36a394df0e2da0d1ce710262e193633beeca18fd')
    # Compile only the exact local validation functions, without invoking publication.
    tree = ast.parse(ASSEMBLER.read_text(), filename=str(ASSEMBLER))
    named = {'need', 'canonical', 'validate_cumulative_qualification'}
    nodes = [node for node in tree.body if isinstance(node, ast.FunctionDef) and node.name in named]
    require('all exact serializer validation functions located', {n.name for n in nodes} == named)
    namespace = {'json': json, 'sha256': sha256}
    exec(compile(ast.Module(body=nodes, type_ignores=[]), str(ASSEMBLER), 'exec'), namespace)
    cumulative_validator = namespace['validate_cumulative_qualification']
    view = backend.QualifiedReviewedFrontier.__new__(backend.QualifiedReviewedFrontier)
    view._qualifications = cumulative
    cache = {}

    def original(q):
        ref = q['historical_record_manifest']
        if ref['path'] not in cache:
            cache[ref['path']] = {r['id']: r for r in json.loads(backend.checked_read(ROOT, ref))['records']}
        return cache[ref['path']][q['record_id']]

    for ident, q in rows.items():
        raw = original(q)
        sealed = backend.canonical(raw)
        require('historical record and evidence pins: ' + ident,
                digest(raw) == q['historical_record_sha256'] and
                all(backend.checked_read(ROOT, p) is not None for p in q['evidence']))
        require('advisory authority boundary: ' + ident,
                q['root_adjudicated'] is False and q['adjudicated_by'] is None and
                q['automatic_promotions'] == 0 and q['native_execution'] is False and
                q['new_proof_credit'] == 0 and 'current_local_status' not in q)
        if ident in replacements:
            old = previous[ident]
            require('full immediate predecessor and canonical digest: ' + ident,
                    q['previous_qualification'] == old and q['previous_qualification_sha256'] == digest(old))
            allowed = {'current_statement','current_guards','evidence',
                       'previous_qualification','previous_qualification_sha256',
                       'root_adjudicated','adjudicated_by'}
            require('all legacy mathematics/provenance fields preserved: ' + ident,
                    all(q[key] == value for key, value in old.items() if key not in allowed))
            require('strict result/guard/evidence prefix preservation: ' + ident,
                    q['current_statement'].startswith(old['current_statement'] + ' ') and
                    q['current_guards'][:len(old['current_guards'])] == old['current_guards'] and
                    q['evidence'][:len(old['evidence'])] == old['evidence'])
            require('explicit current operand has exact narrow amendment: ' + ident,
                    q['retained_residual'] == old['retained_residual'] and
                    q['current_remaining_operand'].startswith(old['retained_residual'].replace(
                        q['literal_residual_replacement']['old'], q['literal_residual_replacement']['new'])))
            # In-memory authorization envelope only: never written as admission.
            envelope = copy.deepcopy(q)
            envelope['root_adjudicated'] = old['root_adjudicated']
            envelope['adjudicated_by'] = old['adjudicated_by']
            require('exact v4 serializer accepts the append-only envelope: ' + ident,
                    cumulative_validator(old, envelope) is True)
            hostiles = []
            changed = copy.deepcopy(envelope); changed['retained_residual'] += ' changed'; hostiles.append(changed)
            changed = copy.deepcopy(envelope); changed['current_guards'][0] += ' changed'; hostiles.append(changed)
            changed = copy.deepcopy(envelope); changed['current_statement'] = 'different'; hostiles.append(changed)
            changed = copy.deepcopy(envelope); changed['evidence'][0]['sha256'] = '0' * 64; hostiles.append(changed)
            changed = copy.deepcopy(envelope); changed['previous_qualification'] = {}; hostiles.append(changed)
            changed = copy.deepcopy(envelope); changed['previous_qualification_sha256'] = '0' * 64; hostiles.append(changed)
            for index, hostile in enumerate(hostiles):
                rejected = False
                try:
                    cumulative_validator(old, hostile)
                except ValueError:
                    rejected = True
                require(f'v4 rejects unchanged-field/prefix/link hostile {index}: ' + ident, rejected)
            residual = q['current_remaining_operand']
        else:
            residual = q['retained_residual']
        projected = view.current_view(raw)
        require('current remaining and next exact test project with literal provenance: ' + ident,
                projected['remaining_operand'] == residual and
                projected['next_exact_test'] == q['current_next_exact_test'] and
                projected['historical_remaining_operand'] == raw.get('remaining_operand') and
                projected['historical_next_exact_test'] == raw.get('next_exact_test'))
        require('original record and status/authority remain unchanged: ' + ident,
                backend.canonical(raw) == sealed and
                all(projected.get(k) == raw.get(k) for k in [
                    'status','record_kind','original_completion_tests_pending',
                    'full_parent_closed','semantic_executable','native_ports']))
    dispositions = json.loads(backend.checked_read(ROOT, proposal['frozen_44_dispositions']))
    for d in dispositions['dispositions'][:32]:
        raw = original(dict(record_id=d['record_id'], historical_record_manifest=d['historical_record_manifest']))
        require('distinct approximation TV guard remains unchanged: ' + d['record_id'],
                d['record_id'] not in cumulative and backend.canonical(view.current_view(raw)) == backend.canonical(raw))
    output = dict(
        schema='Theory410HistoricalTVQualificationIntegrationValidation-v3',
        status='PASS-ADVISORY', proposal=pin(path), validator=pin(Path(__file__)),
        backend=pin(BACKEND), assembler=pin(ASSEMBLER),
        backend_review=pin(ROOT / 'campaign-code/theory410/review-publication/qualified-current-field-amendment-v2.json'),
        previous_validation=pin(HERE / 'validation-v2.json'),
        passed_checks=len(checks), failed_checks=0, checks=checks,
        root_adjudicated=False, automatic_promotions=0, native_execution=False,
        authorization_envelope='Only in-memory serializer tests restored inherited admission flags; no admitted manifest or authority document was produced.',
        adoption='Root may adjudicate the 18 advisory rows; six replacements preserve all historical mathematics and add explicit current operands. Total effective IDs remain 38.')
    target = HERE / 'validation-v3.json'
    encoded = (json.dumps(output, sort_keys=True, ensure_ascii=False, indent=2) + '\n').encode()
    if target.exists():
        assert target.read_bytes() == encoded, 'Append-only output changed'
    else:
        target.write_bytes(encoded)
    print(f'{len(checks)} checks passed: current projections, immutable prior fields, serializer v4 and 36 hostile amendments.')


if __name__ == '__main__':
    main()
