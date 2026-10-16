from pathlib import Path
from collections import defaultdict,Counter
import json,gzip
D=Path(__file__).parent
data=json.load(gzip.open('campaign-code/theory422/integral-history/ns-full-braid-chains-v1.json.gz','rt'))
zero=(0,(0,)*98)
def decode(a):
    v=[0]*98
    for i,x in a[1]:v[i]=x
    return a[0],tuple(v)
def mul(a,b):return a[0]+b[0]+sum(a[1][i]*b[1][i+1]-a[1][i+1]*b[1][i] for i in range(0,98,2)),tuple(x+y for x,y in zip(a[1],b[1]))
gens=[(1,zero[1])]+[(0,tuple(int(i==j) for i in range(98))) for j in range(98)]
count=Counter()
for row in data['rows']:
    b=defaultdict(int);expected=defaultdict(int)
    def add(c,g,v):
        if g!=zero:b[(c,g)]+=v
    for s,c,g,h in row['bar2']:
        c,g,h=map(decode,(c,g,h))
        add(mul(c,g),h,s);add(c,mul(g,h),-s);add(c,g,s)
    for j,c,s in row['Fox']:
        expected[(decode(c),gens[j])]+=s
    b={k:v for k,v in b.items() if v};expected={k:v for k,v in expected.items() if v}
    assert b==expected
    count[row['family']]+=1
assert count=={'CR2':98,'CR3':4704,'SCR':49}
out={'schema':'Theory422IndependentBraidBarReview-v1','status':'PASS','all4851_normalized_bar_boundaries_equal_saved_Fox_1chains':True,'counts':dict(count),'geometric_loop_tethers_claimed':False,'automatic_promotions':0}
(D/'braid-bar-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent bar2 boundary equals Fox on all4851 relations')
