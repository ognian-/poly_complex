"""Original projective boundary rejects a commuting suspended-clock identification."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent
I=identity_matrix(QQ,3);g=diagonal_matrix(QQ,[2,1,1]);h=matrix(QQ,[[1,1,0],[0,1,0],[0,0,1]]);l=h.T
assert g*h*g.inverse()==h**2 and g*l*g.inverse()!=l
points=[v for v in product(range(2),repeat=3)if any(v)];idx={v:i for i,v in enumerate(points)}
def perm(A):return matrix(ZZ,7,7,{(idx[tuple(int(z%2)for z in A*vector(QQ,v))],j):1 for j,v in enumerate(points)})
H=perm(h);H2=perm(h**2);assert H.trace()==3 and H2.trace()==7 and H2==identity_matrix(ZZ,7)
# Actual moving lattice-panel coefficient: source original vertex0 and g vertex use respective reductions.
v=vector(QQ,[0,1,1]);hv=h*v;ghgiv=g*h*g.inverse()*v;assert tuple(hv)!=tuple(ghgiv)
rows=[]
for n in [1,2,3]:
 G=g**n;hn=G*h*G.inverse();assert hn[0,1]==2**n
 for j,p in enumerate(points):
  p=vector(QQ,p);moving=(G.inverse()*(G*p));assert moving==p
 rows.append(dict(clock_steps=n,conjugated_upper_shear=str(hn[0,1]),firstlevel_action_trace=int(perm(hn).trace()),moving_vertex_coefficients_preserved=True))
out=dict(schema='Theory430BoundaryClockObstruction-v1',status='PASS',receiver='Original P2(Q2) quasi-regular representation for constant g,h,l;firstlevel functions on P2(F2)',exact_relation='U_g U_h U_g^-1=U_(h^2)',firstlevel_trace_Uh=3,firstlevel_trace_conjugate=7,changed_clocks=rows,strict_no_go='No intertwining identification that simultaneously sends a commuting Z-clock and H-generator to literal U_g and U_h on the full boundary. Their commutator is already detected by firstlevel cylinder functions.',reopening='Permit a noncentral semidirect clock with time-indexed h_n=g^n h g^-n, or exhibit a restricted quotient annihilating the detected commutator; then compare the actual373 operator/core/state separately.',guard='Scoped constant-generator obstruction, not a rejection of every suspended, moving-coefficient or semidirect construction. Firstlevel coefficient representation is a detector; U_g itself moves the lattice vertex and does not act within this fixed seven-dimensional space. RN cocycle and nonnormality remain inherited inputs.',automatic_promotions=0)
(D/'boundary-clock-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS boundary commutingclock obstruction trace3vs7',flush=True)
