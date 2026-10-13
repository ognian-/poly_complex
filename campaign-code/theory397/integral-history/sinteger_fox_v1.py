"""Full free-group Fox derivatives and independent literal matrix reconstruction."""
from pathlib import Path
from fractions import Fraction as Q
from collections import defaultdict
import json
D = Path(__file__).parent
r = json.load(open(D/'s-integer-original31-relators-v1.json'))
m = json.load(open(D/'s-integer22-matrices-v1.json'))
def product(a, b):
    return tuple(sum(a[2*i+k]*b[2*k+j] for k in range(2)) for i in range(2) for j in range(2))
def inverse(a):
    assert a[0]*a[3]-a[1]*a[2] == 1
    return (a[3], -a[1], -a[2], a[0])
I = (Q(1), Q(0), Q(0), Q(1))
SU = {1:(Q(0),Q(-1),Q(1),Q(0)), 2:(Q(0),Q(-1),Q(1),Q(1))}
SU.update({-k:inverse(v) for k,v in list(SU.items())})
def evalword(word, images):
    a = I
    for x in word:
        a = product(a, images[x])
    return a
G = [evalword(w, SU) for w in r['vertex_free_basis_words']]
G += [(a,b/2,2*c,d) for a,b,c,d in G]
images = {i+1:g for i,g in enumerate(G)}
images.update({-k:inverse(v) for k,v in list(images.items())})
assert [g for g in G] == [tuple(Q(x) for row in c['matrix'] for x in row) for c in m['coordinates']]
def reduce(word):
    s = []
    for x in word:
        if s and s[-1] == -x:
            s.pop()
        else:
            s.append(x)
    return tuple(s)
rows = []
for index, record in enumerate(r['relators']):
    word = record['amalgam_relator']
    assert evalword(word, images) == I
    ds = [defaultdict(int) for _ in range(22)]
    prefix = ()
    for x in word:
        if x > 0:
            ds[x-1][prefix] += 1
        else:
            ds[-x-1][reduce(prefix+(x,))] -= 1
        prefix = reduce(prefix+(x,))
    identity = defaultdict(int)
    for j,d in enumerate(ds):
        for p,c in d.items():
            identity[reduce(p+(j+1,))] += c
            identity[p] -= c
    identity[reduce(word)] -= 1
    identity[()] += 1
    assert all(c == 0 for c in identity.values())
    augmentation = [sum(d.values()) for d in ds]
    assert augmentation == [row[index] for row in r['augmentation_Fox_matrix']]
    rows.append(dict(index=index+1, word=word,
                     derivatives=[dict(generator=j+1, terms=[dict(coefficient=c, prefix=list(p))
                         for p,c in sorted(d.items()) if c]) for j,d in enumerate(ds) if any(d.values())],
                     augmentation=augmentation, free_group_fundamental_identity=True,
                     actual_matrix_relator_identity=True))
out = dict(schema='Theory397Source20FullFoxAndMatrix-v1', rows=rows,
           actual_matrix_count=len(G), full_Fox_rows=len(rows),
           convention='Left Fox derivative; d(x_j^-1)/d(x_j)=-x_j^-1. Prefixes are literal reduced words in the 22 actual ambient generators. The fundamental formula is r-1=sum_j D_j(r)(x_j-1).',
           guard='This is the original source20 arithmetic group presentation. Recorder G4/G5 attaching words remain a separate receiver. Root owns cup, Bockstein and Lie comparison.',
           automatic_promotions=0)
(D/'s-integer-full-fox-v1.json').write_text(json.dumps(out, indent=2, sort_keys=True)+'\n')
print('Verified 22 actual matrices, 31 full Fox identities and 31 augmented columns.')
