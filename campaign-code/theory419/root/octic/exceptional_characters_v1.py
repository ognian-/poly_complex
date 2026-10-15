"""Exact character audit for the actual Theory404 octic blowup centers.

This finite representation calculation does not itself prove the geometric
identification of those representations. That argument requires separate review.
"""
from collections import Counter
from hashlib import sha256
from itertools import product
import json
from pathlib import Path

ROOT = next(p for p in Path(__file__).resolve().parents if (p / 'AGENTS.md').is_file())
Z3 = (0, 0, 0)
Z4 = (0, 0, 0, 0)
CURVE = [a for a in product(range(1, 8), repeat=3) if sum(a) % 8 == 0]
SURFACE = [a for a in product(range(1, 8), repeat=4) if sum(a) % 8 == 0] + [Z4]
POINTS = [(a, -a % 8, 0) for a in range(8)]
H = [g for g in product(range(8), repeat=4) if (2 * (g[2] + g[3]) - g[0] - g[1]) % 8 == 0]
ANN = {a for a in product(range(8), repeat=4)
       if all(sum(x * y for x, y in zip(a, g)) % 8 == 0 for g in H)}
assert len(CURVE) == 42 and len(SURFACE) == 302 and len(H) == 512
assert ANN == {(-n % 8, -n % 8, 2*n % 8, 2*n % 8) for n in range(8)}


def selected(s, t, f, deck_s=True, deck_t=True, minus=True):
    return ((t[0], t[1], f[2], f[3]) in ANN
            and (not minus or f[2] % 4 == 2)
            and (not deck_s or (s[2] + f[0]) % 8 == 0)
            and (not deck_t or (t[2] + f[1]) % 8 == 0))


def center_characters():
    for s, t, f in product(POINTS, POINTS, SURFACE):
        yield 'first_z_w', s, t, f
    # H2 of each product of two curves: two trivial Kunneth lines and H1*H1.
    for t in POINTS:
        for _ in range(2):
            yield 'second_w_B', Z3, t, Z4
        for s, f3 in product(CURVE, CURVE):
            yield 'second_w_B', s, t, (f3[0], 0, f3[1], f3[2])
    for s in POINTS:
        for _ in range(2):
            yield 'second_z_A', s, Z3, Z4
        for t, f3 in product(CURVE, CURVE):
            yield 'second_z_A', s, t, (0, f3[0], f3[1], f3[2])
    # H2(P1)(-1) and H0(P1)(-2), including permutations of all512 centers.
    for s, t, c in product(POINTS, POINTS, range(8)):
        for _ in range(2):
            yield 'last_P1', s, t, (0, 0, c, -c % 8)


def main_characters():
    for s, t, f in product(CURVE, CURVE, SURFACE):
        yield s, t, f
    for f in SURFACE:
        for _ in range(2):
            yield Z3, Z3, f
    for _ in range(2):
        yield Z3, Z3, Z4


def pin(path):
    b = (ROOT / path).read_bytes()
    return dict(path=path, bytes=len(b), sha256=sha256(b).hexdigest())


def run():
    centers = list(center_characters())
    dims = Counter(row[0] for row in centers)
    assert dict(dims) == {'first_z_w': 19328, 'second_w_B': 14128,
                          'second_z_A': 14128, 'last_P1': 1024}
    assert sum(dims.values()) == 48608
    controls = {
        'actual': {},
        'omit_first_deck': {'deck_s': False},
        'omit_second_deck': {'deck_t': False},
        'omit_both_decks': {'deck_s': False, 'deck_t': False},
        'omit_minus_projector': {'minus': False},
    }
    counts = {}
    for label, guards in controls.items():
        c = Counter(name for name, s, t, f in centers if selected(s, t, f, **guards))
        counts[label] = {name: c[name] for name in dims}
    assert sum(counts['actual'].values()) == 0
    assert sum(counts['omit_second_deck'].values()) > 0
    assert sum(counts['omit_both_decks'].values()) > 0
    assert sum(counts['omit_minus_projector'].values()) > 0
    survivors = [(s, t, f) for s, t, f in main_characters() if selected(s, t, f)]
    assert len(survivors) == 24
    native = json.loads((ROOT / 'theory293-hodge.json').read_text())['characters']
    target = [(s[0], s[1], f[2], t[0], t[1], f[3]) for s, t, f in survivors]
    assert len(set(target)) == 24 and set(target) == {tuple(a) for a in native}
    return dict(schema='Theory419OcticExceptionalCharacters-v1', status='PASS-COMPUTATIONAL',
                automatic_promotions=0, group_order=len(H), group_annihilator=sorted(ANN),
                exceptional_dimensions=dict(dims), exceptional_dimension_total=sum(dims.values()),
                selected_exceptional_dimensions=counts['actual'], changed_guard_controls=counts,
                main_H4_dimension=42*42*302+2*302+2, selected_main_dimension=len(survivors),
                selected_main_characters=[dict(source=[s,t,f],target=a)
                                          for (s,t,f),a in zip(survivors,target)],
                original24_character_set_equal=True,
                inputs=[pin('theory293-hodge.json'),pin('theory295-correspondence.md'),
                        pin('campaign-code/theory404/geometry/geometry-derivations-v1.md')],
                limitations=['Finite character calculation, conditional on the reviewed geometric action identification.',
                             'No original24 period/marked-cycle matrix or integral normalization is computed here.'])


if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
