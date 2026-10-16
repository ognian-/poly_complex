"""Exact intersections of the two displayed elliptic loops and their lifts."""
from sage.all import QQ, RealIntervalField, ComplexIntervalField, matrix, ZZ
from itertools import product
from pathlib import Path
import json

RF=RealIntervalField(160);CF=ComplexIntervalField(160);ii=CF.gen()
x=5*RF(231).sqrt()/64;y=RF(103)/64
rows=[]
for sx in [1,-1]:
    v=sx*x+ii*y;z=v-2*ii
    wa=3*v*(1+1/v**2).sqrt()*(1+v**2/9).sqrt()
    wb=ii*RF(15).sqrt()*z*(1+1/z**2).sqrt()*(1+z/(3*ii)).sqrt()*(1+z/(5*ii)).sqrt()
    ratio=wa/wb
    same=ratio.real().lower()>0
    opposite=ratio.real().upper()<0
    assert same!=opposite
    # Squaring gives the same quartic exactly by the displayed identities;
    # a strict sign therefore distinguishes equality from opposition.
    determinant=-2*sx*x
    orientation=1 if determinant.lower()>0 else -1
    rows.append(dict(x_sign=sx,same_E0_point=same,
                     tangent_determinant_sign=orientation,
                     ratio_real_interval=[str(ratio.real().lower()),str(ratio.real().upper())]))
assert sum(r['same_E0_point'] for r in rows)==1
base_intersection=sum(r['tangent_determinant_sign'] for r in rows if r['same_E0_point'])
assert base_intersection==-1
G=list(product(range(2),range(3),range(3)))
mod=(2,3,3)
def add(a,b):return tuple((x+y)%m for x,y,m in zip(a,b,mod))
def multiple(n,a):return tuple(n*x%m for x,m in zip(a,mod))
def cosets(generator):
    H={multiple(n,generator) for n in range(6)}
    assert len(H)==6
    rest=set(G);out=[]
    while rest:
        g=min(rest);c={add(g,h) for h in H};out.append(c);rest-=c
    return out
A=cosets((1,1,0));B=cosets((1,2,1))
cross=[[base_intersection*len(a&b) for b in B] for a in A]
assert cross==[[-2]*3]*3
M=matrix(ZZ,6,6)
for i in range(3):
    for j in range(3):M[i,3+j]=cross[i][j];M[3+j,i]=-cross[i][j]
S=M.smith_form()[0]
assert M.rank()==2
assert [abs(S[i,i]) for i in range(2)]==[2,2]
out=dict(schema='Theory423NSGeometricLiftIntersection-v1',status='PASS',
 automatic_promotions=0,root_adjudicated=False,
 base_intersections=rows,base_oriented_intersection=base_intersection,
 deck_group='C2xC3xC3',a_cosets=[sorted(c) for c in A],b_cosets=[sorted(c) for c in B],
 crossing_matrix=cross,integral_pairing=[list(map(int,row)) for row in M.rows()],
 rank=2,nonzero_smith_factors=[2,2],
 transfer_intersection=sum(map(sum,cross)),
 transfer_projection_degree=18,
 interpretation='Each actual lifted component has6turns; at the unique base crossing every coset pair meets in2sheets. The two full transfers intersect-18, agreeing with degree18 projection formula.',
 guards=['Cosets are labeled at a common actual intersection point; paths along the displayed loops supply tethers.',
 'The restricted6cycle pairing has rank2; its radical does not prove4homologyrelations.',
 'Intersection2 does not establish primitive or symplectic integralbasis.',
 'Original98/18/84/134 and Work2/K3/octic markings remain separate comparisons.'])
p=Path('campaign-code/theory423/root/ns-intersection-output-v1.json');assert not p.exists()
p.write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print(json.dumps(dict(status='PASS',base_intersection=base_intersection,
                     cross=cross,transfer_intersection=-18,rank=2)))
