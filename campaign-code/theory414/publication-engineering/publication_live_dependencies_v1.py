"""Reject stale active search dependencies before freezing publication inputs.

Historical metadata is deliberately not traversed. This guard neither refreshes
pins nor admits a changed operator; root must review a changed dependency first.
"""


def validate_live_operator_dependencies(plan):
    config = plan.read(plan.capture['current_search']['path'])
    refs = config['reviewed_frontier']['operator_dependencies']
    if type(refs) is not list or not refs:
        raise ValueError('Active reviewed operator dependency list required')
    ranking = config.get('reviewed_frontier_ranking_helper', {}).get('operator_dependency')
    refs = refs + ([ranking] if ranking is not None else [])
    native = config.get('native_composition_extension')
    native_admission = None
    if native is not None:
        native_admission = native['admission']
        plan.check(native_admission)
        admitted = plan.read(native_admission['path'])
        if (admitted.get('root_adjudicated') is not True
                or type(admitted.get('automatic_promotions')) is not int
                or admitted['automatic_promotions'] != 0
                or admitted.get('status') != 'ADMITTED-NATIVE-COMPOSITION'):
            raise ValueError('Active native component lacks an exact root admission')
        dependencies, evidence = admitted['dependencies'], admitted['evidence']
        if type(dependencies) is not list or type(evidence) is not list or not evidence:
            raise ValueError('Active native component dependency/review pins required')
        if len({ref['path'] for ref in dependencies}) != len(dependencies):
            raise ValueError('Duplicate active native component dependencies')
        refs = refs + dependencies + evidence
    unique = {}
    for ref in refs:
        if type(ref) is not dict or set(ref) != {'path','bytes','sha256'}:
            raise ValueError('Exact active operator dependency pin required')
        if type(ref['path']) is not str or type(ref['bytes']) is not int:
            raise ValueError('Invalid active dependency pin type')
        if ref['path'] in unique and unique[ref['path']] != ref:
            raise ValueError('Contradictory active pins for one live operator path')
        plan.check(ref)
        unique[ref['path']] = ref
    return dict(active_unique_dependencies=len(unique), historical_metadata_unchanged=True,
                native_component_admission_checked=native_admission,
                automatic_pin_refresh=False, automatic_promotions=0)
