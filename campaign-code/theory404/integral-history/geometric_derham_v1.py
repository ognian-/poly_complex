import sympy as s,json
from pathlib import Path
from itertools import combinations
D=Path(__file__).parent
T,x,X,Y=s.symbols('T x X Y');a=s.Rational(4,3);q=(T+2)*(T**3-3*T+s.Rational(10,3));cubic=X**3+9*X**2-8*X+s.Rational(16,9)
assert s.factor(a*a*x**4*q.subs(T,1/x-2)-cubic.subs(X,a*x))==0
# Infinity t=-X/Y, implicit w=Xt², gives w²=w³+a2 w²t²+a4 wt4+a6t6.
t=s.symbols('t');a2,a4,a6=s.symbols('a2 a4 a6');cs=s.symbols('c0:4');w=1+sum(cs[i]*t**(2*i+2)for i in range(4));f=s.expand(w*w-w**3-a2*w*w*t*t-a4*w*t**4-a6*t**6);sol={}
for i in range(4):sol[cs[i]]=s.solve(s.expand(f.subs(sol)).coeff(t,2*i+2),cs[i])[0]
xx=s.expand(w.subs(sol)/t**2);yy=-xx/t;omega=s.series(s.diff(xx,t)/yy,t,0,5).removeO();eta=s.series(xx*omega/4,t,0,3).removeO();primitive=s.integrate(omega,t);res=s.expand(primitive*eta).coeff(t,-1);assert res==1
# Six degree2 exterior basis intersection form, with orientation alpha1 beta1 alpha2 beta2.
axes=list(combinations(range(4),2));G=[]
for I in axes:
 row=[]
 for J in axes:
  row.append(0 if set(I)&set(J)else (-1)**sum(i>j for i in I for j in J))
 G.append(row)
assert s.Matrix(G).det()==-1
out={'schema':'Theory404ActualEllipticAlgebraicDeRhamCup-v1','actual_Eplus_quartic':str(q),'actual_Eplus_Weierstrass':str(cubic),'birational_map':{'X':'(4/3)/(T+2)','Y':'(4/3) Z/(T+2)^2','inverse_T':'4/(3X)-2','inverse_Z':'4Y/(3X^2)'},'differential_identity':'dT/Z = -dX/Y','Eomega':'Y²=X³−1, mapfromD X=r^-2,Y=v/r³','rational_algebraic_bases':{'Eplus':['alpha=-dX/Y','beta=-X dX/(4Y)'],'Eomega':['alpha=dX/Y','beta=X dX/(4Y)']},'local_infinity_parameter':'t=-X/Y','omega_series':str(omega),'eta_quarter_series':str(eta),'residue_primitive_alpha_times_beta':'1','cup_normalization':'Use trace residue convention <alpha,beta>=sum Res(Falpha beta)=1; ordered Betti symplectic a,b require determinant of period matrix2pi*i. Reversing orientation changes both signs.','actual_product_degree2_cup_Gram':G,'actual_product_basis':'Exterior products of two actual rational algebraic deRham bases; its cup is the displayed rational Gram under deRham trace. Betti period matrix is exterior-square of actual elliptic period matrices, not identity.','hostile':'Replacing algebraic alpha by the unit real-loop form without its actual period matrix incorrectly removes 2pi*i and changes Hodge filtration.','remaining':'Construct the actual elliptic Betti periods and original Pham/correspondence class matrix with branches; this algebraic cup normalization alone is no original marking recognition.','automatic_promotions':0}
(D/'geometric-derham-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual quarticbirational map; rational deRham residue1; productcup')
