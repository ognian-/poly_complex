exec(open('campaign-code/theory432/analytic/physical_quadratic_explore_v1.py').read().split('for n in range')[0])
aa=a*r**S.Rational(3,2);sub={A:aa,B:-S.Rational(1,2)}
print('q1',S.factor(co[1].subs(sub).doit()));print('q0',S.factor(co[0].subs(sub).doit()))
