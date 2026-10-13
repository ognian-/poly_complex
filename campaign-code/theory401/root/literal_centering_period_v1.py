"""Exact literal-receiver probes; no atlas mutation or promotion."""
from pathlib import Path
from itertools import product
from fractions import Fraction
from hashlib import sha256
import sys, json

ROOT = Path(__file__).resolve().parents[3]
sys.path.insert(0, str(ROOT / 'apoly'))
import theory348_integral as actual

def pin(path):
    b = (ROOT / path).read_bytes()
    return {'path': path, 'bytes': len(b), 'sha256': sha256(b).hexdigest()}

def address(v, slot):
    return 4 * (27*v[0] + 9*v[1] + 3*v[2] + v[3]) + slot

def run():
    verts = tuple(product(range(3), repeat=4))
    axes = ((0,1,2),(0,1,3),(0,2,3),(1,2,3))
    assert actual.AXIS_SETS[3] == axes
    assert actual.VERTICES == verts
    addresses = translations = 0
    for v, slot in product(verts, range(4)):
        a = address(v, slot)
        assert actual.cell_address(v, axes[slot]) == a
        assert actual.decode_cell(3, a) == (v, axes[slot])
        addresses += 1
        for g in verts:
            vg = tuple((v[i]+g[i]) % 3 for i in range(4))
            assert actual.cell_address(vg, axes[slot]) == address(vg, slot)
            translations += 1
    cycles = []
    for slot, ax in enumerate(axes):
        formula = {}
        for abc in product(range(3), repeat=3):
            v = [0]*4
            for i, j in enumerate(ax): v[j] = abc[i]
            formula[address(v, slot)] = 1
        assert len(formula) == 27
        assert actual.coordinate_inclusion(3, {ax:1}) == formula
        assert actual.boundary(3, formula) == {}
        rational = {address(v,slot):Fraction(1,27) for v in verts}
        assert sum(rational.get(a,0)*x for a,x in formula.items()) == 1
        integral = {min(formula):1}
        assert sum(integral.get(a,0)*x for a,x in formula.items()) == 1
        assert len({integral.get(address(v,slot),0) for v in verts}) == 2
        cycles.append({'slot':slot, 'axes':ax,'faces':27,'boundary_zero':True,
                       'rational_invariant_period':1,'integral_period_one_not_invariant':True})
    ring_rows = []
    word_pairs = tuple(product(range(-2,3), repeat=2))
    for mod in (2,3,4,6,8,9,10,12):
        torsion = {b for b in range(mod) if 2*b % mod == 0}
        doubles = {2*c % mod for c in range(mod)}
        cocycles = {(a,b) for a,b in product(range(mod), repeat=2) if 2*b % mod == 0}
        orbits = set()
        word_checks = gauges = 0
        for a,b in cocycles:
            def sigma(m,n): return (a*(m % 2) + n*b) % mod
            for (m,n),(p,q) in product(word_pairs, repeat=2):
                assert sigma(m+p,n+q) == (sigma(m,n) + (-1 if m % 2 else 1)*sigma(p,q)) % mod
                word_checks += 1
            orbit = frozenset(((a-2*c) % mod,b) for c in range(mod))
            orbits.add(orbit)
            centers = {c for c in range(mod) if (a-2*c) % mod == 0 and b == 0}
            assert bool(centers) == (a in doubles and b == 0)
            if centers:
                c0 = min(centers)
                assert centers == {(c0+t) % mod for t in torsion}
            gauges += mod
        assert len(orbits) == (mod//len(doubles))*len(torsion)
        ring_rows.append({'modulus':mod,'cocycles':len(cocycles),'cohomology_classes':len(orbits),
                          'two_torsion':sorted(torsion),'doubles':sorted(doubles),
                          'word_pair_checks':word_checks,'gauge_checks':gauges,
                          'center_criterion_and_torsor_pass':True})
    assert all((0-2*c) % 4 != 0 or 2 != 0 for c in range(4))
    return {'schema':'Theory401LiteralCenteringPeriodProbes-v1','status':'PASS',
            'pins':[pin('campaign-code/theory401/root/literal-centering-period-question-freeze-v1.json'),
                    pin('campaign-code/theory401/root/NativePeriodAdapter401.lean'),
                    pin('apoly/theory348_integral.py'), pin('apoly/theory345_overlap.py'),
                    pin('campaign-code/theory369/geometry/nielsen-square-spin-and-integral-fibre-proof-v2.md')],
            'period_adapter':{'addresses':addresses,'translations':translations,'coordinate_cycles':cycles,
                              'authority':'exhaustive finite computational comparison; formal theorem compiled separately'},
            'sign_character_centering':{'rings':ring_rows,'formula':'H1(Z^2,R_chi)=R/2R plus R[2]',
                                       'actual_Z_class':'a=1,b=0 is not centerable',
                                       'Z4_hostile':'a=0,b=2 cannot be centered by any c',
                                       'coefficient_guard':'named generators and character retained'},
            'automatic_promotions':0}

if __name__ == '__main__':
    print(json.dumps(run(), indent=2, sort_keys=True))
