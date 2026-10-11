"""Exact cochain pullback fibres of the 27 marked unit-period choices."""
from pathlib import Path
from itertools import product
from collections import defaultdict
import hashlib,json,math
import native_signed_affine_v1 as N

OUT=Path(__file__).resolve().parent
C=N.C

def atom(axes, label):
    selected=dict(zip(axes,label))
    return {C.cell_address(v,axes,C.COMPLETED):1 for v in C.VERTICES
            if all(v[i]==a for i,a in selected.items())}

def pull(spec,cochain):
    return {a:value for a in range(324)
            if (value:=sum(c*cochain.get(b,0) for (b,e),c in N.column(spec,3,a).items()))}

def main():
    rows=[]
    samples=[(3,1,1,1),(9,1,1,1),(27,1,1,1),(3,3,1,1),
             (3,3,3,1),(-2,3,1,1),(-3,4,-2,1),(2,4,5,1)]
    for m in samples:
        spec=(m,(0,1,2,3),(1,-2,0,1))
        images=defaultdict(list)
        period=math.prod(m[:3])
        for label in product(range(3),repeat=3):
            co=pull(spec,atom((0,1,2),label))
            assert not C.delta(3,co,C.COMPLETED)
            actual={I:C.evaluate(co,C.coordinate_inclusion(3,{I:1})) for I in C.AXIS_SETS[3]}
            assert actual=={I:period if I==(0,1,2) else 0 for I in C.AXIS_SETS[3]}
            key=tuple(sorted(co.items()))
            images[key].append(label)
        r=sum(v%3!=0 for v in m[:3])
        assert len(images)==3**r
        assert {len(v) for v in images.values()}=={3**(3-r)}
        minimum=27//math.gcd(27,period)
        rows.append({'m':m,'translation':spec[2],'compact_period':period,
                     'distinct_pulled_choices':len(images),'each_choice_fibre':3**(3-r),
                     'uniform_image_entropy':'log('+str(len(images))+')',
                     'minimum_allowed_orbit':minimum,
                     'entropy_excess':'log('+str(len(images)//minimum)+')',
                     'all27_outputs':[{'cochain':list(k),'labels':v} for k,v in images.items()]})
    out={'schema':'Theory376AnisotropicChoices-v1','status':'PASS','rows':rows,
         'all_periods_checked':27*8*85,'native_variance':'cochain pullback',
         'automatic_promotions':0,'root_adjudicated':False,'full_parent_closed':False}
    p=OUT/'anisotropic-choice-receipt-v1.json'
    assert not p.exists()
    p.write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
    print(json.dumps({'status':'PASS','summary':[{k:v for k,v in r.items() if k!='all27_outputs'} for r in rows],
                      'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}))

if __name__=='__main__':main()
