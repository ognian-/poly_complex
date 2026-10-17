#!/usr/bin/env python3
"""Small exact stress controls; not a standing-client discharge checker."""
import itertools
import json
import math
from functools import reduce

rows=[]
for g in [-3,-1,0,1]:
    d=[[0,0,g],[-2*g,0,-g*g],[0,0,0]]
    entries=[abs(x) for row in d for x in row]
    minors=[abs(d[a][c]*d[b][e]-d[a][e]*d[b][c])
            for a,b in itertools.combinations(range(3),2)
            for c,e in itertools.combinations(range(3),2)]
    first=reduce(math.gcd,entries,0)
    second=reduce(math.gcd,minors,0)
    assert (first,second)==(abs(g),2*g*g)
    rows.append(dict(g=g,differential=d,entry_gcd=first,two_minor_gcd=second,
                     smith_nonzero=[first,second//first] if first else [],
                     coefficient_guard='2g must be a unit for the inherited four-free-class contraction'))

lie=dict(coefficient_ring='Z/14',homology='Z/2',candidate_scalar=7,
         multiplication_on_homology=[(7*x)%2 for x in range(2)],
         inverse_candidates_mod14=[x for x in range(14) if (7*x)%14==1],
         inference='Identity on the displayed Z/2 homology does not give a normalized integral 1/7 projector or a global building map.')
assert lie['multiplication_on_homology']==[0,1]
assert lie['inverse_candidates_mod14']==[]

cond=dict(coefficient_ring='Z_2',tower='T_n=Z_2/(2^n)',tensor='ordinary localization tensor with Q_2',
          finite_annihilator_checks=[dict(n=n,annihilator=2**n,
              all_residues_annihilated=all((2**n*x)%(2**n)==0 for x in range(2**n))) for n in range(1,5)],
          proof='For every n, 2^n annihilates T_n and is invertible in Q_2, so Q_2 tensor T_n=0. The compatible system 1 mod 2^n represents 1 in lim T_n=Z_2. Hence Q_2 tensor lim T_n=Q_2, whereas lim(Q_2 tensor T_n)=0.',
          guard='This ordinary algebraic tensor separator does not refute finite-perfect relative derived solid tensor exchange. It prevents erasing coefficient, completion, category and order-of-operation guards.',
          native_realization_supplied=False)
assert all(x['all_residues_annihilated'] for x in cond['finite_annihilator_checks'])

print(json.dumps(dict(schema='Theory431BlindReceiverStressControls-v1',
                     status='PASS',kahler=rows,discrete_lie=lie,condensed=cond,
                     authority='exact finite controls plus written algebraic limit argument; advisory only',
                     automatic_promotions=0,hard_obligations_discharged=[]),indent=2,sort_keys=True))
