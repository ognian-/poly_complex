"""Independent rational weight-nine matching and integral eight-column window."""
from pathlib import Path
from functools import lru_cache
from collections import defaultdict
import json
from sage.all import QQ,ZZ,matrix
O=Path('campaign-code/theory382/review-integral');B=Path('campaign-code/theory382/integral-history')
old=json.loads(Path('campaign-code/theory380/integral-history/heisenberg-all-weight7-v1.json').read_text())
mid=json.loads(Path('campaign-code/theory381/integral-history/heisenberg-weight8-v1.json').read_text())
new=json.loads((B/'heisenberg-weight9-v1.json').read_text())
def de(z):return {tuple(t['word']):QQ(t['coefficient']) for t in z}
def plus(*args):
    o=defaultdict(QQ)
    for p,c in args:
        for w,v in p.items():o[w]+=c*v
    return {w:v for w,v in o.items() if v}
def mul(p,q):
    o=defaultdict(QQ)
    for w,a in p.items():
        for v,b in q.items():o[w+v]+=a*b
    return {w:v for w,v in o.items() if v}
def br(p,q):return plus((mul(p,q),1),(mul(q,p),-1))
def substitute(p,m):
    o={}
    for w,c in p.items():
        v={():c}
        for g in w:v=mul(v,m[g])
        o=plus((o,1),(v,1))
    return o
gens=tuple(old['degree2_generators']);wt={g:3 for g in 'ABCD'}|{'T':4,'x':1,'y':1}
@lru_cache(None)
def words(n):
    if n==0:return ((),)
    return tuple((g,)+v for g in gens if wt[g]<=n for v in words(n-wt[g]))
def ly(w):return all(w<w[j:]+w[:j] for j in range(1,len(w)))
@lru_cache(None)
def lie(w):
    if len(w)==1:return {w:QQ(1)}
    suffix=max((w[j:] for j in range(1,len(w)) if ly(w[j:])),key=len);prefix=w[:-len(suffix)];assert ly(prefix)
    return br(lie(prefix),lie(suffix))
ws=[w for w in words(9) if ly(w)];basis=[lie(w) for w in ws];assert len(ws)==670
faces=[{g:de(z) for g,z in f.items()} for f in old['degree2_faces']]
ims=[[substitute(z,f) for f in faces] for z in basis];rows=sorted({(k,w) for im in ims for k,z in enumerate(im) for w in z});ri={v:i for i,v in enumerate(rows)}
M=matrix(QQ,len(rows),len(basis),{(ri[k,w],j):c for j,im in enumerate(ims) for k,z in enumerate(im) for w,c in z.items()},sparse=True)
rank=M.rank();assert rank==582
cycles=[de(z) for z in new['full_cycle_basis']];fresh=[de(z) for z in new['new_filler_cycles']]
known=[br(br(de(z),{(g,):QQ(1)}),{(h,):QQ(1)}) for z in old['cycles'] for g in ['x','y'] for h in ['x','y']]+[br(de(z),{(g,):QQ(1)}) for z in mid['new_filler_cycles'] for g in ['x','y']]
for z in cycles+fresh+known:assert all(not substitute(z,f) for f in faces)
def primitive(p):
    o=defaultdict(QQ)
    for w,c in p.items():
        for mask in range(1,2**len(w)-1):
            l=tuple(g for i,g in enumerate(w) if mask>>i&1);r=tuple(g for i,g in enumerate(w) if not mask>>i&1);o[l,r]+=c
    return not any(o.values())
assert all(primitive(z) for z in cycles+fresh)
monos=sorted(set().union(*(z.keys() for z in cycles+known+fresh)))
def rk(zs):return matrix(QQ,len(monos),len(zs),lambda i,j:zs[j].get(monos[i],0)).rank()
assert rk(cycles)==88 and rk(known)==48 and rk(known+fresh)==88
for j,z in enumerate(fresh):
    assert [de(new['new_degree3_faces'][i][f'W{j}']) for i in range(4)]==[z,{},{},{}]
    assert all(c.denominator()==1 for c in z.values())
deg3=[{g:de(z) for g,z in f.items()} for f in old['degree3_faces']]
for i,z in enumerate(old['cycles']):
    for g in ['x','y']:
        for h in ['x','y']:
            lift=br(br({(f'U{i}',):QQ(1)},{(g,):QQ(1)}),{(h,):QQ(1)})
            assert [substitute(lift,f) for f in deg3]==[br(br(de(z),{(g,):QQ(1)}),{(h,):QQ(1)}),{},{},{}]
window=fresh[:8];wr=sorted(set().union(*(z.keys() for z in window)));W=matrix(ZZ,len(wr),8,lambda i,j:window[j].get(wr[i],0));ds=[d for d in W.elementary_divisors() if d];assert len(wr)==321 and ds==[1]*8
out=dict(schema='Theory382IndependentLieReview-v1',status='PASS',weighted_Lyndon_dimension=670,joint_face_rank=int(rank),kernel_dimension=88,stored_cycle_rank=88,known_bracket_rank=48,new_complement_fillers=40,brackets_plus_new_rank=88,primitive_checks=len(cycles)+len(fresh),integral_window=dict(rows=321,columns=8,smith_nonzero=list(map(int,ds))),automatic_promotions=0,qualification='Rational weight9 completion by the stated attachments. Eight-column integral saturation is a bounded associative-word lattice window; neither full integral Lie kernel nor minimum filler count nor all-weight resolution follows.')
(O/'independent-lie-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent weight9 and integral window')
