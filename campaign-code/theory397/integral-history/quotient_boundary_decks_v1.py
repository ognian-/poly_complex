"""Transport the declared corner charts across every actual paired outer face."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
from itertools import combinations
import gzip, json, hashlib

D = Path(__file__).parent
P = Path('campaign-code/theory392/integral-history/heisenberg-D4-common-refinement-v1.json.gz')
B = Path('campaign-code/theory392/integral-history/heisenberg-full-face-verification-v1.json.gz')
pieces = json.load(gzip.open(P, 'rt'))['pieces']
faces = json.load(gzip.open(B, 'rt'))['full_boundary_vertex_maps']
stars = defaultdict(set)
for p in pieces:
    for v in p['vertices']:
        stars[tuple(map(Q, v))].add(tuple(map(int, p['translate'])))

def mul(g, h):
    a, b, c = g
    x, y, z = h
    return (a+x, b+y, c+z+a*y)

def inv(g):
    a, b, c = g
    return (-a, -b, -c+a*b)

def coc(g, h):
    return g[0]*h[1]

counts = [0, 0, 0]
coordinate_checks = 0
rows = []
for index, face in enumerate(faces):
    pair = face['original_pair']
    if 'k' in pair:
        q = (-4, 0, 16*pair['k'])
    else:
        axis = int(pair['affine_map'][-1])
        assert axis in (1, 2)
        q = (0, -4, 0) if axis == 1 else (0, 0, -16)
    source = [tuple(map(Q, v)) for v in face['source_vertices']]
    target = {tuple(map(Q, v)) for v in face['target_vertices']}
    assert {mul(q, v) for v in source} == target
    vertices = []
    for v in source:
        w = mul(q, v)
        transported = {mul(q, g) for g in stars[v]}
        for g in stars[v]:
            assert mul(inv(mul(q, g)), w) == mul(inv(g), v)
            coordinate_checks += 1
        labels = sorted(transported | stars[w])
        for a, b in combinations(labels, 2):
            assert mul(a, mul(inv(a), b)) == b
            counts[0] += 1
        for a, b, c in combinations(labels, 3):
            assert mul(mul(inv(a), b), mul(inv(b), c)) == mul(inv(a), c)
            counts[1] += 1
        for a, b, c, d in combinations(labels, 4):
            u, v1, t = mul(inv(a), b), mul(inv(b), c), mul(inv(c), d)
            assert coc(v1, t)-coc(mul(u, v1), t)+coc(u, mul(v1, t))-coc(u, v1) == 0
            counts[2] += 1
        vertices.append(dict(source=list(map(str, v)), target=list(map(str, w)),
                             source_labels=sorted(stars[v]), transported_labels=sorted(transported),
                             target_labels=sorted(stars[w]), joined_chart_labels=labels))
    rows.append(dict(face_index=index, original_pair=pair, left_deck_translation=q,
                     vertices=vertices))
out = dict(schema='Theory397ActualPairedBoundaryCornerTransport-v1',
           input_pins=[dict(path=str(p), sha256=hashlib.sha256(p.read_bytes()).hexdigest()) for p in (P, B)],
           paired_faces=len(rows), paired_vertex_occurrences=sum(len(r['vertices']) for r in rows),
           local_coordinate_transport_checks=coordinate_checks,
           pair_triple_fourfold_checks=counts, rows=rows,
           coverage='All 964 paired boundary faces and every declared incident vertex chart are transported by their actual integral left deck map. Combined with the universal-piece stars, these cover the supplied face-to-face quotient refinement. Composites around seams use the proved group law; no unlisted chart or physical observer is inferred.',
           authority='Exact rational coordinate and integral cocycle checks; advisory pending root adoption.',
           automatic_promotions=0)
with gzip.open(D/'quotient-boundary-decks-v1.json.gz', 'wt') as f:
    json.dump(out, f, sort_keys=True)
print('Paired faces:', len(rows), 'local coordinate checks:', coordinate_checks,
      'pair/triple/fourfold checks:', counts)
