#!/usr/bin/env python3
"""Read-free reconstruction of the Theory 150 septic bi-variation kernel."""
from __future__ import annotations

import itertools
import json


def mons(d):
    return [x for x in itertools.product(range(6), repeat=6) if sum(x) == d]


def shift(x, y):
    z = tuple(a+b for a,b in zip(x,y))
    return z if max(z) < 6 else None


def rank(d, y):
    return len({z for x in mons(d) if (z := shift(x,y)) is not None})


def mm(a,b):
    return [[sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))]
            for i in range(len(a))]


def kron(a,b):
    return [[a[i//len(b)][j//len(b)]*b[i%len(b)][j%len(b)]
             for j in range(len(a[0])*len(b[0]))] for i in range(len(a)*len(b))]


def main():
    G=(5,1,1,0,0,0);H=(0,0,0,5,1,1);GH=shift(G,H)
    N=[[0,1],[0,0]];I=[[1,0],[0,1]];Z=[[0]*4 for _ in range(4)]
    n1,n2=kron(N,I),kron(I,N)
    checks={
        "degree_seven":sum(G)==sum(H)==7,
        "independent":G!=H,
        "rank_G":rank(1,G)==5,
        "rank_H":rank(1,H)==5,
        "rank_GH":rank(1,GH)==4,
        "pure_G_zero":shift(G,G) is None,
        "pure_H_zero":shift(H,H) is None,
        "selected_mixed":shift((0,1,0,0,0,0),GH) is not None,
        "commuting_N":mm(n1,n2)==mm(n2,n1),
        "square_zero":mm(n1,n1)==Z and mm(n2,n2)==Z,
        "mixed_N_nonzero":mm(n1,n2)!=Z,
    }
    print(json.dumps({"checks":checks,"passed":sum(checks.values()),
                      "failures":sum(not x for x in checks.values())},sort_keys=True))
    raise SystemExit(0 if all(checks.values()) else 1)


if __name__=="__main__": main()
