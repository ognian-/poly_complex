import sympy as s
z,a,B=s.symbols('z a B',positive=True)
h=a*(B-z)/(z*(B-a));print('drift',s.simplify(2/z+2*s.diff(h,z)/h))
u=s.integrate((B-z)**2/z**2,z);print('inner',u)
g=s.integrate(-4*(u-u.subs(z,B))/(B-z)**2,z);print('gprim',s.simplify(g))
