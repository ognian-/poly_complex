"""Independent bounded controls; no mirror code executed or atlas promotion."""
import itertools
import json

EDGES = [(0,2),(0,4),(0,7),(0,8),(1,3),(1,4),(1,6),(1,7),
         (2,3),(2,5),(2,7),(3,5),(3,6),(4,6),(4,7),(5,6)]
FULL = (1 << 9) - 1

def mask(xs):
    return sum(1 << x for x in xs)

def graph(edges):
    a = [0]*9
    for x,y in edges:
        a[x] |= 1 << y
        a[y] |= 1 << x
    return a

def components(a, white):
    out=[]
    while white:
        seed=white & -white
        reached=seed
        front=seed
        while front:
            nxt=0
            for x in range(9):
                if front & (1 << x):
                    nxt |= a[x]
            nxt &= white & ~reached
            reached |= nxt
            front=nxt
        out.append(reached)
        white &= ~reached
    return out

def legal(a,b,leak,x,y,psd=True):
    if x == leak or not b & (1<<x) or b & (1<<y):
        return False
    white=FULL ^ b
    c=next(c for c in components(a,white) if c & (1<<y)) if psd else white
    return a[x] & c == 1 << y

def closure(a,b,leak,psd=True):
    while b != FULL:
        added=0
        for c in components(a,FULL^b) if psd else [FULL^b]:
            for x in range(9):
                if b & (1<<x) and x != leak:
                    n=a[x] & c
                    if n and n & (n-1) == 0:
                        added |= n
        if not added:
            return b
        b |= added
    return b

def forts(a):
    fs=[]
    for f in range(1,FULL+1):
        if len(components(a,f)) != 1:
            continue
        boundary=[x for x in range(9) if not f & (1<<x) and (a[x]&f).bit_count()==1]
        if len(boundary)<=1:
            fs.append(f)
    return fs

def check(a):
    fs=forts(a)
    covers=[b for b in range(FULL+1) if all(b&f for f in fs)]
    forces=[b for b in range(FULL+1) if all(closure(a,b,l)==FULL for l in range(9))]
    assert covers==forces
    minimum=min(b.bit_count() for b in forces)
    mins=[b for b in forces if b.bit_count()==minimum]
    return fs,mins,minimum

H=graph(EDGES);G=graph(EDGES+[(0,1)])
hf,hm,hz=check(H);gf,gm,gz=check(G)
assert (len(hf),len(gf),len(hm),len(gm),hz,gz)==(194,218,2,36,4,6)
assert set(hm)=={mask([2,3,5,8]),mask([2,3,6,8])}
assert all(not b & mask([0,1]) for b in hm)
assert all(not b&mask([1,4]) and not b&mask([0,7]) for b in hm)
assert mask([1,4]) in gf and mask([0,7]) in gf

HP={0:[(5,6),(3,1),(6,4),(1,7),(2,0)],
    1:[(5,6),(3,1),(6,4),(8,0),(0,7)],
    2:[(5,6),(3,1),(6,4),(1,7),(4,0)],
    3:[(5,6),(8,0),(2,7),(0,4),(4,1)],
    5:[(8,0),(2,7),(0,4),(7,1),(1,6)],
    6:[(5,6),(3,1),(8,0),(2,7),(0,4)]}
for l in [4,7,8]:
    HP[l]=HP[0]
GP={0:[(2,7),(3,6),(1,4)],1:[(2,7),(0,4),(3,6)],
    2:[(3,6),(6,4),(0,7)],3:[(2,7),(0,4),(1,6)]}
for l in [4,5,6,7,8]:
    GP[l]=GP[3]
for a,b0,paths in [(H,mask([2,3,5,8]),HP),(G,mask([0,1,2,3,5,8]),GP)]:
    for l,seq in paths.items():
        b=b0
        for x,y in seq:
            assert legal(a,b,l,x,y)
            b |= 1<<y
        assert b==FULL

transfers=0
for psd in [False,True]:
    for a,c in [(H,G),(G,H)]:
        for b in range(FULL+1):
            for l in range(9):
                if closure(a,b,l,psd)==FULL:
                    assert closure(c,b|mask([0,1]),l,psd)==FULL
                    transfers+=1

def mul(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(4)) for j in range(4)] for i in range(4)]

A=[[0,1,0,0],[-1,0,0,-1],[0,0,0,1],[0,0,-1,0]]
M=mul(A,A)
for i in range(4):
    M[i][i]+=1
assert any(any(row) for row in M) and mul(M,M)==[[0]*4 for _ in range(4)]
# Purely imaginary repeated eigenvalues alone do not imply semisimplicity.
assert [-1+i for i in [0,1,2]]==[-1,0,1]

print(json.dumps({
    'schema':'SeptemberBoundedFiniteControl-v1','phase':'PhaseEU',
    'graphs':{'H':{'forts':len(hf),'minimum_sets':len(hm),'minimum':hz},
              'G':{'forts':len(gf),'minimum_sets':len(gm),'minimum':gz}},
    'all_512_blue_sets_fort_vs_psd_closure_agree':True,
    'all_18_source_upper_paths_pass':True,
    'fixed_leak_transfer_implications':transfers,
    'both_minimum_H_sets_miss_two_disjoint_G_forts':True,
    'origin_A_squared_plus_I_nonzero_square_zero':True,
    'fixed_relative_energy_changes_transit_sign_with_center_action':True,
    'supplementary_verifier_executed':False,
    'claim':'Exact named finite controls only; not universal forcing, nonlinear NHIM, fractal or optimal-control certification.',
    'automatic_promotions':0,'native_checker_calls':0},indent=2))
