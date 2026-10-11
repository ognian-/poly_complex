"""Advisory exact signed monomial maps of the original marked cubical X3.

The degree-four chain group below is comparison-only; no cell is attached to X3.
No authority or atlas metadata is changed. Run through theory361/run-python.sh.
"""
from pathlib import Path
from itertools import product
from collections import defaultdict
from functools import lru_cache
import datetime, gzip, hashlib, json, math, sys

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT / 'apoly'))
import theory348_integral as C

ZERO = (0, 0, 0, 0)
IDENTITY = ((1, 1, 1, 1), (0, 1, 2, 3), ZERO)

def clean(x):
    return {k: v for k, v in x.items() if v}

def add(a, b):
    return tuple(x + y for x, y in zip(a, b))

def perm_sign(p):
    return (-1) ** sum(p[i] > p[j] for i in range(len(p)) for j in range(i+1, len(p)))

def guard(spec):
    m, sigma, b = spec
    assert len(m) == len(sigma) == len(b) == 4
    assert sorted(sigma) == list(range(4))
    assert all(type(x) is int and x for x in m)
    assert all(type(x) is int for x in b)

def linear(spec, v):
    m, sigma, _ = spec
    out = [0] * 4
    for i in range(4):
        out[sigma[i]] = m[i] * v[i]
    return tuple(out)

def compose(second, first):
    """Return second after first, retaining the literal integral translation."""
    m, sigma, b = first
    n, tau, c = second
    return (tuple(m[i] * n[sigma[i]] for i in range(4)),
            tuple(tau[sigma[i]] for i in range(4)), add(linear(second, b), c))

def boundary(k, chain):
    out = defaultdict(int)
    for (a, e), coefficient in chain.items():
        v, I = C.decode_cell(k, a, C.COMPLETED)
        for j, i in enumerate(I):
            J = I[:j] + I[j+1:]
            w = tuple((v[l] + int(l == i)) % 3 for l in range(4))
            r = tuple(int(l == i and v[i] == 2) for l in range(4))
            sign = (-1) ** j
            out[(C.cell_address(w, J, C.COMPLETED), add(e, r))] += coefficient * sign
            out[(C.cell_address(v, J, C.COMPLETED), e)] -= coefficient * sign
    return clean(out)

@lru_cache(maxsize=None)
def column(spec, k, a, hostile=None):
    guard(spec)
    m, sigma, b = spec
    v, I = C.decode_cell(k, a, C.COMPLETED)
    J = tuple(sorted(sigma[i] for i in I))
    y = add(linear(spec, v), b)
    orientation = perm_sign(tuple(sigma[i] for i in I))
    if hostile == 'omit-permutation-sign':
        orientation = 1
    orientation *= math.prod(1 if m[i] > 0 else -1 for i in I)
    out = defaultdict(int)
    for offsets in product(*(range(abs(m[i])) for i in I)):
        origin = list(y)
        for i, offset in zip(I, offsets):
            origin[sigma[i]] += offset + (0 if hostile == 'omit-negative-shift' else min(0, m[i]))
        w = tuple(x % 3 for x in origin)
        e = tuple(x // 3 for x in origin)
        out[(C.cell_address(w, J, C.COMPLETED), e)] += orientation
    return clean(out)

def fmap(spec, k, chain, hostile=None):
    out = defaultdict(int)
    for (a, e), coefficient in chain.items():
        transformed = linear(spec, e)
        for (u, r), value in column(spec, k, a, hostile).items():
            out[(u, add(transformed, r))] += coefficient * value
    return clean(out)

def augment(chain):
    out = defaultdict(int)
    for (a, e), value in chain.items():
        out[a] += value
    return clean(out)

def encode(chain):
    return [[a, list(e), v] for (a, e), v in sorted(chain.items())]

def q(I):
    return {(C.cell_address(tuple(dict(zip(I, w)).get(i, 0) for i in range(4)), I, C.COMPLETED), ZERO): 1
            for w in product(range(3), repeat=len(I))}

def signed_norm_q(spec, I):
    m, sigma, b = spec
    assert b == ZERO
    J = tuple(sorted(sigma[i] for i in I))
    s = perm_sign(tuple(sigma[i] for i in I)) * math.prod(1 if m[i] > 0 else -1 for i in I)
    out = defaultdict(int)
    for terms in product(*(range(m[i]) if m[i] > 0 else range(m[i], 0) for i in I)):
        e = [0] * 4
        for i, t in zip(I, terms):
            e[sigma[i]] = t
        for (a, z), coefficient in q(J).items():
            out[(a, add(tuple(e), z))] += s * coefficient
    return clean(out)

def check_one(spec):
    guard(spec)
    m, sigma, b = spec
    checks, matrices = 0, []
    for k, count in enumerate(C.CELL_COUNTS):
        cols = []
        for a in range(count):
            x = column(spec, k, a)
            cols.append(encode(x))
            if k:
                assert boundary(k, x) == fmap(spec, k-1, boundary(k, {(a, ZERO): 1}))
                checks += 1
        matrices.append({'degree': k, 'columns': cols})
    moduli = [0] * 4
    for i in range(4):
        moduli[sigma[i]] = abs(m[i])
    D = math.prod(moduli)
    supports, selected = [], []
    for a in range(81):
        support = {(u, tuple(e[j] % moduli[j] for j in range(4))) for u, e in column(spec, 4, a)}
        assert len(support) == D
        supports.append(support)
        selected.append(min(support))
    assert len(set.union(*supports)) == sum(map(len, supports)) == 81 * D
    fundamental = {(a, ZERO): 1 for a in range(81)}
    ext = defaultdict(int)
    for (a, e), value in fmap(spec, 4, fundamental).items():
        ext[(a, tuple(e[j] % moduli[j] for j in range(4)))] += value
    orientation = perm_sign(sigma) * math.prod(1 if x > 0 else -1 for x in m)
    assert len(ext) == 81 * D and set(ext.values()) == {orientation}
    homology = []
    for label, chain in C.top_basis().items():
        image = augment(fmap(spec, 3, {(a, ZERO): value for a, value in chain.items()}))
        assert not C.boundary(3, image)
        coordinates = C.top_coordinates(image)
        if label[0] == 'torus':
            I = label[1]
            J = tuple(sorted(sigma[i] for i in I))
            factor = perm_sign(tuple(sigma[i] for i in I)) * math.prod(m[i] for i in I)
            compact = {key: value for key, value in coordinates.items() if key[0] == 'torus'}
            assert compact == {('torus', J): factor}
        homology.append({'label': str(label), 'coordinates': C.encode(coordinates)})
    koszul = 0
    if b == ZERO:
        for k in range(5):
            for I in C.AXIS_SETS[k]:
                assert fmap(spec, k, q(I)) == signed_norm_q(spec, I)
                koszul += 1
    return {'spec': spec, 'chain_squares': checks, 'matrices': matrices,
            'koszul_squares': koszul, 'absolute_determinant': D,
            'source_R_A_rank': 81, 'target_R_A_rank': 81*D,
            'free_cokernel_R_A_rank': 81*(D-1), 'disjoint_primitive_blocks': True,
            'split_projection_selected_rows': selected,
            'twisted_Ext4_rank': 81*D, 'primitive_ext_orientation': orientation,
            'all84_marked_H3_images': homology}

def main():
    specs = [((-1,1,1,1),(0,1,2,3),ZERO),
             ((1,1,1,1),(1,0,2,3),ZERO),
             ((-2,3,-1,2),(2,0,3,1),ZERO),
             ((-2,3,-1,2),(2,0,3,1),(1,-2,4,0)),
             ((-3,3,3,3),(3,2,1,0),(1,2,-1,0)),
             ((1,1,1,1),(0,1,2,3),(1,0,0,0))]
    rows = [check_one(s) for s in specs]
    compositions = []
    for first, second in [(specs[0], specs[1]), (specs[2], specs[5]),
                           (specs[5], specs[2]), (specs[0], specs[0])]:
        composite = compose(second, first)
        count = 0
        for k in range(5):
            for a in range(C.CELL_COUNTS[k]):
                assert fmap(second, k, column(first, k, a)) == column(composite, k, a)
                count += 1
        compositions.append({'first': first, 'second': second, 'composite': composite, 'squares': count})
    translation_rows = []
    for i in range(4):
        b = tuple(int(j == i) for j in range(4))
        translation = (IDENTITY[0], IDENTITY[1], b)
        count = 0
        for k in range(5):
            for a in range(C.CELL_COUNTS[k]):
                x = {(a, ZERO): 1}
                for _ in range(3):
                    x = fmap(translation, k, x)
                assert x == {(a, b): 1}
                count += 1
        translation_rows.append({'axis': i, 'identity': 'lift(T_i)^3=t_i Id', 'checked_cells': count})
    hostiles = []
    for spec, defect in [(specs[0], 'omit-negative-shift'), (specs[1], 'omit-permutation-sign')]:
        witness = None
        for k in range(1,5):
            for a in range(C.CELL_COUNTS[k]):
                lhs = boundary(k, column(spec, k, a, defect))
                rhs = fmap(spec, k-1, boundary(k, {(a, ZERO):1}), defect)
                if lhs != rhs:
                    witness = {'degree':k, 'address':a, 'lhs':encode(lhs), 'rhs':encode(rhs)}
                    break
            if witness:
                break
        assert witness
        hostiles.append({'defect':defect, 'witness':witness})
    result = {'schema':'Theory376SignedAffineNative-v1', 'status':'PASS',
              'utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),
              'rows':rows,'composition':compositions,'translation_lift_cocycle':translation_rows,
              'hostiles':hostiles,'native_C4_attached':False,'automatic_promotions':0,
              'root_adjudicated':False,'full_parents_closed':False}
    p = OUT/'native-signed-affine-receipt-v1.json.gz'
    assert not p.exists()
    p.write_bytes(gzip.compress((json.dumps(result,sort_keys=True,separators=(',',':'))+'\n').encode(),mtime=0))
    print(json.dumps({'status':'PASS','chain_squares':sum(r['chain_squares'] for r in rows),
                      'composition_squares':sum(r['squares'] for r in compositions),
                      'translation_squares':sum(r['checked_cells'] for r in translation_rows),
                      'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}))

if __name__ == '__main__':
    main()
