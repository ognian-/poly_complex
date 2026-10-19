"""Version435 read-only retrieval with explicitly admitted receiver projections.

Absent current receiver fields preserve the historical receiver without inference.
Original and actual receiver projections require separate explicit admissions.
Historical frontend and record bytes remain unchanged.

Read-only retrieval with mandatory root-admitted current receiver corrections.

Written maps and source-scoped applications retain their declared authority.
This module executes no mathematical construction and performs no promotion.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import os

ROOT = next(p for p in Path(__file__).resolve().parents
            if (p / "apoly").is_dir() and (p / "search-current.json").is_file())


def canonical(value):
    return json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(',', ':'), allow_nan=False).encode()


def checked_read(root, ref):
    if type(ref) is not dict or type(ref.get('path')) is not str:
        raise ValueError('Explicit evidence pin required')
    literal = ref['path']
    resolved_root = os.path.realpath(root)
    path = os.path.realpath(os.path.join(resolved_root, literal))
    if (os.path.isabs(literal) or not path.startswith(resolved_root.rstrip(os.sep) + os.sep)
            or not os.path.isfile(path)):
        raise ValueError('Evidence must be a contained repository file')
    with open(path, "rb") as stream:
        raw = stream.read()
    if (type(ref.get('bytes')) is not int or len(raw) != ref['bytes']
            or sha256(raw).hexdigest() != ref.get('sha256')):
        raise ValueError('Changed reviewed evidence: ' + ref['path'])
    return raw


class QualifiedReviewedFrontier:
    """A bounded owner with full pin checks and permanent rejection after change."""

    def __init__(self, configuration, *, root=ROOT):
        self.root = Path(root).resolve()
        self.poisoned = False
        self.closed = False
        self._configuration = canonical(configuration)
        self._code = Path(__file__).read_bytes()
        self._callables = self._callable_seals()
        try:
            spec = configuration['reviewed_frontier']
            if (spec['automatic_promotions'] != 0 or spec['native_execution'] is not False
                    or spec['entrypoint'] != 'apoly/reviewed_frontier_qualified_435.py'):
                raise ValueError('Invalid reviewed-frontier authority boundary')
            self._manifest_ref = spec['manifest']
            self._manifest_raw = checked_read(self.root, self._manifest_ref)
            manifest = json.loads(self._manifest_raw)
            if (manifest['schema'] != 'ReviewedFrontierManifest-v1'
                    or manifest['automatic_promotions'] != 0):
                raise ValueError('Unreviewed frontier manifest')
            self._pins = list(spec.get('operator_dependencies', []))
            self._records = []
            # Only identical pins share one initial check. The full distinct set
            # is reread by verify before construction returns and around queries.
            # No cached file contents, mtimes or persisted validity are trusted.
            initial_evidence = {}
            def check_initial_evidence(ref):
                key = canonical(ref)
                name = ref.get('path') if type(ref) is dict else None
                if name in initial_evidence:
                    if initial_evidence[name] != key:
                        raise ValueError('Conflicting evidence pins: ' + str(name))
                    return
                checked_read(self.root, ref)
                initial_evidence[name] = key
            for library in manifest['libraries']:
                admission_raw = checked_read(self.root, library['admission'])
                admission = json.loads(admission_raw)
                if (admission['schema'] != 'ReviewedFrontierAdmission-v1'
                        or admission['adjudicated_by'] != 'root'
                        or admission['automatic_promotions'] != 0
                        or admission['status'] != 'ADMITTED-SCOPED-WITH-GUARDS'):
                    raise ValueError('Missing root receiver-local admission')
                records_raw = checked_read(self.root, library['records'])
                records = json.loads(records_raw)
                if records['schema'] != 'ReviewedFrontierRecords-v1':
                    raise ValueError('Invalid reviewed record schema')
                accepted = {r['id']: r for r in admission['decisions']}
                if len(accepted) != len(admission['decisions']):
                    raise ValueError('Duplicate admission address')
                self._pins.extend([library['admission'], library['records']])
                for row in records['records']:
                    if (row['id'] not in accepted
                            or sha256(canonical(row)).hexdigest() != accepted[row['id']]['record_sha256']
                            or row['automatic_promotions'] != 0
                            or row['semantic_executable'] is not False
                            or row['full_parent_closed'] is not False
                            or row['native_ports'] != 0):
                        raise ValueError('Record exceeds its exact root admission')
                    for pin in row['evidence']:
                        check_initial_evidence(pin)
                        self._pins.append(pin)
                    self._records.append(row)
                if {r['id'] for r in records['records']} != set(accepted):
                    raise ValueError('Admission/record address mismatch')
            if len({r['id'] for r in self._records}) != len(self._records):
                raise ValueError('Duplicate cumulative frontier address')
            qref = spec['current_receiver_qualifications']
            qdoc = json.loads(checked_read(self.root, qref))
            if (qdoc.get('schema') != 'ReviewedRecordReceiverQualifications-v1'
                    or qdoc.get('adjudicated_by') != 'root'
                    or qdoc.get('root_adjudicated') is not True
                    or type(qdoc.get('automatic_promotions')) is not int
                    or qdoc['automatic_promotions'] != 0):
                raise ValueError('Current record qualifications require root admission')
            # Compact append-only root corrections; the large inherited document
            # remains an immutable pinned input. Only explicitly named IDs replace.
            merged = {q['record_id']: q for q in qdoc['qualifications']}
            if len(merged) != len(qdoc['qualifications']):
                raise ValueError('Duplicate inherited receiver qualification')
            for overlay_ref in spec.get('qualification_overlays', []):
                overlay = json.loads(checked_read(self.root, overlay_ref))
                if (overlay.get('schema') != 'ReviewedRecordQualificationOverlay-v1'
                        or overlay.get('adjudicated_by') != 'root'
                        or overlay.get('root_adjudicated') is not True
                        or type(overlay.get('automatic_promotions')) is not int
                        or overlay['automatic_promotions'] != 0):
                    raise ValueError('Qualification overlay lacks exact root admission')
                rows = overlay['qualifications']
                ids = [q['record_id'] for q in rows]
                replaced = overlay['replaces_record_ids']
                if (len(ids) != len(set(ids)) or len(replaced) != len(set(replaced))
                        or set(replaced) != set(ids).intersection(merged)):
                    raise ValueError('Overlay replacement IDs are not explicit and exact')
                merged.update({q['record_id']: q for q in rows})
                self._pins.append(overlay_ref)
            qdoc = dict(qdoc, qualifications=list(merged.values()))
            self._qualifications = {q['record_id']: q for q in qdoc['qualifications']}
            required = spec['required_qualification_record_ids']
            if (type(required) is not list or len(required) != len(set(required))
                    or set(required) != set(self._qualifications)
                    or len(self._qualifications) != len(qdoc['qualifications'])):
                raise ValueError('Missing or duplicate required current record qualification')
            byid = {r['id']: r for r in self._records}
            for ident, qualification in self._qualifications.items():
                if (ident not in byid
                        or sha256(canonical(byid[ident])).hexdigest() != qualification['historical_record_sha256']
                        or type(qualification.get('current_statement')) is not str
                        or not qualification['current_statement'].strip()
                        or type(qualification.get('current_guards')) is not list
                        or not qualification['current_guards']
                        or any(type(g) is not str or not g.strip() for g in qualification['current_guards'])
                        or qualification.get('native_execution') is not False
                        or type(qualification.get('automatic_promotions')) is not int
                        or qualification['automatic_promotions'] != 0):
                    raise ValueError('Invalid or stale current record qualification: ' + ident)
                for field in ('current_actual_receiver', 'current_original_receiver'):
                    if field in qualification and (type(qualification[field]) is not str
                            or not qualification[field].strip()):
                        raise ValueError('Invalid explicit receiver projection: ' + ident)
                if ('retained_residual' in qualification and
                        (type(qualification['retained_residual']) is not str
                         or not qualification['retained_residual'].strip())):
                    raise ValueError('Invalid current residual qualification: ' + ident)
                if ('current_remaining_operand' in qualification and
                        (type(qualification['current_remaining_operand']) is not str
                         or not qualification['current_remaining_operand'].strip())):
                    raise ValueError('Invalid current remaining operand qualification: ' + ident)
                if ('current_next_exact_test' in qualification and
                        (type(qualification['current_next_exact_test']) is not str
                         or not qualification['current_next_exact_test'].strip())):
                    raise ValueError('Invalid current next exact test qualification: ' + ident)
                if 'current_local_status' in qualification:
                    completed = qualification.get('completed_local_bindings')
                    if (qualification['current_local_status'] != 'completed-local-test'
                            or type(completed) is not list or not completed
                            or any(type(b) is not dict or set(b) != {'commitment_id', 'facet_id'}
                                   or any(type(v) is not str or not v.strip() for v in b.values())
                                   or b['facet_id'] != ident for b in completed)
                            or len({(b['commitment_id'], b['facet_id']) for b in completed}) != len(completed)):
                        raise ValueError('Invalid exact local completion: ' + ident)
                for evidence in qualification['evidence']:
                    check_initial_evidence(evidence)
                    self._pins.append(evidence)
            self._pins.append(qref)
            self._pins = list({canonical(p): p for p in self._pins}.values())
            self._record_seal = sha256(canonical(self._records)).hexdigest()
            self._policy_seal = sha256(self._policy_bytes()).hexdigest()
            self.verify()
        except Exception:
            self.poisoned = True
            raise

    @staticmethod
    def _callable_seals():
        def token(name, value):
            return (name, id(value), id(value.__code__), value.__code__,
                    repr(value.__defaults__), repr(value.__kwdefaults__),
                    repr(tuple(cell.cell_contents for cell in (value.__closure__ or ()))))
        values = [(name, value.__func__ if isinstance(value, staticmethod) else value)
                  for name, value in sorted(QualifiedReviewedFrontier.__dict__.items())]
        return tuple(token(name, value) for name, value in values if hasattr(value, '__code__')) + tuple(
            token(name, value) for name, value in [('canonical', canonical), ('checked_read', checked_read)])

    def _policy_bytes(self):
        return canonical(dict(root=str(self.root), configuration=self._configuration.decode(),
                              manifest=self._manifest_ref, manifest_raw=self._manifest_raw.decode(),
                              pins=self._pins, record_seal=self._record_seal,
                              qualifications=self._qualifications,
                              implementation_sha256=sha256(self._code).hexdigest()))

    def verify(self):
        if self.poisoned or self.closed:
            raise ValueError('Reviewed frontier owner is closed or permanently rejected')
        try:
            if (Path(__file__).read_bytes() != self._code
                    or self._callable_seals() != self._callables
                    or sha256(self._policy_bytes()).hexdigest() != self._policy_seal
                    or sha256(canonical(self._records)).hexdigest() != self._record_seal):
                raise ValueError('Changed reviewed implementation, callable or record policy')
            if checked_read(self.root, self._manifest_ref) != self._manifest_raw:
                raise ValueError('Changed reviewed manifest')
            for pin in self._pins:
                checked_read(self.root, pin)
        except Exception:
            self.poisoned = True
            raise

    def current_view(self, row):
        qualification = self._qualifications.get(row['id'])
        result = json.loads(canonical(row))
        if qualification is not None:
            for field in ('actual_receiver', 'original_receiver'):
                current = 'current_' + field
                if current in qualification:
                    result['historical_' + field] = result.get(field)
                    result[field] = qualification[current]
            result['historical_statement'] = result['statement']
            result['historical_guards'] = result['guards']
            result['statement'] = qualification['current_statement']
            result['guards'] = list(qualification['current_guards'])
            if ('current_remaining_operand' in qualification
                    or 'retained_residual' in qualification):
                result['historical_remaining_operand'] = result.get('remaining_operand')
                result['remaining_operand'] = qualification.get(
                    'current_remaining_operand', qualification.get('retained_residual'))
            if 'current_next_exact_test' in qualification:
                result['historical_next_exact_test'] = result.get('next_exact_test')
                result['next_exact_test'] = qualification['current_next_exact_test']
            if 'current_local_status' in qualification:
                result['current_local_status'] = qualification['current_local_status']
                result['completed_local_bindings'] = json.loads(canonical(qualification['completed_local_bindings']))
                result['historical_record_kind'] = result['record_kind']
                result['historical_status'] = result.get('status')
                result['historical_original_completion_tests_pending'] = result.get('original_completion_tests_pending')
                result['status'] = 'completed-local-test'
                result['original_completion_tests_pending'] = False
                result['broader_original_parents_pending'] = True
                result['historical_pending_status_requires_current_qualification'] = True
            result['current_receiver_qualification'] = json.loads(canonical(qualification))
            result['record_representation'] = 'current-qualified-view; original bytes bound by historical_record_sha256'
        return result

    def info(self):
        self.verify()
        result = dict(schema='ReviewedFrontierInfo-v2', records=len(self._records),
                      ids=[r['id'] for r in self._records],
                      manifest=json.loads(canonical(self._manifest_ref)),
                      current_qualified_record_ids=sorted(self._qualifications),
                      locally_completed_historical_question_ids=sorted(
                          ident for ident, q in self._qualifications.items()
                          if q.get('current_local_status') == 'completed-local-test'),
                      native_execution=False, automatic_promotions=0,
                      authority='Exact root-reviewed records; every written/source/candidate guard is retained.')
        self.verify()
        return result

    def query(self, question, limit=4):
        self.verify()
        if type(question) is not str or not question.strip() or len(question) > 4096:
            raise ValueError('Supply a nonempty question of at most4096 characters')
        if type(limit) is not int or not 1 <= limit <= 16:
            raise ValueError('Display limit must be an integer1..16')
        terms = set(re.findall(r'[a-z0-9]+', question.casefold()))
        matches = []
        for row in self._records:
            row = self.current_view(row)
            exact = question in [row['id'], *row['parents']]
            words = set(re.findall(r'[a-z0-9]+', canonical(row).decode().casefold()))
            overlap = sorted(terms & words)
            if not exact and not overlap:
                continue
            matches.append(dict(id=row['id'], exact_address=exact,
                                score=1000 * exact + len(overlap), shared_terms=overlap,
                                _record_id=row['id']))
        matches.sort(key=lambda x: (-x['score'], x['id']))
        byid = {r['id']: r for r in self._records}
        displayed = []
        for match in matches[:limit]:
            selected = dict(match)
            selected['record'] = self.current_view(byid[selected.pop('_record_id')])
            displayed.append(selected)
        result = dict(schema='ReviewedFrontierQuery-v2', query=question,
                      library_records=len(self._records), eligible_records=len(matches),
                      matches=displayed, full_eligible_order=[r['id'] for r in matches],
                      ranking='Exact record/parent address then literal token overlap, deterministic ID ties.',
                      empty_result_bound='This frozen written library, literal query and display cap only.',
                      native_input_inferred=False, native_checker_calls=0, Source_instances=0,
                      receiver_scope_binding=False, Source_receiver_scope_applies_to_this_arm=False,
                      automatic_promotions=0, atlas_mutations=0)
        self.verify()
        return result

    def get(self, identifier):
        """Retrieve one literal record ID with the full unchanged verification boundary."""
        self.verify()
        if type(identifier) is not str or not identifier.strip() or len(identifier) > 4096:
            raise ValueError('Supply a nonempty literal record ID of at most4096 characters')
        selected = next((row for row in self._records if row['id'] == identifier), None)
        result = dict(schema='ReviewedFrontierExactRecord-v1', identifier=identifier,
                      found=selected is not None,
                      record=self.current_view(selected) if selected is not None else None,
                      library_records=len(self._records),
                      lookup='Literal record ID only; parent and token discovery use query.',
                      absence_bound='This exact ID in the frozen reviewed written library only.',
                      native_input_inferred=False, native_checker_calls=0, Source_instances=0,
                      receiver_scope_binding=False, Source_receiver_scope_applies_to_this_arm=False,
                      automatic_promotions=0, atlas_mutations=0)
        self.verify()
        return result

    def close(self):
        self.closed = True


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--config', default=str(ROOT / 'search-current.json'))
    sub = parser.add_subparsers(dest='command', required=True)
    sub.add_parser('info')
    exact = sub.add_parser('get')
    exact.add_argument('identifier')
    q = sub.add_parser('query')
    q.add_argument('question')
    q.add_argument('--limit', type=int, default=4)
    args = parser.parse_args()
    owner = QualifiedReviewedFrontier(json.loads(Path(args.config).read_text()))
    try:
        result = (owner.info() if args.command == 'info' else owner.get(args.identifier)
                  if args.command == 'get' else owner.query(args.question, args.limit))
        owner.verify()
        print(json.dumps(result, ensure_ascii=False, sort_keys=True, indent=2, allow_nan=False))
    finally:
        owner.close()


if __name__ == '__main__':
    main()
