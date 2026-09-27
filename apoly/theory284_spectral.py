"""Exact free-word reconstruction of delayed framed responses, with safe pruning."""
from collections import defaultdict
from pathlib import Path
import hashlib
import json
from theory283_spectral import delta, reduce_word

ROOT = Path(__file__).resolve().parents[1]


def first_response(m, c=1, phase=1):
    if type(m) is not int or m < 0:
        raise ValueError('m must be a nonnegative integer')
    if type(c) is not int or c <= 0:
        raise ValueError('c must be a positive integer')
    if type(phase) is not int or phase not in (-1, 1):
        raise ValueError('finite companion phase must be +1 or -1')
    n = m // 2 + 1
    return n, phase * c * (-n if m % 2 else 4*n*(2*n-1))


def moment12(m, n, c=1, phase=1):
    """Expand actual matrix words, discard only impossible remaining x exponent.

    A path currently in slot0 needs net +m from future U's to end in slot1;
    one in slot1 needs net0. Remaining L degree is <=2r-1 or <=2r.
    This necessary identity condition prunes but does not compute any traces.
    """
    first_response(m, c, phase)
    if type(n) is not int or n < 0:
        raise ValueError('n must be a nonnegative integer')
    D, _, _, _ = delta(c, m, phase)
    states = {(0, ()): 1}
    max_states = 1
    transitions = 0
    for step in range(n):
        rem = n-step-1
        out = defaultdict(int)
        for (slot, word), value in states.items():
            for target in (0, 1):
                bound = 2*rem-(1 if target == 0 else 0)
                if bound < 0:
                    continue
                for tail, coefficient in D[slot][target].items():
                    transitions += 1
                    w = reduce_word(word+tail)
                    exponent = sum(1 if x == 1 else -1 if x == -1 else 0 for x in w)
                    if abs(exponent+(m if target == 0 else 0)) <= bound:
                        out[target, w] += value*coefficient
        states = {key: value for key, value in out.items() if value}
        max_states = max(max_states, len(states))
    return states.get((1, ()), 0), {'transitions': transitions, 'max_states': max_states}


def main():
    # Execute the entire declared m/order grid, using a mathematical necessary
    # pruning criterion; resource accounting remains in the receipt.
    rows = []
    total = 0
    for c in (1, 2):
        for m in range(11):
            N, value = first_response(m, c)
            for n in range(7):
                observed, cost = moment12(m, n, c)
                if n < N:
                    assert observed == 0, (m, n, observed)
                elif n == N:
                    assert observed == value, (m, n, observed, value)
                # -U changes every 1->2 path sign, proven by alternating
                # transitions. A second literal expansion tests selected rows.
                sign_test = n <= N
                if sign_test:
                    neg, negcost = moment12(m, n, c, -1)
                    assert neg == -observed
                    total += negcost['transitions']
                total += cost['transitions']
                rows.append(dict(c=c, m=m, order=n, value=observed,
                                 first_order=N, sign_reconstructed=sign_test, **cost))
            print(json.dumps({'c': c, 'm': m, 'first_order': N, 'first_response': value}), flush=True)
    # Independent unpruned reconstruction on a bounded small grid.
    from theory283_spectral import mm
    checks = 0
    for m in range(4):
        D, _, _, _ = delta(1, m)
        P = [[{(): 1}, {}], [{}, {(): 1}]]
        for n in range(4):
            assert P[0][1].get((), 0) == moment12(m, n)[0]
            checks += 1
            if n < 3:
                P = mm(P, D)
    hostile = 0
    for args in [(True, 1, 1), (-1, 1, 1), (1, True, 1), (1, 0, 1), (1, 1, True)]:
        try:
            first_response(*args)
        except ValueError:
            hostile += 1
        else:
            raise AssertionError('literal guard failed')
    out = dict(schema='Theory284FramedDepth-v1', automatic_promotions=0,
               proof='theory284-spectral.md', design='theory284-spectral-design.md',
               rows=rows, exact_rows=len(rows), unpruned_checks=checks,
               hostile_rejections=hostile, transitions=total,
               analytic_authority='written all-m/functional-calculus proof, not finite extrapolation')
    out['pins'] = [{'path': p, 'sha256': hashlib.sha256((ROOT/p).read_bytes()).hexdigest()}
                   for p in [out['proof'], out['design'], 'apoly/theory284_spectral.py']]
    path = ROOT/'theory284-spectral.json'
    if path.exists():
        raise RuntimeError('Receipt already exists; preserve and append a new attempt')
    path.write_text(json.dumps(out, indent=2, sort_keys=True)+'\n')


if __name__ == '__main__':
    main()
