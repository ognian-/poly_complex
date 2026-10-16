from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('r','v','u','s'));r,v,u,s=R.gens();K=R.fraction_field();rows=[]
for m in [2,3,4]:
 T=matrix(R,m)
 for j in range(m-1):T[j+1,j]=1
 T[0,m-1]=v;I=identity_matrix(R,m);P=u*I-r*T;Q=s*I-v*T
 d1=P.augment(Q);d2=(-Q).stack(P);assert d1*d2==0 and T**m==v*I
 J=matrix(R,m,m,lambda i,j:int(i+j==m-1));assert J*T==T.T*J and J.det() in [1,-1]
 tr=u/r;e=matrix(K,[[tr**j for j in range(m)]]);ell=matrix(K,[[int(j==m-1)for j in range(m)]])
 fr=v-tr**m;gr=s-v*tr
 F1=block_matrix(K,[[-r*ell,-v*ell],[zero_matrix(K,1,m),e]])
 F2=-r*ell
 assert matrix(K,[[fr,gr]])*F1==e*d1
 assert F1*d2==matrix(K,[[-gr],[fr]])*F2
 # v chart, variable tv=s/v; domain generators P=u-rT,Q=s-vT.
 tv=s/v;ee=matrix(K,[[tv**j for j in range(m)]]);fv=v-tv**m;gv=u-r*tv
 G1=block_matrix(K,[[-r*ell,-v*ell],[ee,zero_matrix(K,1,m)]])
 G2=v*ell
 assert matrix(K,[[fv,gv]])*G1==ee*d1
 assert G1*d2==matrix(K,[[-gv],[fv]])*G2
 # Minimality at the missing conductor origin and the generic smooth rank.
 z={r:0,v:0,u:0,s:0};assert all(f.subs(z)==0 for f in d1.list()+d2.list())
 point={r:1,v:0,u:0,s:0};r1=d1.subs(point).rank();r2=d2.subs(point).rank()
 assert (r1,r2)==(m-1,m-1)
 # A wrong sign makes d1d2 nonzero in characteristic zero.
 assert d1*(Q.stack(P))!=0
 rows.append(dict(m=m,actual_A_stalk=m in [2,3],T=[list(map(str,row))for row in T],d1=[list(map(str,row))for row in d1],d2=[list(map(str,row))for row in d2],r_restriction=[ [list(map(str,row))for row in M]for M in [e,F1,F2]],v_restriction=[[list(map(str,row))for row in M]for M in [ee,G1,G2]],conductor_minimal_Betti=[m,2*m,m],smooth_fiber_Betti=[1,2,1],dualizing_pairing=[list(map(int,row))for row in J],wrong_Koszul_sign_rejected=True))
out=dict(schema='Theory426SameWConductorResolution-v1',status='PASS',rows=rows,receiver='Literal A_m normalization-pushforward affine chart A=Q[r,v,u,s], B=Q[r,t], v=t^m,u=rt,s=t^(m+1); m2,3 actual completed stalk models, m4 changed control',exactness='Let C=Q[r,v,t]/(t^m-v), finite free over Q[r,v] and isomorphic Q[r,t]. In C[u,s], u-rt and s-vt form a regular sequence (monic independent variables). Its Koszul resolution, restricted to A, gives the displayed finite free A resolution of B, including r=t=0. This is an exact resolution, not only a checked complex.',local_duality='The coefficient-of-t^(m-1) pairing on C is perfect, with anti-diagonal matrix J and JT=T^tJ. Dualizing the resolution identifies its dual with its shift by2. Thus Ext_A^i(B,A)=0 for i!=2 and Ext_A^2(B,A)=B on this affine model.',fiber_ext='At the conductor maximal ideal every entry of d1,d2 vanishes: the resolution is minimal, so Tor^A_i(B,k) and Ext_A^i(B,k) have dimensions(m,2m,m). At the displayed smooth point they are(1,2,1). These are residue-field Ext, not global self-Ext(B,B).',restriction='Displayed chain maps to the old r and v rank-one Koszul resolutions induce the literal evaluation t=u/r or s/v and hence are quasi-isomorphisms after localization. Their degree2 signs are verified.',guard='Actual completed stalk models and their algebraic presentations only. No proof these form a global algebraic cover of the original K3 product; eight double-point restrictions, compact global self-Ext, Cech d2, Atiyah trace and all16 semiregularity directions remain.',automatic_promotions=0,root_adjudicated=False)
(D/'conductor-resolution-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS same-W conductor finite resolutions and two puncture restrictions')
