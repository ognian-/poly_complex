"""Check the selected independent partition review before immutable publication."""
from review_count_view_v2 import review_count_view


def validate_selected_binding_review(plan, decisions):
    ref = decisions['local_binding_independent_review']
    plan.check(ref)
    opening = plan.read(plan.capture['execution_scope']['path'])['operative_binding_view']
    selected = plan.pin(plan.selected_path)
    review = plan.read(ref['path'])
    viewed, projection = review_count_view(
        review, ref, opening, selected, plan.read, plan.pin)
    if viewed['new_whole_binding_closures'] != decisions['new_whole_binding_closures']:
        raise ValueError('Selected independent review and root closure decision differ')
    return projection
