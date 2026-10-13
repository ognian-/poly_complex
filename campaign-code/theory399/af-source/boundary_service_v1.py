"""Strict finite-cylinder checks on the changed boundary-times-actual-AF receiver.

This is a separately callable exact service, not a native construction of the
original physical/core adapter. Infinite assertions require the written proof.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
import argparse
import json

LETTERS = "aAbB"
INV = dict(zip(LETTERS, "AaBb"))


def reduce_word(word):
    stack = []
    for letter in word:
        if stack and stack[-1] == INV[letter]:
            stack.pop()
        else:
            stack.append(letter)
    return ''.join(stack)


def inverse(word):
    return ''.join(INV[c] for c in word[::-1])


def words(depth):
    if depth == 0:
        yield ''
        return
    for w in words(depth - 1):
        for c in LETTERS:
            if not w or w[-1] != INV[c]:
                yield w + c


def cylinder_mass(w):
    return Q(1) if not w else Q(1, 4 * 3 ** (len(w) - 1))


def common_prefix(g, x):
    k = 0
    for a, b in zip(g, x):
        if a != b:
            break
        k += 1
    return k


def derivative(g, x):
    # Convention: r_g = d(g_*nu)/dnu at the TARGET x.
    return Q(3) ** (2 * common_prefix(g, x) - len(g))


def prefix_law(x, n):
    return Counter({x[:j]: Q(1, n) for j in range(n)})


def translated_law(g, law):
    out = Counter()
    for w, p in law.items():
        out[reduce_word(g + w)] += p
    return out


def l1(a, b):
    return sum(abs(a.get(w, 0) - b.get(w, 0)) for w in a.keys() | b.keys())


def check_request(p):
    required = {'schema', 'receiver', 'word', 'prefix_length', 'cylinder', 'density_convention'}
    if type(p) is not dict or set(p) != required:
        raise ValueError('Exact boundary request fields required')
    if p['schema'] != 'Theory399BoundaryAFRequest-v1' or p['receiver'] != 'boundary-F2-times-actual-PF-AF':
        raise ValueError('Changed boundary receiver required')
    if p['density_convention'] != 'pushforward-at-target':
        raise ValueError('Radon-Nikodym orientation must be pushforward at target')
    g, w, n = p['word'], p['cylinder'], p['prefix_length']
    for label, value in [('word', g), ('cylinder', w)]:
        if type(value) is not str or any(c not in LETTERS for c in value) or reduce_word(value) != value:
            raise ValueError(label + ' must be a reduced word in a,A,b,B')
    if not 1 <= len(g) <= 5 or not 1 <= len(w) <= 6:
        raise ValueError('Word/cylinder length budget exceeded')
    if type(n) is not int or not 1 <= n <= 8 or n + len(g) > 8:
        raise ValueError('Prefix plus word length budget is eight')
    depth = max(n + len(g), len(w) + len(g), len(g) + 1)
    if depth > 10:
        raise ValueError('Exhaustive cylinder refinement budget exceeded')
    return g, w, n, depth


def evaluate(p):
    g, w, n, depth = check_request(p)
    # N+|g| letters decide every relevant first N prefix, including cancellation.
    prefix_depth = n + len(g)
    worst = Q(0)
    for x in words(prefix_depth):
        gx = reduce_word(g + x)
        error = l1(prefix_law(gx, n), translated_law(g, prefix_law(x, n)))
        worst = max(worst, error)
    bound = min(Q(2), Q(2 * len(g), n))
    assert worst <= bound
    # Independent pushforward mass: enumerate SOURCE cylinders rather than use r_g.
    source_depth = len(w) + len(g)
    preimage_mass = sum((cylinder_mass(x) for x in words(source_depth)
                         if reduce_word(g + x).startswith(w)), Q(0))
    target_depth = max(len(w), len(g) + 1)
    integral_density = sum((cylinder_mass(x) * derivative(g, x)
                            for x in words(target_depth) if x.startswith(w)), Q(0))
    total_density = sum((cylinder_mass(x) * derivative(g, x)
                        for x in words(len(g) + 1)), Q(0))
    assert preimage_mass == integral_density
    assert total_density == 1
    # U_g xi=sqrt(r_g)*(xi composed with g^-1), so its norm is one,
    # but the normalized state vector is not fixed.
    expectation_image = sum((cylinder_mass(x) for x in words(source_depth)
                             if reduce_word(inverse(g) + x).startswith(w)), Q(0))
    state_defect = expectation_image - cylinder_mass(w)
    return dict(schema='Theory399BoundaryAFCheckedValue-v1', request=p,
                prefix_cylinder_count=4 * 3 ** (prefix_depth - 1),
                exact_prefix_l1_maximum=str(worst), uniform_word_l1_bound=str(bound),
                original_cylinder_mass=str(cylinder_mass(w)),
                pushforward_cylinder_mass=str(preimage_mass),
                independently_integrated_density=str(integral_density),
                density_integral=str(total_density),
                scalar_expectation_equivariance_defect=str(state_defect),
                expectation_after_beta_g=str(expectation_image),
                note='The expectation defect is E(beta_g(1_[w]))-E(1_[w]); it uses (g^-1)_*nu, whereas the displayed density and pushforward mass use g_*nu.',
                density_range=[str(Q(3)**(-len(g))), str(Q(3)**len(g))],
                receiver_unital=True, receiver_simple=False,
                original_constant_inclusion_equivariant=True,
                invariant_state=False, normalized_quasi_invariant_state=True,
                native_composition=False, automatic_promotions=0)


def request(word='a', prefix_length=4, cylinder='a'):
    return dict(schema='Theory399BoundaryAFRequest-v1', receiver='boundary-F2-times-actual-PF-AF',
                word=word, prefix_length=prefix_length, cylinder=cylinder,
                density_convention='pushforward-at-target')


if __name__ == '__main__':
    ap = argparse.ArgumentParser()
    ap.add_argument('--input', required=True)
    args = ap.parse_args()
    print(json.dumps(evaluate(json.loads(Path(args.input).read_text())), indent=2, sort_keys=True))
