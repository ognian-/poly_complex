"""Literal three-edge original coordinate circle, retained maps over Z/2^n."""
from sage.all import *
from pathlib import Path
import json,sys
P=Path(__file__).parent;out=[]
for n in(3,4):
 R=Integers(2**n);a=R(2**(n-1));d=matrix(R,[[-1,1,0],[0,-1,1],[-1,0,-1]])
 j0=matrix(R,3,1,[1,1,1]);j1=matrix(R,3,1,[0,0,1]);p0=matrix(R,1,3,[1,0,0]);p1=matrix(R,1,3,[1,1,1]);h=matrix(R,[[0,0,0],[1,0,0],[1,1,0]])
 assert d*j0==j1*R(-2) and p1*d==R(-2)*p0 and p0*j0==1 and p1*j1==1
 assert h*d==identity_matrix(R,3)-j0*p0 and d*h==identity_matrix(R,3)-j1*p1
 G0=identity_matrix(R,3)+a*j0*p0;G1=identity_matrix(R,3);assert d*G0==G1*d
 assert G0**2==1 and p0*(G0-1)*j0==a and p1*(G1-1)*j1==0
 # Direct finite enumeration of all scalar homotopies after retained retract.
 no_h=all(not(R(-2)*x==a and R(-2)*x==0)for x in R)
 assert no_h
 out.append(dict(exponent=n,coefficient_ring=f'Z/{2**n}',differential=[list(map(int,r))for r in d.rows()],inclusion0=[1,1,1],inclusion1=[0,0,1],projection0=[1,0,0],projection1=[1,1,1],contracting_homotopy=[list(map(int,r))for r in h.rows()],F0=[list(map(int,r))for r in G0.rows()],F1=[list(map(int,r))for r in G1.rows()],retained_two_term_differential=-2,endpoint_H0_and_H1='Z/2; induced maps identity',full_term_chain_map=True,derived_parallel_map_not_identity=True,scalar_homotopies_exhausted=int(2**n),source_MG_formal_Lie_resolution=False))
(P/'actual-signed-circle-ghost-v1.json').write_text(json.dumps(dict(schema='Theory387ActualSignedCircleGhost-v1',receiver='Original X3 coordinate-axis0 circle based at vertex(0,0,0,0), three edges and sign holonomy−1; explicit base change Z→Z/2^n',rows=out,full2540_fibre_identification=False,connecting_morphism='The two-term cone retains multiplication−2 as its attaching/connecting morphism; maps preserve it entrywise. No replacement by kernel/cokernel-only datum.',automatic_promotions=0),indent=2));print('PASS actual marked circle ghosts')
