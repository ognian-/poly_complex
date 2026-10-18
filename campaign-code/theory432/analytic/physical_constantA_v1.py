exec(open('campaign-code/theory432/analytic/physical_quadratic_explore_v1.py').read().split('for n in range')[0])
b0,b2,b3=S.symbols('b0 b2 b3');bs=b0+b2*r*r+b3*r**3;sub={A:a,B:bs};q1=S.expand(co[1].subs(sub).doit());force=S.factor(q1.subs({C:0}).doit()*r**3/(2*a));print('forcing',force)
# operator L(C)=r²C'''-2rC''+2C', solve monomial forcing, including resonance
cs=S.symbols('c0')+S.symbols('c2')*r*r+S.symbols('c3')*r**3
for (power,),coef in S.Poly(force,r).terms():
 n=power+1
 if n in [0,2,3]:
  deriv=S.diff(m*(m-2)*(m-3),m).subs(m,n);cs+=coef/deriv*r**n*S.log(r)
 else:cs+=coef/(n*(n-2)*(n-3))*r**n
print('C',cs);print('q1',S.simplify(q1.subs(C,cs).doit()));q0=S.expand(co[0].subs(sub).subs(C,cs).doit());print('q0',S.collect(S.factor(q0),S.log(r)))
