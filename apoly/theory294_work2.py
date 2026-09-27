"""Exact graded product signs for actual cubical higher-Chow fillers.

The Cartesian-product admissibility argument is in theory294-work2.md.
This free chain calculation does not identify abstract symbols with cycles.
"""
from fractions import Fraction

DEGREES={'Z':1,'F':2,'eta':1,'C':2}
BOUNDARY={'Z':{},'F':{'Z':2},'eta':{},'C':{'eta':-2}}

def add(out,key,value):
    out[key]=out.get(key,0)+value
    if not out[key]: del out[key]

def boundary(chain):
    out={}
    for word,coefficient in chain.items():
        prefix=0
        for i,item in enumerate(word):
            for replacement,value in BOUNDARY[item].items():
                add(out,word[:i]+(replacement,)+word[i+1:],coefficient*(-1)**prefix*value)
            prefix+=DEGREES[item]
    return out

def audit():
    target={('Z','eta'):2}
    first={('F','eta'):1}; second={('Z','C'):1}
    comparison={('F','eta'):1,('Z','C'):-1}
    higher={('F','C'):-1}
    assert boundary(first)==target==boundary(second)
    assert boundary(comparison)=={}
    assert boundary(higher)=={key:2*value for key,value in comparison.items()}
    assert boundary(boundary(higher))=={}
    # Wrong tensor sign gives opposite targets and a nonclosed comparison.
    wrong_second={('Z','C'):-1}
    assert boundary(wrong_second)!=target
    return {'schema':'Theory294Work2Products-v1',
        'coefficient':'Z','base':'native six-chart blowup X over C',
        'eta':'point -1 in z^1(Spec C,1)',
        'C':'closure of (t,(t+1)^2/(t-1)^2) in square^2',
        'dC':'-2 eta','dF':'2 Z',
        'two_native_fillers':['F x eta','Z x C'],
        'common_boundary':'2 (Z x eta)',
        'secondary_cycle':'W=F x eta-Z x C in z^3(X,3)',
        'native_higher_filler':'-F x C in z^3(X,4)',
        'higher_boundary':'2 W',
        'exact_order_of_W_proved':False,
        'raw_vertical_faces_retained_by':'Cartesian product of every parent face before normalization',
        'automatic_promotions':0}

if __name__=='__main__':
    import json
    print(json.dumps(audit(),indent=2,sort_keys=True))
