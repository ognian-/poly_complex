from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(3);L=LaurentSeriesRing(F,'t',default_prec=100);t=L.gen();w=t**4
for _ in range(20):w=(t**4+w**3-t*t*w*w).add_bigoh(100)
assert (w-w**3-t**4+t*t*w*w).valuation()>=90
y=t/w;v=1/w;dy=y.derivative();om=[dy,y*dy,v*dy];h=[y**3/v**2,y**2/v,y**3/v];a=[y*y*dy,-y*v*dy,-y*y*v*dy];b=[a[i]+h[i].derivative()for i in range(3)]
assert all(x.valuation()>=0 for x in b)
res=lambda z:z[-1]
P=matrix(F,[[res(x*o)for o in om]for x in h]);ks=list(range(-5,0));M=matrix(F,[[z[k]for z in [y,v]]for k in ks]);decks=[]
for name,yg,vg in [('A',y,v+1),('B',y+1,v+y-1),('AB',y+1,v+y),('BA',y+1,v+y)]:
 hg=[yg**3/vg**2,yg**2/vg,yg**3/vg];ag=[yg*yg*dy,-yg*vg*dy,-yg*yg*vg*dy];og=[dy,yg*dy,vg*dy]
 H=P.T.inverse()*matrix(F,[[res(x*o)for o in om]for x in hg]).T
 W=matrix(F,[[o[k]for o in om]for k in range(0,8)]).solve_right(matrix(F,[[o[k]for o in og]for k in range(0,8)]))
 U=matrix(F,3);gauges=[]
 for j in range(3):
  hd=hg[j]-sum(H[i,j]*h[i]for i in range(3));cc=M.solve_right(vector(F,[hd[k]for k in ks]));f0=cc[0]*y+cc[1]*v;hinf=hd-f0;assert hinf.valuation()>=0
  od=ag[j]-sum(H[i,j]*a[i]for i in range(3))+f0.derivative();C=matrix(F,[[o[k]for o in om]for k in range(0,8)]).solve_right(vector(F,[od[k]for k in range(0,8)]));assert (od-sum(C[i]*om[i]for i in range(3))).valuation()>=60
  U[:,j]=C.column();gauges.append({'column':j,'affine_gauge_polynomial_y_v':list(map(int,cc)),'regular_infinity_remainder_order':int(hinf.valuation()) if hinf else None})
 T=block_matrix([[W,U],[matrix.zero(F,3),H]]);decks.append({'name':name,'matrix6':list(map(list,T.rows())),'affine_gauges':gauges});print(name,T,flush=True)
# Cech cup orientation: Res(h_i omega_inf_j - omega0_i h_j).
hh=[L(0)]*3+h;aa=om+a;bb=om+b;Q=matrix(F,6,lambda i,j:res(hh[i]*bb[j]-aa[i]*hh[j]));assert Q==-Q.T and Q.rank()==6
Ts=[matrix(F,z['matrix6'])for z in decks]
for T in Ts:assert T.T*Q*T==Q
assert Ts[0]**3==1 and Ts[1]**3==1 and Ts[0]*Ts[1]==Ts[1]*Ts[0] and Ts[2]==Ts[0]*Ts[1]
# Full semilinear deRham Frobenius: (0,0,h_j^3); reduce actual polar parts with the same gauge algorithm.
FH=P.T.inverse()*matrix(F,[[res(x**3*o)for o in om]for x in h]).T
# Pole order at most15; all affine monomials y^i v^j, j<3, in that pole bound.
mons=[(i,j)for i in range(6)for j in range(3)if 0<3*i+4*j<=15];ss=[y**i*v**j for i,j in mons];kk=list(range(-15,0));N=matrix(F,[[z[k]for z in ss]for k in kk]);FU=matrix(F,3);fg=[]
for j in range(3):
 hd=h[j]**3-sum(FH[i,j]*h[i]for i in range(3));c=N.solve_right(vector(F,[hd[k]for k in kk]));f0=sum(c[i]*ss[i]for i in range(len(ss)));assert (hd-f0).valuation()>=0
 od=-sum(FH[i,j]*a[i]for i in range(3))+f0.derivative();C=matrix(F,[[o[k]for o in om]for k in range(0,8)]).solve_right(vector(F,[od[k]for k in range(0,8)]));assert (od-sum(C[i]*om[i]for i in range(3))).valuation()>=50;FU[:,j]=C.column();fg.append([[list(m),int(x)]for m,x in zip(mons,c)if x])
FF=block_matrix([[matrix.zero(F,3),FU],[matrix.zero(F,3),FH]])
# Modp Verschiebung is cup-adjoint of Frobenius, since k=F3 and crystalline F^t Q F=pQ.
VV=Q.inverse()*FF.T*Q
assert FF*VV==0 and VV*FF==0 and FF.rank()==3 and VV.rank()==3
assert all(FF*T==T*FF for T in Ts)
# Hostile: the characteristic-zero source polar derivative is not injective over F3.
assert (t**(-3)).derivative()==0
out={'schema':'Theory416ActualAS3FullDeRham-v1','status':'PASS','automatic_promotions':0,'curve':'v^3-v=y^4-y^2 overF3','basis_order':['dy','y dy','v dy','lift(y^3/v^2)','lift(y^2/v)','lift(y^3/v)'],'cover':'U0 union common refinement intersection of g^-1(Uinfty) for finite deck group <A,B>; all maps fix infinity; formal Laurent regularity certifies the rational overlap gauges on that refinement.','deck_actions':decks,'cup6':list(map(list,Q.rows())),'Frobenius6_mod3':list(map(list,FF.rows())),'Verschiebung6_mod3':list(map(list,VV.rows())),'Frobenius_gauge_polynomials':fg,'rankF':FF.rank(),'rankV':VV.rank(),'a_number':6-(FF.augment(VV)).rank(),'Cartier_polar_hostile':'d(t^-3)=0 overF3, so source30236 characteristiczero polar injectivity cannot be imported; explicit Cech lift/gauge survives.','source_mechanism':'Source30236 polar-integrability quotient motivates retained polar functions and basis saturation. This implementation repairs its missing F3 injectivity by preserving the full Cech data instead of quotienting it away.','remaining':'Integral crystallineF,V, a stable Z3 basis and lifted deck operators/quotient pullpush are not determined by this mod3 calculation; rejected modeled six-dimensional lattice is not rehabilitated.'}
(D/'as3-full-derham-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS full6 cup/action/F/V mod3; a=',out['a_number'])
