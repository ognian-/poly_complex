"""New literal refined-grid cover; all signed integral transfer identities."""
from itertools import product, combinations
from collections import Counter
from pathlib import Path
from hashlib import sha256
import json, time

D=Path(__file__).resolve().parent
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(D.parents[2])),bytes=len(b),sha256=sha256(b).hexdigest())
def cells(n,d):
    return product(product(range(n),repeat=4),combinations(range(4),d))
def boundary(n,cell):
    v,I=cell;out=Counter()
    for j,a in enumerate(I):
        J=I[:j]+I[j+1:];w=list(v);w[a]=(w[a]+1)%n
        s=(-1)**j;out[(tuple(w),J)]+=s;out[(v,J)]-=s
    return {k:v for k,v in out.items()if v}
def P(c):
    v,I=c;return(tuple(a%3 for a in v),I)
def deck(c,a):
    v,I=c;return(tuple((x+3*y)%6 for x,y in zip(v,a)),I)
DECK=list(product(range(2),repeat=4))
def T(c):
    v,I=c;return {(tuple(x+3*y for x,y in zip(v,a)),I):1 for a in DECK}
def apply(col,c):
    out=Counter()
    for a,n in c.items():
        for b,m in col(a).items():out[b]+=n*m
    return {a:n for a,n in out.items()if n}
def pcol(c):return{P(c):1}
def main():
    goal=D/'cover-transfer-independent-goal-v1.json';assert json.load(open(goal))['frozen_after_source_before_code']
    started=time.perf_counter();checks=Counter();counts={3:[],6:[]}
    for d in range(4):
        base=list(cells(3,d));refined=list(cells(6,d));counts[3].append(len(base));counts[6].append(len(refined))
        for c in base:
            assert apply(pcol,T(c))=={c:16};checks['PT']+=1
            actual=Counter()
            for a,n in T(c).items():
                for b,m in boundary(6,a).items():actual[b]+=n*m
            actual={a:n for a,n in actual.items()if n}
            expected=apply(T,boundary(3,c))if d else{}
            assert actual==expected;checks['dT']+=1
        for c in refined:
            assert apply(T,pcol(c))==dict(Counter(deck(c,a)for a in DECK));checks['TP']+=1
            assert boundary(3,P(c))==apply(pcol,boundary(6,c));checks['dP']+=1
        print('CHECKPOINT literal-cover degree',d,len(base),len(refined),flush=True)
    assert counts[3]==[81,324,486,324]and counts[6]==[1296,5184,7776,5184]
    out=dict(schema='Theory368LiteralIntegralCoverTransfer-v1',status='PASS',automatic_promotions=0,
             independent_goal=pin(goal),code=pin(Path(__file__).resolve()),coefficient='Z',
             counts=counts,checks=dict(checks),deck_group='(Z/2)^4',cover_index=16,
             domain_H3_rank=1299,codomain_H3_rank=84,nonzero_inverse_degree_integral=False,
             native_checker_calls=0,broader_parent_closed=False,elapsed_seconds=time.perf_counter()-started)
    with(D/'literal-cover-transfer-receipt-v1.json').open('x')as f:json.dump(out,f,sort_keys=True,indent=2);f.write('\n')
    print('PASS all literal refined cover and transfer squares',dict(checks))
if __name__=='__main__':main()
