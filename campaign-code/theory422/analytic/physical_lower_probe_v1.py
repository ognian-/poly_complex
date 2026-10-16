import sympy as S,json
from pathlib import Path
D=Path(__file__).parent;r,t=S.symbols('r t',positive=True);m=S.symbols('m');d=S.Function('d')(t);a=S.Function('a')(t);A=S.Function('A')(r,t);B=S.Function('B')(r,t);C=S.Function('C')(r,t)
old=json.load(open('campaign-code/theory421/integral-history/physical-fractional-equations-v1.json'));co=[S.sympify(x,locals={'r':r,'t':t,'A':S.Function('A'),'B':S.Function('B'),'C':S.Function('C'),'d':S.Function('d')})for x in old['coefficients']]
b1,bp,bm=[S.Function(n)(t)for n in ['b1','bp','bm']]
As=a*r**S.Rational(3,2);Bs=-S.Rational(1,2)+S.Rational(2,17)*S.diff(d,t)/d*r**2-S.Rational(3,2)*d*r**S.Rational(7,2)+b1*r**S.Rational(3,2)+bp*r**(2+S.sqrt(17)/2)+bm*r**(2-S.sqrt(17)/2)
def powers(expr):
 z={}
 for term in S.expand(expr).as_ordered_terms():
  powers=term.as_powers_dict();e=S.simplify(powers.get(r,0));c=S.simplify(term/r**e);assert not c.has(r);z[e]=z.get(e,0)+c
 return {e:S.simplify(c)for e,c in z.items()if S.simplify(c)!=0}
q2=S.expand(co[2].subs({A:As,B:Bs}).doit());forcing=powers(q2.subs(C,0).doit());ind=-S.Rational(3,4)*d*m*(2*m-3)*(2*m-7)
print('FORCING',forcing,flush=True)
Cs=0
for e,c in forcing.items():
 mm=S.simplify(e+S.Rational(5,2));v=S.simplify(ind.subs(m,mm))
 if v!=0:Cs-=c/v*r**mm
 else:Cs-=c/S.diff(ind,m).subs(m,mm)*r**mm*S.log(r)
c0,c1,c2=[S.Function(n)(t)for n in ['c0','c1','c2']];Cs=S.simplify(Cs)+c0+c1*r**S.Rational(3,2)+c2*r**S.Rational(7,2)
assert S.simplify(q2.subs(C,Cs).doit())==0
q1=powers(co[1].subs({A:As,B:Bs,C:Cs}).doit());q0=powers(co[0].subs({A:As,B:Bs,C:Cs}).doit())
print('C=',Cs,flush=True);print('Q1',q1,flush=True)
out=dict(schema='Theory422PhysicalLowerEquations-v1',status='PASS-EXACT-REDUCTION',receiver=old['actual_receiver'],A=str(As),B=str(Bs),C=str(Cs),q2_exactly_zero=True,q1=[{'power':str(e),'coefficient':str(c)}for e,c in q1.items()],q0=[{'power':str(e),'coefficient':str(c)}for e,c in q0.items()],automatic_promotions=0,root_adjudicated=False)
(D/'physical-lower-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
