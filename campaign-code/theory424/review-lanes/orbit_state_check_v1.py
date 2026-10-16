"""Source-derived exact state-defect adapter for the suspended building slice.

Invocation: Sage runner this_file.py request.json. Finite probabilities only;
the all-normal-state nonexistence assertion belongs to the accompanying proof.
"""
from sage.all import QQ
from pathlib import Path
import json,sys

def check(weights,receiver='Theory424-suspended-building-Z-slice',shift=1):
    if receiver!='Theory424-suspended-building-Z-slice':
        raise ValueError('Original suspended Z slice required; no unsuspended action')
    if type(shift)is not int or shift==0:
        raise ValueError('A nonzero integral slice shift is required')
    if not isinstance(weights,list) or not weights:
        raise ValueError('A nonempty finite rational probability is required')
    w={}
    for n,p in weights:
        if type(n)is not int:raise ValueError('Slice labels must be integers')
        if n in w:raise ValueError('Repeated slice label')
        q=QQ(p)
        if q<0:raise ValueError('Negative mass')
        if q:w[n]=q
    if sum(w.values())!=1:raise ValueError('Normalized mass one required')
    support=set(w)|{n+shift for n in w}
    defect=sum(abs(w.get(n,0)-w.get(n-shift,0)) for n in support)
    bound=QQ(2)/len(w)
    # Each arithmetic-progression orbit has TV >= twice its maximum.
    orbit_max={}
    for n,p in w.items():orbit_max[n%abs(shift)]=max(p,orbit_max.get(n%abs(shift),0))
    variation_bound=2*sum(orbit_max.values())
    assert defect>=variation_bound>=bound
    return dict(schema='Theory424FiniteOrbitStateDefect-v1',receiver=receiver,
                support_size=len(w),shift=shift,defect=str(defect),
                universal_support_bound=str(bound),orbit_variation_bound=str(variation_bound),
                exactly_invariant=False,automatic_promotions=0,native_composable=False,
                guard='Finite rational normal slice law only; no full boundary action or normal limit inferred')

if __name__=='__main__':
    print(json.dumps(check(**json.loads(Path(sys.argv[1]).read_text())),indent=2))
