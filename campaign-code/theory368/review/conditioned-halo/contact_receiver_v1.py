#!/usr/bin/env python3
"""Exact changed nilpotent/contact receiver; not a CMC/RDIC theorem."""
from pathlib import Path
from itertools import product
from fractions import Fraction as Q
from hashlib import sha256
import datetime
import json

HERE=Path(__file__).resolve().parent
def pin(p):
    b=Path(p).read_bytes()
    return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def hm(g,h):
    a,b,c=g; A,B,C=h
    return a+A,b+B,c+C+a*B
def hi(g):
    a,b,c=g; return -a,-b,-c+a*b
def real(g,h):
    x,y,t=g; X,Y,T=h
    return x+X,y+Y,t+T+y*X-x*Y
def embed(g):
    a,b,c=g; return a,b,a*b-2*c
def word(w):
    out=(0,0,0)
    for letter in w: out=hm(out,(1,0,0) if letter=='X' else (0,1,0))
    return out
def horizontal(start,dx,dy):
    x,y,t=start
    # Integral of dt=y dx-x dy along the actual straight horizontal lift.
    return x+dx,y+dy,t+y*dx-x*dy
def rectangle(A,B):
    p=(0,0,0); states=[p]
    for dx,dy in ((A,0),(0,B),(-A,0),(0,-B)):
        p=horizontal(p,dx,dy);states.append(p)
    return states
def main():
    choice=HERE/'orthogonal-constructor-choice-v1.json'
    assert json.loads(choice.read_text())['automatic_promotions']==0
    coords=list(product(range(-2,3),repeat=3))
    images={embed(g) for g in coords}; assert len(images)==len(coords)
    pairs=0
    for g,h in product(coords,repeat=2):
        assert embed(hm(g,h))==real(embed(g),embed(h)); pairs+=1
    for g in coords:
        assert hm(g,hi(g))==(0,0,0)==hm(hi(g),g)
    x,y=(1,0,0),(0,1,0)
    comm=hm(hm(hm(x,y),hi(x)),hi(y))
    assert comm==(0,0,1) and embed(comm)==(0,0,-2)
    boxes=[]
    for A,B in product(range(-4,5),repeat=2):
        states=rectangle(A,B)
        assert states[-1]==(0,0,-2*A*B)
        boxes.append(dict(A=A,B=B,states=states,oriented_central_height=-2*A*B))
    first,second='XYYX','YXXY'
    assert first!=second and word(first)==word(second)==(2,2,2)
    assert embed(word(first))==embed(word(second))==(2,2,0)
    moments=[]
    for w in (first,second):
        values=[1 if a=='X' else 2 for a in w]
        moments.append([sum(Q((j+1)**(k+1)-j**(k+1),k+1)*c
                            for j,c in enumerate(values)) for k in range(4)])
    assert moments[0][:2]==moments[1][:2] and moments[0][2:]!=moments[1][2:]
    out=dict(schema='Theory368ContactCentralReceiverExactReceipt-v1',
             created_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),
             status='PASS',authoritative=False,automatic_promotions=0,
             source_probe_pin=pin(HERE/'orthogonal-exact-source-probe-v1.json'),
             choice_pin=pin(choice),code_pin=pin(__file__),
             pairs=pairs,inverse_fixtures=len(coords),faithful_finite_embedding_count=len(images),
             integral_group_law='(a,b,c)(A,B,C)=(a+A,b+B,c+C+aB)',
             source_coordinate_embedding='z=(a+ib,0), t=ab-2c in real H2',
             nonzero_central_commutator=comm,source_height=embed(comm)[2],
             contact_form='dt+xdy-ydx',horizontal_bracket='[X,Y]=-2 d/dt',
             rectangular_paths=boxes,
             positive_word_collision={'first':first,'second':second,'same_Heis_endpoint':word(first),
                 'marked_time_moments':[[str(t) for t in row] for row in moments]},
             complete_history_observer=False,original_poly_Q_map=False,
             CMC_Jacobi_Rdic_or_benchmark_theorem_imported=False,
             actual_n1_lineage_not_source_n_ge_2_boundary=True,
             formal_kernel_verified=False,
             authority='Exact integer/rational path fixtures; general group/contact identities in separate written proof')
    with (HERE/'contact-central-receipt-v1.json').open('x') as f:
        json.dump(out,f,indent=2,sort_keys=True);f.write('\n')
    print('PASS: faithful integral contact embedding, signed central loops and positive-word collision')
if __name__=='__main__':main()
