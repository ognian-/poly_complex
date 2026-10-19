"""Advisory exact support calculation for the inherited octic projector."""
from hashlib import sha256
from itertools import product
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent

def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())

def mul(P,Q):
    out={}
    for a,c in P.items():
        for b,d in Q.items():
            e=tuple(x+y for x,y in zip(a,b));out[e]=out.get(e,0)+c*d
    return {e:c for e,c in out.items() if c}

def mono(**powers):
    e=[0]*6
    for name,power in powers.items():e[int(name[1:])]=power
    return tuple(e)

def project(terms):
    ann={tuple(n*x%8 for x in (-1,-1,2,2)) for n in (1,3,5,7)}
    return {a:c for a,c in terms.items() if tuple(a[j]%8 for j in (3,4,2,5)) in ann}

# Q_S/s = -2048*(x0^4-x1^4)*(x3^4-x4^4)*x2*x5*
#              (x2^4*x5^4-2*x0^2*x1^2*x3^2*x4^2).
P={mono(x0=4):1,mono(x1=4):-1}
for factor in [{mono(x3=4):1,mono(x4=4):-1}, {mono(x2=1,x5=1):1},
               {mono(x2=4,x5=4):1,mono(x0=2,x1=2,x3=2,x4=2):-2}]:
    P=mul(P,factor)
terms={tuple(e+1 for e in exponent):-2048*c for exponent,c in P.items()}
assert len(terms)==8 and all(sum(a)==24 and all(1<=x<=7 for x in a) for a in terms)
assert all(a[3]!=a[4] for a in terms)
assert project(terms)=={}
old=json.loads((ROOT/'campaign-code/theory436/octic/marked-permutation-output-v1.json').read_bytes())
assert set(terms).isdisjoint(map(tuple,old['original24_characters']))
permutation=(0,3,2,1,4,5)
permuted={tuple(a[j] for j in permutation):c for a,c in terms.items()}
retained=project(permuted)
assert len(retained)==4
assert set(retained)==set(map(tuple,old['retained_characters']))
# Actual diagonal pullback includes the volume determinant, hence exponent alpha.w.
# Its nonzero scalar cannot change support. Execute each of the32768 canonical
# phase controls as finite exact exponent arithmetic, without a support shortcut.
count=0;changed=[]
for tail in product(range(8),repeat=5):
    phase=(0,)+tail
    phased={a:(c,sum(x*y for x,y in zip(a,phase))%8) for a,c in terms.items()}
    assert project(phased)=={}
    count+=1
    if phase in ((0,0,0,0,0,0),(0,1,0,0,0,0),(0,0,0,0,1,1),(0,3,5,1,7,2)):
        changed.append(dict(phase=list(phase),source_terms=[dict(character=list(a),coefficient_of_s=c,phase_power=k)
            for a,(c,k) in sorted(phased.items())],projected_terms=[]))
assert count==32768 and len(changed)==4
report=dict(schema='Theory437UnpermutedOcticProjectorWitness-v1',status='EXACT-ADVISORY-PASS',
    receiver='Actual unpermuted degree128 surface S and its primitive diagonal orbit on the signed Fermat octic',
    source_Omega='source standard; diagonal pullback includes determinant character alpha dot phase',
    source_terms=[dict(character=list(a),coefficient_of_s=c) for a,c in sorted(terms.items())],
    exact_projector=dict(character_positions=[3,4,2,5],annihilator_generator=[-1,-1,2,2],odd_multiples=[1,3,5,7],
        inherited_definition=pin('campaign-code/theory436/octic/marked_permutation_v1.py')),
    projected_primitive_terms=[],original24_support_intersection=[],canonical_diagonal_phase_cases=count,
    changed_controls=changed,hostile_receiver_control=dict(permutation=list(permutation),retained_characters=[list(a) for a in sorted(retained)],
        inherited_coordinates=[4,0,0,0],outcome='The permuted receiver has four retained terms and cannot be conflated with the unpermuted one.'),
    candidate_conclusion='e(L_S)=0; e([S])=0 after the inherited fact e(h^2)=0. No nonzero class of L_S lies in the original24 projector image.',
    not_claimed=['Full marking of all rank36 residual translates','Ambient saturation of the rank36 residual lattice','Native construction','Root mathematical admission'],
    dependencies=[pin('campaign-code/theory437/octic/ambient-pham-and-descent-proof-v1.md'),
        pin('campaign-code/theory436/octic/marked-permutation-output-v1.json'),pin('campaign-code/theory436/octic/marked_permutation_v1.py'),
        pin('campaign-code/theory436/root/curved/marked-plane-derivation-v1.md'),pin(str(Path(__file__).relative_to(ROOT)))],
    automatic_promotions=0,root_adjudicated=False)
out=HERE/'unpermuted-projector-witness-v1.json'
raw=(json.dumps(report,indent=2,sort_keys=True)+'\n').encode()
assert not out.exists() or out.read_bytes()==raw
out.write_bytes(raw)
print(json.dumps(dict(status=report['status'],phases=count,kept_unpermuted=0,kept_permuted=len(retained),output=pin(str(out.relative_to(ROOT))))))
