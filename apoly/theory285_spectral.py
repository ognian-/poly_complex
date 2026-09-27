"""Literal inserted Fourier coefficients; no infinite analytic execution."""
from hashlib import sha256
from pathlib import Path
import json

ROOT=Path(__file__).resolve().parents[1]
LETTERS=(1,-1,2,-2)

def reduce_word(word):
    out=[]
    for a in word:
        if type(a) is not int or a not in LETTERS: raise ValueError('F2 letters required')
        if out and out[-1]==-a: out.pop()
        else: out.append(a)
    return tuple(out)

def response(word,c=1,phase=1):
    if type(word) not in (list,tuple) or len(word)>32: raise ValueError('bounded literal word')
    w=reduce_word(word)
    if tuple(word)!=w: raise ValueError('reduced word required')
    if type(c) is not int or not 1<=c<=4: raise ValueError('c=1..4')
    if type(phase) is not int or phase not in (-1,1): raise ValueError('phase +/-1')
    return {w:4*c*phase,**{reduce_word((s,)+w):-c*phase for s in LETTERS}}

def decode(packet,c):
    if type(c) is not int or c<=0 or len(packet)!=5: raise ValueError('five addressed coefficients and positive c')
    top=max(packet,key=lambda w:abs(packet[w]))
    phase=packet[top]/(4*c)
    if phase not in (-1,1) or packet!=response(top,c,int(phase)):
        raise ValueError('not the declared monomial receiver')
    return top,int(phase)

def words(depth):
    layer=[()]
    yield from layer
    for _ in range(depth):
        layer=[w+(s,) for w in layer for s in LETTERS if not w or w[-1]!=-s]
        yield from layer

def build():
    # Independent inherited group-ring multiplication tests actual coefficients.
    from theory283_spectral import mul
    L={():4,**{(s,):-1 for s in LETTERS}}
    count=0
    for w in words(5):
        for c in (1,2):
            for phase in (-1,1):
                got=response(w,c,phase)
                assert got==mul(L,{w:c*phase})
                assert decode(got,c)==(w,phase)
                count+=1
    collisions=[]
    for radius in range(5):
        w=(1,)*(radius+2)
        S=set(words(radius))
        plus,minus=response(w),response(w,phase=-1)
        assert all(plus.get(v,0)==minus.get(v,0)==0 for v in S)
        collisions.append({'radius':radius,'word':list(w),'insertions':len(S),'window_zero':True})
    bad=0
    for w,c,p in [([True],1,1),([1,-1],1,1),([3],1,1),([],0,1),([],1,True)]:
        try: response(w,c,p)
        except ValueError: bad+=1
        else: raise AssertionError('guard failed')
    obj={'schema':'Theory285InsertedResponse-v1','exact_cases':count,
         'five_point_support':5,'finite_window_collisions':collisions,
         'hostile_rejections':bad,'automatic_promotions':0,
         'proof':'theory285-spectral.md','no_constant_query_algorithm':True}
    obj['pins']=[{'path':p,'sha256':sha256((ROOT/p).read_bytes()).hexdigest()} for p in
        ('theory285-spectral-design.md','theory285-spectral.md','apoly/theory285_spectral.py')]
    path=ROOT/'theory285-spectral.json'
    if path.exists(): raise RuntimeError('append a new receipt')
    path.write_text(json.dumps(obj,sort_keys=True,indent=2)+'\n')
    print({'exact_cases':count,'hostiles':bad})

if __name__=='__main__': build()
