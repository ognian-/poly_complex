from sage.all import *
from pathlib import Path
from itertools import combinations,product
from collections import defaultdict
import json,gzip,importlib.util
P=Path(__file__).parent;G=P.parent/'geometry';out={}
def save(k,v):out[k]=v;(P/'misc-receipts-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(k,v,flush=True)
bar=json.load(gzip.open(G/'bar-operand-probe-v1.json.gz','rt'))
def decode(rows):return {tuple((tuple(a),tuple(I))for a,I in x['cells']):x['coefficient']for x in rows}
z=decode(bar['signed_geometric_F3']);fd=decode(bar['signed_geometric_F3d']);rhs=decode(bar['signed_geometric_lower_terms']);chars=[(-1,1,1,1),(1,-1,1,1),(1,1,1,-1)];dz=defaultdict(int)
for cs,c in z.items():
 degree=0
 for j,(v,I)in enumerate(cs):
  for pos,ax in enumerate(I):
   J=I[:pos]+I[pos+1:];w=list(v);w[ax]=(w[ax]+1)%3;s=(-1)**(degree+pos)
   dz[cs[:j]+((tuple(w),J),)+cs[j+1:]]+=c*s*(chars[j][ax]if v[ax]==2 else 1);dz[cs[:j]+((v,J),)+cs[j+1:]]-=c*s
  degree+=len(I)
for cs,c in fd.items():dz[cs]-=c
assert {k:v for k,v in dz.items()if v}==rhs
spec=importlib.util.spec_from_file_location('barlocal','campaign-code/theory385/geometry/bar_bilinear_v1.py');bb=importlib.util.module_from_spec(spec);spec.loader.exec_module(bb);C=bb.C;k3=dict(bar['ordinary_K3_candidate']);seam=C.top_dual()[('torus',(0,1,3))];pulled=bb.pull(3,seam,5);expected=C.add((pulled,-1),(seam,125));assert C.delta(2,k3)==expected
hh=bar['ordinary_H2_00'];assert C.delta(0,dict(hh['bilinear_H2']))==dict(hh['corrected_defect'])
save('bar',{'ordinary_K3_terms':len(k3),'ordinary_H2_terms':len(hh['bilinear_H2']),'signed_F3d_terms':len(fd),'exact_boundary_identity':True,'no_signed_bar_intertwiner':True})
# Verify retained polygon cycles and periods against newly formed boundary maps.
pp=json.load(open(G/'period-disk-probes-v1.json'))['periods'];offset=[1,0,3,0];edges=[(j,k)for j in range(4)for k in range(6)];ix={e:i for i,e in enumerate(edges)};b1=matrix(ZZ,6,24);b2=matrix(ZZ,24,6);faces=[]
for j,(a,k)in enumerate(edges):b1[k,j]-=1;b1[(k+offset[a])%6,j]+=1
for k in range(6):
 v=k;face=[]
 for a,s in [(0,1),(1,1),(0,-1),(1,-1),(2,1),(3,1),(2,-1),(3,-1)]:
  if s<0:v=(v-offset[a])%6
  e=ix[a,v];b2[e,k]+=s;face.append((e,s))
  if s>0:v=(v+offset[a])%6
 assert v==k;faces.append(face)
cy=matrix(ZZ,pp['symplectic_integral_cycles']);co=matrix(ZZ,pp['dual_cochains']);assert b1*cy.T==0 and co*b2==0 and co*cy.T==1
def cup(x,y):return sum(s*t*(x[e]*y[f]-y[e]*x[f])for face in faces for j,(f,t)in enumerate(face)for e,s in face[:j])/2
J=matrix(ZZ,14,lambda i,j:cup(co[i],co[j]));assert J==matrix(ZZ,pp['symplectic_cup']) and abs(J.det())==1
K=CyclotomicField(6);zz=K.gen();sig=vector(K,[zz**i for i in range(6)]+[0]*18);gauge=vector(K,[(6+9*zz)*(zz**i-1)/19 for i in range(6)]);assert cy*(sig+b1.T*gauge)==cy*sig
N2=matrix(ZZ,pp['full_H1_correspondence_matrix_twice_N']);assert N2*N2==12*N2 and N2.rank()==4
oldproper=json.load(open('campaign-code/theory386/geometry/character-proper-projector-v1.json'));deck=matrix(ZZ,oldproper['deck_H1']);assert deck**6==1
explicitN=2+deck-deck**2-2*deck**3-deck**4+deck**5;assert N2==2*explicitN
save('proper_periods',{'marked_dual_cycles':14,'new_cellular_boundaries_verified':True,'symplectic_cup_unimodular':True,'gauge_denominator':19,'correspondence_rank':4,'explicit_proper_divisor':'2*(2Delta+Gamma_g-Gamma_g2-2Gamma_g3-Gamma_g4+Gamma_g5)' ,'squared_action':'(2N)^2=12(2N)','harmonic_realization':'Hodge-theoretic existence and exact cohomological periods only; Green values absent'})
# Cubic family exclusion is witnessed already by constant coefficient2.
frozen=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(QQ,'x',6);F=R(frozen['integral_cubic']);S=PolynomialRing(QQ,'a,b,c,u,v,w');a,b,c,u,v,w=S.gens();sub=R.hom([u*u,v*v,w*w,a*u*v,b*u*w,c*v*w],S)(F);coeffs=[sub.coefficient({u:i,v:j,w:6-i-j})for i in range(7)for j in range(7-i)];assert S(2)in coeffs
T=PolynomialRing(QQ,'y',5);y=T.gens();ff=R.hom([*y,2*y[4]],T)(F);quad=y[0]*y[1]-y[2]**2+y[3]*y[4];assert T.ideal(ff,quad).dimension()==3
E=EllipticCurve(QQ,[-1,0]);assert E(0,0).order()==2
stable=[[(d,1-d)for d in range(-3,4)if q<d<q+2]for q in [QQ(-1)/3,QQ(1)/3]];assert stable==[[(0,1),(1,0)],[(1,0),(2,-1)]]
save('geometric_local_models',{'Veronese_unit_ideal_constant_witness':2,'nonlinear_section_projective_dimension':2,'theta_two_torsion_verified':True,'theta_chambers':stable,'theta_character':[0,0],'Rees_double_cover_square_root_obstruction':'generic branch degree1 cannot equal2degM','MC_energy2_guard':'displayed slots assume positive valuation expansion b=b1*T+b2*T^2+..., no energyzero bounding cochain'})
