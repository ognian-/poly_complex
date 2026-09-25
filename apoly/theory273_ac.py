"""A bounded, paid endpoint-alignment portfolio; no signed-orbit merging.

Each worker searches F_g(source) to the same literal positive target.  A
solution is returned through the inverse signed action, using two native
inversion blocks and the B_(g^-1) move permutation.  Every native replay is
inside the online allowance; the experiment's independent audit is separate.
"""
from __future__ import annotations

from dataclasses import asdict

import theory264_ac_receiver as ac
import theory270_ac as c2
import theory272_ac as inherited

GROUP = inherited.GROUP
IDENTITY = inherited.IDENTITY
UNSIGNED_SWAP = ((1, 0), (1, 1))
SIGNED_WORKERS = GROUP
UNSIGNED_WORKERS = (IDENTITY, UNSIGNED_SWAP) * 4
ARMS = ('C2-single', 'C2-unsigned-eight', 'C2-paid-alignment-eight')
LIMITS = ac.Limits(7, 10, 58)
NATIVE_ALLOWANCE = 8192


def inverse_element(element):
    inherited.action(ac.TARGET, element)
    p, e = element
    inv = tuple(p.index(i) for i in range(2))
    return inv, tuple(e[inv[i]] for i in range(2))


def uncorrected_move(move_id, element):
    """Native move conjugacy for B_g, not the non-equivariant F_g."""
    inherited.action(ac.TARGET, element)
    p, e = element
    move = ac.decode(move_id, ac.ORDINARY)
    row = p.index(move.i)
    if move.kind == 'invert':
        transformed = ac.Move('invert', row)
    elif move.kind == 'multiply':
        transformed = ac.Move('multiply', row, p.index(move.j), move.sign)
    else:
        generator = p.index(abs(move.letter) - 1)
        letter = (1 if move.letter > 0 else -1) * e[generator] * (generator + 1)
        transformed = ac.Move('conjugate', row, letter=letter)
    return ac.move_table(ac.ORDINARY).index(transformed)


def boundary_path(path, element):
    inherited.action(ac.TARGET, element)
    inversions = tuple(i for i, sign in enumerate(element[1]) if sign == -1)
    return inversions + tuple(uncorrected_move(move, element) for move in path) + inversions


def interior_limits(source, element, limits=LIMITS):
    ac.replay(source, (), limits=limits)
    inherited.action(ac.TARGET, element)
    q = sum(sign == -1 for sign in element[1])
    atoms = limits.max_path_length - 2*q
    work = limits.max_work - q*(sum(map(len, source)) + 2)
    if atoms < 0 or work < sum(map(len, source)):
        return None
    return ac.Limits(atoms, limits.max_total_relator_length, work)


def _one_worker(source, element, allocation, limits):
    q = sum(sign == -1 for sign in element[1])
    inner = interior_limits(source, element, limits)
    moved = inherited.action(source, element)
    inverse = inverse_element(element)
    row = {'element': element, 'inverse_element': inverse, 'transformed_source': moved,
        'worker_target': ac.TARGET, 'allocation': allocation, 'negative_rows': q,
        'boundary_atom_cost': 2*q,
        'boundary_work_cost': q*(sum(map(len, source)) + 2),
        'interior_limits': asdict(inner) if inner is not None else None,
        'interior_result': None, 'literal_certificate': None,
        'native_calls': {'search': 0, 'interior_replay': 0, 'literal_lift_replay': 0},
        'worker_source_action_evaluations': 1, 'signed_merging': False}
    if inner is None or allocation < 2*q:
        row.update(status='alignment_reserve_rejection', replay_reserve=2*q,
                   search_quota=0, native_calls_total=0, unused_allowance=allocation)
        return row
    # Interior final replay costs at most a; the actual lifted replay costs
    # a+2q.  This is computational call accounting, in addition to A/B/W.
    reserve = 2*inner.max_path_length + 2*q
    quota = max(0, allocation - reserve)
    result = inherited.search(moved, arm='C2', budget=quota, limits=inner, target=ac.TARGET)
    row.update(interior_result=result, status=result['status'], replay_reserve=reserve,
               search_quota=quota)
    row['native_calls']['search'] = result['native_calls']
    row['native_calls']['interior_replay'] = result['final_replay_native_calls']
    certificate = result['certificate']
    if certificate is not None:
        path = boundary_path(certificate['moves'], inverse)
        literal = ac.replay(source, path, target=ac.TARGET, limits=limits)
        assert literal.atomic_length == certificate['atomic_length'] + 2*q
        assert literal.peak_total_length == certificate['peak_total_length']
        assert literal.work == certificate['work'] + row['boundary_work_cost']
        row['literal_certificate'] = asdict(literal)
        row['native_calls']['literal_lift_replay'] = len(path)
    row['native_calls_total'] = sum(row['native_calls'].values())
    assert row['native_calls_total'] <= allocation
    row['unused_allowance'] = allocation - row['native_calls_total']
    return row


def run_arm(source, *, arm='C2-single', allowance=NATIVE_ALLOWANCE,
            limits=LIMITS, target=ac.TARGET):
    """Fixed call ceilings, not padded equal consumption after early success.

Workers do not share state, transitions or unused allowances. All eight are
run, including duplicates, and all alternate literal certificates are kept.
No boundary cancellation, cap adaptation or outcome-dependent scheduling.
"""
    if arm not in ARMS:
        raise ac.GuardError('unknown frozen arm')
    if type(allowance) is not int or allowance < 0:
        raise ac.GuardError('literal nonnegative native allowance required')
    ac.replay(source, (), limits=limits)
    ac.validate_state(target, ac.ORDINARY)
    if target != ac.TARGET:
        raise ac.GuardError('this alignment portfolio requires the literal positive ordered target')
    assert c2.rho(target) == target
    if arm == 'C2-single':
        quota = max(0, allowance - limits.max_path_length)
        result = inherited.search(source, arm='C2', budget=quota, limits=limits, target=target)
        worker = {'element': IDENTITY, 'inverse_element': IDENTITY,
            'transformed_source': source, 'worker_target': target,
            'allocation': allowance, 'negative_rows': 0, 'boundary_atom_cost': 0,
            'boundary_work_cost': 0, 'interior_limits': asdict(limits),
            'interior_result': result, 'literal_certificate': result['certificate'],
            'status': result['status'], 'replay_reserve': limits.max_path_length,
            'search_quota': quota, 'worker_source_action_evaluations': 0,
            'signed_merging': False,
            'native_calls': {'search': result['native_calls'],
                'interior_replay': result['final_replay_native_calls'], 'literal_lift_replay': 0}}
        worker['native_calls_total'] = sum(worker['native_calls'].values())
        worker['unused_allowance'] = allowance - worker['native_calls_total']
        workers = [worker]
    else:
        elements = UNSIGNED_WORKERS if arm == 'C2-unsigned-eight' else SIGNED_WORKERS
        allocations = tuple(allowance//8 + int(i < allowance % 8) for i in range(8))
        workers = [_one_worker(source, element, allocations[i], limits)
                   for i, element in enumerate(elements)]
    certificates = [{'worker_index': i, 'certificate': worker['literal_certificate']}
                    for i, worker in enumerate(workers) if worker['literal_certificate'] is not None]
    selected = min(certificates, key=lambda item: (
        item['certificate']['atomic_length'], item['certificate']['work'],
        item['certificate']['peak_total_length'], item['certificate']['moves'], item['worker_index'])) \
        if certificates else None
    native = {key: sum(worker['native_calls'][key] for worker in workers)
              for key in ('search', 'interior_replay', 'literal_lift_replay')}
    total = sum(native.values())
    assert total <= allowance
    # Only an identity worker's full-cap queue exhaustion certifies bounded
    # infeasibility of the original query. Reduced signed caps never do.
    identity_exhausted = any(worker['element'] == IDENTITY
        and worker['interior_limits'] == asdict(limits)
        and worker['status'] == 'capped_infeasible' for worker in workers)
    return {'arm': arm, 'source': source, 'target': target, 'limits': asdict(limits),
        'native_allowance': allowance, 'native_calls': native, 'native_calls_total': total,
        'unused_allowance': allowance-total, 'workers': workers,
        'certificates': certificates, 'selected_certificate': selected,
        'status': 'found' if certificates else ('capped_infeasible' if identity_exhausted else 'budget_stop'),
        'all_alternate_literal_paths_retained': True,
        'signed_orbit_merging': False, 'state_merging_group': 'target-fixed unsigned C2 only',
        'source_action_evaluations': sum(w['worker_source_action_evaluations'] for w in workers),
        'source_action_input_letters': sum(w['worker_source_action_evaluations'] for w in workers)
                                      * sum(map(len, source)),
        'canonicalizations': sum(w['interior_result']['canonicalizations'] for w in workers
                                if w['interior_result'] is not None),
        'no_padding_no_reallocation_no_cancellation': True, 'automatic_promotions': 0}
