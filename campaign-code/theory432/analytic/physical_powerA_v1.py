exec(open('campaign-code/theory432/analytic/physical_quadratic_explore_v1.py').read().split('for n in range')[0])
b=S.symbols('b');aa=a*r**S.Rational(3,2);print('q3',S.factor(co[3].subs(A,aa).doit()));print('q2',S.factor(co[2].subs(A,aa).doit()));print('Bpower',S.factor(co[2].subs({A:aa,B:b*r**m-1}).doit()))
