"""Actual genus2 Eplus cover as square-root pullback; topological lattice gluing."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=NumberField(polygen(QQ)**3-3,'c');c=K.gen();P=PolynomialRing(K,'u');u=P.gen();F=P.fraction_field();U=c*u/(u+c)**2;w=(u-c)/(u+c)
assert w*w==1-4*U
assert c*(1+w)/(1-w)==u
J=matrix(ZZ,[[0,1],[-1,0]]);Q=block_diagonal_matrix(J,J);sigma=matrix(ZZ,[[0,0,1,0],[0,0,0,1],[1,0,0,0],[0,1,0,0]])
T=matrix(ZZ,[[1,0],[0,1],[1,0],[0,1]]);N=matrix(ZZ,[[1,0],[0,1],[-1,0],[0,-1]]);push=matrix(ZZ,[[1,0,1,0],[0,1,0,1]])
assert push*T==2*identity_matrix(ZZ,2);assert push*N==0
assert T.T*Q*T==2*J and N.T*Q*N==2*J and T.T*Q*N==0
H=T.augment(N);snf=H.smith_form()[0];assert list(snf.diagonal())==[1,1,2,2]
assert T.column_module().saturation()==T.column_module() and N.column_module().saturation()==N.column_module()
assert sigma*T==T and sigma*N==-N and sigma.T*Q*sigma==Q
# Rational projector has denominators2; on sheet1 a produces half-integral invariant+anti.
projector=(identity_matrix(QQ,4)+sigma)/2
v=vector(ZZ,[1,0,0,0]);assert projector*v==vector(QQ,[QQ(1)/2,0,QQ(1)/2,0])
out={'schema':'Theory417EplusRamifiedIntegralGluing-v1','status':'PASS','actual_curve':'v²=(u³+1)(u³+9), c³=3, fixed Eplus V²=(4/3)U³+9U²-6U+1','actual_square_root':'w=(u-c)/(u+c), w²=1-4U; u=c(1+w)/(1-w),v=V(2c/(1-w))³','branch_divisor':'The two simple points U=1/4,V=±sqrt3/6; elliptic infinity is a pole of order2 and unramified.','topological_marking_construction':'Choose an embedded slit joining the two named branch points and a symplectic pair on E disjoint from it with trivial cover monodromy (adjust a representative by a small branch loop if necessary). Two copies of E cut along the slit glue crosswise. The four oriented lifted loops a1,b1,a2,b2 have intersection J directsum J; deck involution exchanges sheets. This is a newly declared cover marking, not the original Work2 or original134 marking.','intersection_form':list(map(list,Q.rows())),'deck_matrix':list(map(list,sigma.rows())),'pullback_transfer':list(map(list,T.rows())),'pushforward':list(map(list,push.rows())),'anti_invariant_basis':list(map(list,N.rows())),'invariant_cup':'2J','anti_invariant_cup':'2J','sum_smith_diagonal':[1,1,2,2],'sum_index':4,'gluing_group':'(Z/2)^2','both_sublattices_primitive':True,'p_push_surjective':True,'trace_half_hostile':'(1+sigma)/2 sends a1 to(a1+a2)/2, outside the integral lattice. No integral splitting by division2.','comparison_to_NS':'This H1 gluing index4 is a different lattice from original NS18 index16 and does not identify their marking, despite both being2-primary.','remaining':['actual comparison from this declared cut basis to original Work2 E/cochains/cups','actual period monodromy and original134/312cycle map','sameWglobalExt/d2/Atiyah/reducedsemiregularity'],'automatic_promotions':0,'native_composable':False}
(D/'eplus-integral-gluing-output-v2.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS actual square-rootcover and primitive2J+2J index4 gluing')
