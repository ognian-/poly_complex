"""Opt-in exact literal closure checks. No proof discovery or authority mutation.

The trusted boundary is a root decision AND a pinned independent mathematical
review. This module validates identity, conservation and dependency integrity;
it cannot establish the asserted mathematics by parsing its own receipt.
"""
from copy import deepcopy


def need(ok, why):
    if not ok:
        raise ValueError(why)


def zero(value, label):
    need(type(value.get('automatic_promotions')) is int and value['automatic_promotions'] == 0,
         label + ': automatic promotion boundary')


def pairs(rows, label, records=True):
    need(type(rows) is list, label + ': expected list')
    need(all(type(r) is dict for r in rows) if records else all(type(r) in (list, tuple) and len(r) == 2 for r in rows), label + ': malformed pair row')
    values = [(r['commitment_id'], r['facet_id']) if records else tuple(r) for r in rows]
    need(all(len(p) == 2 and all(type(v) is str and v for v in p) for p in values), label + ': malformed pair')
    need(len(values) == len(set(values)), label + ': duplicate binding')
    return set(values)


def pointer(document, path):
    need(type(path) is str and path.startswith('/'), 'Literal JSON pointer required')
    value = document
    for component in path[1:].split('/'):
        component = component.replace('~1', '/').replace('~0', '~')
        value = value[int(component)] if isinstance(value, list) else value[component]
    return value


LITERAL_FIELDS = {
    'literal_facet_question': 'literal_facet_question',
    'literal_completion_test': 'literal_completion_test',
    'literal_guards': 'guards',
}
REVIEW_FIELDS = ('commitment_id', 'facet_id', 'literal_reference', 'literal_facet_question',
                 'literal_completion_test', 'literal_guards', 'proof_evidence',
                 'dependency_evidence', 'reopening_conditions', 'record_ids',
                 'full_literal_predicate_proved', 'full_parent_closed')


def validate_admission(decisions, selected_ref, opening_ref, read, check):
    """Read exact pins through caller IO, including an in-memory publication plan."""
    count = decisions['new_whole_binding_closures']
    need(type(count) is int and count >= 0, 'Invalid whole-binding closure count')
    need(type(decisions['new_exact_local_discharges']) is int and
         decisions['new_exact_local_discharges'] == count, 'Exact discharge/whole-binding counts differ')
    ref = decisions.get('binding_completion_admission')
    if count == 0:
        need(ref is None, 'Zero-discharge decision cannot hide an admission')
        return None
    need(type(ref) is dict, 'Nonzero discharge requires explicit root admission pin')
    check(ref)
    admission = read(ref['path'])
    need(admission['schema'] == 'Theory421ExactBindingCompletionAdmission-v1', 'Unknown exact completion schema')
    zero(admission, 'Root completion admission')
    need(admission['root_adjudicated'] is True and admission['adjudicated_by'] == 'root', 'Root admission absent')
    need(admission['full_parent_closed'] is False and admission['all_broad_original_parents_pending'] is True,
         'Local completion cannot close a broad parent')
    need(admission['selected_records'] == selected_ref and admission['opening_operative_view'] == opening_ref,
         'Completion selected/opening receiver pin differs')
    for key in ('selected_records', 'opening_operative_view', 'literal_questions', 'independent_review'):
        check(admission[key])
    opening = read(opening_ref['path'])
    operative = pairs(opening['operative_pairs'], 'Opening operative', False)
    rows = admission['completed_bindings']
    closed = pairs(rows, 'New completed')
    need(len(closed) == count and closed <= operative, 'Unregistered, already completed or count-mismatched closure')
    selected = read(selected_ref['path'])
    record_ids = {r['id'] for r in selected['records']}
    literal_document = read(admission['literal_questions']['path'])
    review = read(admission['independent_review']['path'])
    zero(review, 'Independent literal review')
    need(review['status'] == 'PASS-ADVISORY' and review['independent_of_primary'] is True and
         review['recommendation'] == 'ACCEPT-EXACT-LITERAL-BINDINGS', 'Fresh independent full-predicate review absent')
    need(review['selected_records'] == selected_ref and review['opening_operative_view'] == opening_ref and
         review['literal_questions'] == admission['literal_questions'], 'Independent review pin scope differs')
    need(review['broad_parent_closures'] == 0 and type(review['broad_parent_closures']) is int,
         'Independent review attempts broad closure')
    reviewed = review['accepted_bindings']
    need(pairs(reviewed, 'Independent accepted') == closed, 'Independent accepted binding set differs')
    bypair = {(r['commitment_id'], r['facet_id']): r for r in reviewed}
    for row in rows:
        pair = row['commitment_id'], row['facet_id']
        lr = row['literal_reference']
        need({k: lr[k] for k in ('path', 'bytes', 'sha256')} == admission['literal_questions'],
             'Literal row points to another document')
        check(lr)
        original = pointer(literal_document, lr['json_pointer'])
        need((original['commitment_id'], original['facet_id']) == pair, 'Different original literal binding')
        for current, frozen in LITERAL_FIELDS.items():
            need(row[current] == original[frozen], 'Changed original literal operand: ' + current)
        need(row['full_literal_predicate_proved'] is True and row['full_parent_closed'] is False,
             'A partial result cannot complete the exact binding')
        need(type(row['record_ids']) is list and row['record_ids'] and
             len(row['record_ids']) == len(set(row['record_ids'])) and set(row['record_ids']) <= record_ids,
             'Completion producer must be a current selected record')
        for key in ('proof_evidence', 'dependency_evidence'):
            need(type(row[key]) is list and row[key], 'Missing pinned ' + key)
            for evidence in row[key]:
                check(evidence)
        need(type(row['reopening_conditions']) is list and row['reopening_conditions'] and
             all(type(v) is str and v.strip() for v in row['reopening_conditions']), 'Missing reopening conditions')
        independent = bypair[pair]
        need(all(independent[k] == row[k] for k in REVIEW_FIELDS), 'Independent mathematical scope differs')
    return admission


def expected_lifecycle(old_rows, admission):
    """Append reviewed records verbatim; never silently remove or reopen a prefix."""
    rows = [] if admission is None else admission['completed_bindings']
    need(not (pairs(old_rows, 'Old completed') & pairs(rows, 'New completed')), 'Completed prefix overlap')
    return deepcopy(old_rows) + deepcopy(rows)


def validate_lifecycle(old_rows, new_rows, admission):
    need(new_rows == expected_lifecycle(old_rows, admission), 'Completed evidence prefix or authorized append differs')
    return pairs(new_rows, 'Current completed')


def validate_residuals(residual, opening_pairs, closed_pairs):
    remaining = opening_pairs - closed_pairs
    touched = set()
    for record_id, target in residual['residual_targets'].items():
        need(target.get('full_parent_closed') is False and not target.get('new_pending_records'),
             'Residual changes broad parent or pending-record policy')
        for key in ('existing_bindings', 'cross_line_guard_bindings'):
            touched |= pairs(target.get(key, []), record_id + '/' + key)
    need(touched <= remaining, 'Surviving residual still uses a discharged or unregistered binding')
    return remaining


def exact_partition(old_lifecycle, lifecycle, opening, successor, local, review, residual):
    """Exact set partition; source pins and root admission checked separately."""
    for label, value in [('old lifecycle', old_lifecycle), ('lifecycle', lifecycle), ('opening', opening),
                         ('successor', successor), ('local', local), ('review', review), ('residual', residual)]:
        zero(value, label)
    old, now = old_lifecycle['completed_bindings'], lifecycle['completed_bindings']
    need(now[:len(old)] == old, 'Completed evidence prefix changed')
    previous, completed = pairs(old, 'Old completed'), pairs(now, 'Completed')
    additions = now[len(old):]
    new = pairs(additions, 'Additions')
    need(local['completed_bindings'] == additions, 'Local root completion differs from exact appended rows')
    need(local['new_whole_binding_closures'] == len(new), 'Local closure count differs')
    need(lifecycle['adjudicated_by'] == 'root' and lifecycle['all_broad_original_parents_pending'] is True,
         'Lifecycle authority/parent boundary')
    need(lifecycle['preserve_all_historical_contexts'] is True and lifecycle['operative_exclusions_are_exact_completed_bindings'] is True,
         'Lifecycle context conservation')
    need(local['root_adjudicated'] is True and local['adjudicated_by'] == 'root' and
         local['full_parent_closed'] is False and local['remaining_broader_questions_retained'] is True,
         'Local root authority/parent boundary')
    if new:
        need(review['recommendation'] == 'ACCEPT-EXACT-LITERAL-BINDINGS' and review['independent_of_primary'] is True,
             'Independent exact closure review required')
        need(pairs(review['accepted_bindings'], 'Review accepted') == new, 'Independent closure identities differ')
        need(review['broad_parent_closures'] == 0 and local.get('binding_completion_admission'), 'Unadmitted parent/local closure')
        need(local['record_ids'] == sorted({rid for row in additions for rid in row['record_ids']}), 'Producer identities differ')
    else:
        need(local['record_ids'] == [] and review['recommendation'] == 'PRESERVE-EXACT-COMPLETED-PREFIX' and
             review['bindings'] == [] and review['record_ids'] == [] and review['new_producers'] == [], 'Zero-discharge review differs')
        need(review['new_whole_binding_closures'] == review['broad_parent_closures'] == 0, 'Zero-discharge authority differs')
    need(review['completed_prefix_exactly_preserved'] is True and review['do_not_rewrite_historical_record_or_contexts'] is True and
         review['preserve_completed_binding_as_input_and_reopen_after_dependency_change'] is True, 'Independent preservation boundary')
    historical = pairs(opening['all_historical_pairs'], 'Historical', False)
    opening_pending = pairs(opening['operative_pairs'], 'Opening pending', False)
    need(successor['all_historical_pairs'] == opening['all_historical_pairs'], 'Historical pair order/content changed')
    need(pairs(opening['completed_local_pairs'], 'Opening completed', False) == previous, 'Opening completed partition differs')
    need(opening_pending == historical - previous and new <= opening_pending, 'Opening partition or new closure differs')
    pending = pairs(successor['operative_pairs'], 'Successor pending', False)
    need(pairs(successor['completed_local_pairs'], 'Successor completed', False) == completed and
         pending == historical - completed == opening_pending - new, 'Unauthorized dropped/reopened binding')
    for view in (opening, successor):
        need(view['historical_contexts_preserved'] is True and view['scoped_results_are_inputs'] is True, 'View boundary')
    need(not successor['pending_record_ids'], 'Companion pending facets require separate policy')
    need(residual['root_adjudicated'] is True and residual['residual_targets'], 'Root residual authority absent')
    validate_residuals(residual, opening_pending, new)
    need(local['old_completed_inputs'] == review['old_completed_inputs'] == len(previous), 'Old completed count differs')
    need(local['new_completed_inputs'] == review['total_completed_inputs'] == len(completed), 'New completed count differs')
    need(local['prospective_binding_investigations'] == len(opening_pending), 'Opening investigation count differs')
    return dict(parents=len({p for p, _ in historical}), facets=len({f for _, f in pending}), bindings=len(pending),
                completed_inputs=len(completed), new_whole_binding_closures=len(new))
