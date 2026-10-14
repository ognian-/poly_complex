from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=GF(3);R=LaurentPolynomialRing(K,'x');x=R.gen()
rows=[]
for c in [K(1),K(2)]:
 f=x**5-c
 # d(y*x^n) = (n*f*x^(n-1)+f'/2*x^n) dx/y.
 def dy(n):return K(n)*f*x**(n-1)+f.derivative()/2*x**n
 assert dy(-1)==c*x**-2
 assert dy(-2)==-x*x+2*c*x**-3
 assert dy(2)==c*x
 assert dy(-3)==x
 assert dy(-6)==x**-2
 # Basis (omega,xomega,e1,e2), with e_i=(alpha0,alphaInf,y/x^i).
 FF=matrix(K,[[0,0,0,0],[0,0,-c,0],[0,0,0,1],[0,0,0,0]])
 JJ=block_matrix([[zero_matrix(K,2),identity_matrix(K,2)],[-identity_matrix(K,2),zero_matrix(K,2)]])
 VV=JJ.inverse()*FF.transpose()*JJ
 assert FF*VV==0 and VV*FF==0
 assert FF.rank()==2 and VV.rank()==2
 assert FF**3==0 and FF**2!=0
 assert VV.column_space()==FF.right_kernel() and FF.column_space()==VV.right_kernel()
 aa=4-matrix(K,4,8,lambda i,j: (FF if j<4 else VV)[i,j%4]).rank()
 assert aa==1
 # F|H1O has nilpotent rank1. Same exact characteristic3 derived module, not rank10 state.
 rows.append({'c':int(c),'F':[[int(a) for a in row]for row in FF],'V':[[int(a) for a in row]for row in VV],'cup_matrix':[[int(a)for a in row]for row in JJ],'ranks':[int(FF.rank()),int((FF**2).rank()),int((FF**3).rank())],'a_number':int(aa),'p_rank':0,'Cech_lifts':[['0',str(-c*x**-2),'y/x'],[str(-x*x),str(-2*c*x**-3),'y/x^2']]})
out={'schema':'Theory406A5CechDieudonne-v1','basis':['dx/y','x dx/y','e1','e2'],'characteristic':3,'ordinary_or_derived':'actual smooth deRham H1 and mod3 Dieudonne module; no singular-Witt identification','rows':rows,'hostile_c0':'rejected: y²=x5 singular','hostile_pure_Hodge_F':'rejected: F(e2)=e1 has nonzero H1O component; cannot replace fullH1dR by differential subspace','full95_or_rank10_adapter':False,'automatic_promotions':0}
(D/'A5-derham-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
