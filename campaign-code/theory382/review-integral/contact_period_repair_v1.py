"""Changed original-torus-period quotient, independently checked on free words."""
from itertools import product
from pathlib import Path
import json
O=Path('campaign-code/theory382/review-integral')
def mul(x,y):return(x[0]+y[0],x[1]+y[1],x[2]+y[2]+x[0]*y[1])
def inv(x):return(-x[0],-x[1],-x[2]+x[0]*x[1])
images={1:(1,0,0),2:(0,1,0),3:(0,0,1)}
images.update({-i:inv(x) for i,x in list(images.items())})
def image(word):
    z=(0,0,0)
    for letter in word:z=mul(z,images[letter])
    return z
def substitute(word,positive):
    out=[]
    for letter in word:
        w=positive.get(abs(letter),(abs(letter),))
        out.extend(w if letter>0 else tuple(-x for x in w[::-1]))
    return tuple(out)
def reduce(word):
    out=[]
    for x in word:
        if out and out[-1]==-x:out.pop()
        else:out.append(x)
    return tuple(out)
moves=[('L',{1:(2,1,2)},{1:(-2,1,-2)},lambda a,b,c:(a,b+2*a,c+a*a)),('U',{2:(1,2,1)},{2:(-1,2,-1)},lambda a,b,c:(a+2*b,b,c+b*b))]
rows=[]
for name,m,mi,F in moves:
    count=0
    for n in range(5):
        for w in product((1,-1,2,-2,3,-3),repeat=n):
            assert image(substitute(w,m))==F(*image(w))
            assert reduce(substitute(substitute(w,m),mi))==reduce(w)
            count+=1
    assert image(substitute((3,),m))==(0,0,1)
    rows.append(dict(move=name,word_checks=count,original_t1_image=[0,0,1]))
assert image((1,2,-1,-2,-3))==(0,0,0)
for x in [1,2]:assert image((3,x,-3,-x))==(0,0,0)
out=dict(schema='Theory382OriginalTorusContactRepair-v1',status='PASS',automatic_promotions=0,scope='Changed quotient, supplementary to the sealed primary map.',rows=rows,original_t1_pi1_image=[0,0,1],source_t1_H1_rank=1,target_t1_H1_image=[0,0],nonfaithful_kernel_word=[1,2,-1,-2,-3],carrier_equivariance='based homotopy, not an exhibited strict equality',contact_theta='dc-a db; integral on central loop1, dtheta=-da wedge db',geometric_H1_or_Hodge_map_supplied=False)
(O/'contact-period-repair-checks-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS changed original torus quotient',sum(x['word_checks'] for x in rows),'word squares')
