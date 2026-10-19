"""Independent normal-bundle and proper-intersection Gram reconstruction."""
from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('ci',D/'check_complete_intersection_v1.py');ci=importlib.util.module_from_spec(sp);sp.loader.exec_module(ci)
L,R,x,F,z,c,s=ci.setup();A=x[0]*x[1];B=x[3]*x[4];U=x[0]**4+x[1]**4;V=x[3]**4+x[4]**4;roots=[c,-c,z**2*c,-z**2*c]
Zs=[];maps=[]
for cc in roots:
 t=cc**2/s;fs=[x[2]**2-cc*A,x[5]**2-cc*B,U-t*V]
 gs=[-sum(x[2]**(2*(3-j))*(cc*A)**j for j in range(4)),-sum(x[5]**(2*(3-j))*(cc*B)**j for j in range(4)),U+t*V]
 I=R.ideal(fs);Zs.append(I)
 # Since g's have no common projective zero on Z, the normal map to O(8)
 # is surjective and Z embeds regularly with codimension2 in X.
 assert R.ideal(fs+gs).saturation(R.ideal(x))[0]==R.ideal(1)
P=PowerSeriesRing(QQ,'h',default_prec=3);h=P.gen();chern=((1+2*h)**2*(1+4*h)/(1+8*h)).truncate(3)
assert chern[2]==20 and 16*chern[2]==320
G=matrix(ZZ,4,4);pairs=[]
for i in range(4):
 G[i,i]=320
 for j in range(i):
  Q=Zs[i]+Zs[j];proj=Q.saturation(R.ideal(x))[0]
  if roots[i]**2!=roots[j]**2:
   assert proj==R.ideal(1);length=0;redpoints=0
  else:
   assert Q.dimension()==1
   length=ZZ(Q.hilbert_polynomial());redpoints=ZZ(Q.radical().hilbert_polynomial())
   assert length==64 and redpoints==16
  G[i,j]=G[j,i]=length;pairs.append(dict(i=i,j=j,intersection_length=int(length),reduced_support_points=int(redpoints)))
T=PolynomialRing(QQ,names=('u','v'));u,v=T.gens();assert T.ideal(u*u,v*v).vector_space_dimension()==4
assert list(G)==list(matrix(ZZ,[[320,64,0,0],[64,320,0,0],[0,0,320,64],[0,0,64,320]]))
total=24**2*8-2*24*64+sum(G.list());assert total==3072
out=dict(schema='Theory435OcticIndependentGeometricGram-v1',status='PASS',normal_bundle_surjection_checked=True,
 normal_total_chern=str(chern),residual_self_intersection=320,proper_pair_intersections=pairs,
 residual_intersection_Gram=[list(map(int,row))for row in G.rows()],opposite_root_transverse_length=4,
 actual_surface_Chow_identity='S=24h²-sumZ_c',self_intersection=int(total),ambient_self_intersection=2048,primitive_square=1024,
 source_intersection_formula_used=False,proof_boundary='Uses standard lci self-intersection formula and proper intersection multiplicities in smooth X; exact finite algebra is not a formal proof of those standard theorems.',
 authority='independent written geometric reconstruction plus exact ideal checks; root review pending',automatic_promotions=0)
(D/'geometric-gram-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({'status':out['status'],'self_intersection':int(total)}))
