from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(3);L=LaurentSeriesRing(F,'t',default_prec=80);t=L.gen();w=t**4
for _ in range(10):w=(t**4+w**3-t*t*w*w).add_bigoh(80)
assert (w-w**3-t**4+t*t*w*w).valuation()>=70
y=t/w;v=1/w;dy=y.derivative();assert dy.valuation()==4
omega=[dy,y*dy,v*dy];hs=[y**3/v**2,y**2/v,y**3/v]
res=lambda a:a[-1]
P=matrix(F,[[res(h*o)for o in omega]for h in hs]);assert P.det()!=0
# Column coordinates of Frobenius(h_j), reconstructed against all three regular forms.
Frob=matrix(F,[[res(h**3*o)for o in omega]for h in hs]).T
Frob=P.T.inverse()*Frob;assert Frob.rank()==1
Q=PolynomialRing(F,names=('Y','V'));Y,V=Q.gens();h_exp=[(3,2),(2,1),(3,1)];mons=[(i,j)for i in range(4)for j in range(4)if 3*i+4*j<=10];monseries=[y**i*v**j for i,j in mons];ks=list(range(-10,-4));M=matrix(F,[[f[k]for f in monseries]for k in ks]);lifts=[]
for h,(a,b) in zip(hs,h_exp):
 dh=h.derivative();target=dh/dy;z=vector(F,[target[k]for k in ks]);c=M.solve_right(z);f=sum((ci*Y**i*V**j for ci,(i,j)in zip(c,mons)),Q(0));ff=sum((L(ci)*mf for ci,mf in zip(c,monseries)),L(0));omV=dh-ff*dy
 assert omV.valuation()>=0
 lifts.append({'Cech_function':f'y^{a}/v^{b}','U0_form_coefficient':str(-f),'Uinfty_form':'d(h)-('+str(f)+')dy','compatibility':'omega_infty - omega_0 = d(h)','infinity_form_order':int(omV.valuation())})
# Deck action on H1(O) under the necessary common-refinement interpretation.
decks=[]
for name,yg,vg in [('A',y,v+1),('B',y+1,v+y-1)]:
 hg=[yg**3/vg**2,yg**2/vg,yg**3/vg];H=P.T.inverse()*matrix(F,[[res(h*o)for o in omega]for h in hg]).T
 W=matrix(F,[[1,0,1],[0,1,0],[0,0,1]])if name=='A'else matrix(F,[[1,1,-1],[0,1,1],[0,0,1]])
 assert H.T*P*W==P and H**3==1
 decks.append({'name':name,'actual_map':['y' if name=='A'else'y+1','v+1'if name=='A'else'v+y-1'],'H1O_matrix':list(map(list,H.rows())),'H0Omega_matrix':list(map(list,W.rows()))})
out={'schema':'Theory415ActualAS3CechHodgeCochains-v1','status':'PASS','automatic_promotions':0,'curve':'v³-v=y⁴-y² overF3, projective planequartic V³W−VW³−Y⁴+Y²W²=0.','cover':['U0:W!=0 with y=Y/W,v=V/W','Uinfty:V!=0 with t=Y/V,w=W/V, w−w³−t⁴+t²w²=0'],'cover_proof':'No curve point has V=W=0. U0 and Uinfty are smooth affine curves. On their overlap t=y/v,w=1/v.','infinity_series':str(w.add_bigoh(30)),'orders':{'y':-3,'v':-4,'dy':4},'actual_Cech_H1O_basis':['y³/v²','y²/v','y³/v'],'regular_form_basis':['dy','y dy','v dy'],'Serre_residue_pairing':list(map(list,P.rows())),'basis_proof':'The three Laurent classes have independent residues against the three global regular forms, and the smooth planequartic has genus3. Thus they form the actual Cech H1(O) basis, not an abstract six-dimensional model.','actual_Frobenius_on_H1O':list(map(list,Frob.rows())),'Frobenius_rank':1,'Cech_deRham_lifts':lifts,'actual_deck_Hodge_actions':decks,'common_refinement_guard':'Frobenius preserves this two-open cover. The deck maps need not preserve Uinfty; their Hodge actions are reconstructed by Serre residues on the common refinement. A full six-dimensional deRham deck chain map on that refinement is still required.','remaining':'Compute the complete deRham cup/deck comparison and lift these actual cochains to the integral crystalline lattice with F,V and quotient pull/push. Current finiteF3 data do not choose the rejected six abstract polarized models or a characteristiczero lift.'}
(D/'as3-actual-cech-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actualAS3Cech3basis, three deRham lifts, Frobeniusrank1, corrected deck duality')
