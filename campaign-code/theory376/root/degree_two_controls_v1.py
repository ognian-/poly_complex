"""Actual native integer degree-two witnesses; no symbolic-rank oracle."""
from pathlib import Path
from itertools import product, combinations
import hashlib, json

ROOT = Path(__file__).resolve().parents[3]
OUT = ROOT / 'campaign-code/theory376/root/degree-two-controls-v1.json'
vertices = list(product(range(3), repeat=4))
pairs = list(combinations(range(4), 2))
triples = list(combinations(range(4), 3))
def shift(v, t):
    return tuple((a+b) % 3 for a,b in zip(v,t))
def pin(p):
    b=(ROOT/p).read_bytes()
    return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
results=[]
for name, support, expected_stab in [
    ('decomposable', [(0,1)], 9), ('symplectic', [(0,1),(2,3)], 1)
]:
    atom={(I,v):int(I in support and all(v[i]==0 for i in I)) for I in pairs for v in vertices}
    charges=[]
    for J in triples:
        for v in vertices:
            charge=0
            for j,i in enumerate(J):
                I=tuple(k for k in J if k!=i)
                t=tuple(int(k==i) for k in range(4))
                charge+=(-1)**j*(atom[I,shift(v,t)]-atom[I,v])
            charges.append(charge)
    periods=[sum(atom[I,v] for v in vertices if all(v[k]==0 for k in range(4) if k not in I)) for I in pairs]
    stab=[t for t in vertices if all(atom[I,shift(v,t)]==x for (I,v),x in atom.items())]
    assert len(atom)==486 and len(charges)==324 and not any(charges)
    assert periods==[int(I in support) for I in pairs] and len(stab)==expected_stab
    # Independently evaluate the radical via the literal skew matrix mod3.
    form=[[0]*4 for _ in range(4)]
    for i,j in support:
        form[i][j]=1; form[j][i]=-1
    radical=[t for t in vertices if all(sum(row[j]*t[j] for j in range(4))%3==0 for row in form)]
    assert stab==radical
    results.append(dict(name=name,periods=periods,cell_count=len(atom),zero_coboundaries=len(charges),
        stabilizer=[list(t) for t in stab], radical=[list(t) for t in radical],
        orbit_size=81//len(stab), nonzero_cells=[dict(pair=list(I),vertex=list(v),value=x) for (I,v),x in atom.items() if x]))
assert not OUT.exists()
OUT.write_text(json.dumps(dict(schema='Theory376NativeDegreeTwoControls-v1',status='PASS',
    candidates=results, automatic_promotions=0,
    proof=pin('campaign-code/theory376/root/degree-two-entropy-proof-v1.md'),
    prospective=pin('campaign-code/theory376/root/degree-two-question-freeze-v1.json'),
    controls='all486cells/all324coboundaries/all6periods/all81translations per witness; same primitive gcd, different radicals'),indent=2)+'\n')
print('PASS native degree-two witnesses: minimum orbit9 versus81 under proved stabilizer restriction')
