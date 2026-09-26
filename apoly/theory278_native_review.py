"""Small independent character checks against the new supplied native receiver."""
from collections import Counter
from fractions import Fraction
from itertools import product
import json
import sympy as sp
from theory258_constructors import GuardError
from theory278_native import torus_fold


def reference(matrix, weights, n):
    # Exact squared chord lengths; no author spectral helper is called.
    chords = {2:(0,4),3:(0,3,3),4:(0,2,4,2)}[n]
    counts = Counter(((matrix[0][0]*x+matrix[0][1]*y) % n,
                      (matrix[1][0]*x+matrix[1][1]*y) % n)
                     for x,y in product(range(n),repeat=2))
    spectrum = []
    for (u,v),count in counts.items():
        value = chords[u]**weights[0]*chords[v]**weights[1]*chords[(u+v)%n]**weights[2]
        spectrum += [value]*count
    t = sp.Symbol('t')
    characteristic = sp.Poly(sp.prod(t-v for v in spectrum),t)
    return counts,spectrum,[int(v) for v in characteristic.all_coeffs()]


def build():
    cases = [([[1,1],[0,2]],[1,2,1],4), ([[1,0],[1,2]],[1,2,1],4),
             ([[-1,1],[1,0]],[2,1,1],3), ([[2,0],[0,2]],[1,1,1],4)]
    rows=[]
    for matrix,w,n in cases:
        supplied={'matrix':matrix,'weights':w,'N':n,'coefficient':'Z'}
        value=torus_fold([supplied])['value']
        counts,spectrum,char=reference(matrix,w,n)
        assert value['pulled']['characteristic_polynomial']==char
        assert value['finite_image']==[list(x) for x in sorted(counts)]
        assert set(counts.values())=={value['finite_fiber_cardinality']}
        assert value['pulled']['rank']==sum(x!=0 for x in spectrum)
        assert int(value['pulled']['pdet'])==int(sp.prod(x for x in spectrum if x))
        assert not value['infinite_law_proved_by_execution'] and not value['native_geometric_binding']
        rows.append({'matrix':matrix,'weights':w,'N':n,'rank':value['pulled']['rank'],
                     'pdet':value['pulled']['pdet'],'image_cardinality':len(counts),
                     'fiber_cardinality':value['finite_fiber_cardinality'],
                     'full_characteristic_polynomial_checked':True})
    assert rows[0]['pdet']!=rows[1]['pdet']
    base={'matrix':[[1,0],[0,1]],'weights':[1,1,1],'N':3,'coefficient':'Z'}
    patches=[{'matrix':[[1,2],[2,4]]}, {'matrix':[[1,1],[1,1]]},
             {'matrix':[[Fraction(1,2),0],[0,1]]}, {'matrix':[[1.0,0],[0,1]]},
             {'matrix':[[False,1],[1,0]]}, {'matrix':[[1,0],None]},
             {'weights':[True,1,1]}, {'weights':[Fraction(1,2),1,1]},
             {'weights':[1.0,1,1]}, {'weights':None}, {'N':True}, {'N':3.0},
             {'N':1}, {'coefficient':'Q'}, {'extra':1}]
    for patch in patches:
        p={**base,**patch}
        try:torus_fold([p])
        except GuardError:pass
        else:raise AssertionError('guard did not reject: '+repr(patch))
    missing={k:v for k,v in base.items() if k!='matrix'}
    try:torus_fold([missing])
    except GuardError:pass
    else:raise AssertionError('missing field accepted')
    return {'schema':'Theory278IndependentNativeChecks-v1','cases':rows,
            'guard_rejections':len(patches)+1,'matrix_transpose_separator':True,
            'reference_uses_author_spectral_helpers':False,
            'infinite_law_proved':False,'automatic_promotions':0}


if __name__=='__main__':print(json.dumps(build(),indent=2,sort_keys=True))
