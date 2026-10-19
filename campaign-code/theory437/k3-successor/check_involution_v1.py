#!/usr/bin/env python3
"""Bounded exact invariant-field check on the actual Q_a; no Kummer assertion."""
import json
from pathlib import Path
import sympy as s

a,r,x,y,u,X,v=s.symbols('a r x y u X v')
Q=y*y-x**3+r**4*(r-1)**2*(r-a*a)**2
io={r:a*a/r,x:a**4*x/r**4,y:-a**6*y/r**6}
compose={k:s.cancel(val.subs(io,simultaneous=True)) for k,val in io.items()}
assert compose=={r:r,x:x,y:y}
assert s.cancel(Q.subs(io,simultaneous=True)-a**12/r**12*Q)==0
jac=s.det(s.Matrix([[s.diff(io[r],r),s.diff(io[r],x)],
                   [s.diff(io[x],r),s.diff(io[x],x)]]))
assert s.cancel(jac*y/io[y])==1
invs={u:r+a*a/r,X:x/r**2,v:(r-a*a/r)*y/r**3}
for z in invs.values():assert s.cancel(z.subs(io,simultaneous=True)-z)==0
target=v*v-(u*u-4*a*a)*(X**3-(u-1-a*a)**2)
num=s.together(target.subs(invs,simultaneous=True)).as_numer_denom()[0]
rem=s.Poly(num,y).rem(s.Poly(Q,y)).as_expr()
assert s.expand(rem)==0
# Branch fibres. Local invariant fibre coordinates are X=x/r²,Y=y/r³.
# The involution fixes X and negates Y; at r=±a its finite fixed points
# are Y=0, hence x³=r⁴(r−1)²(r−a²)². The cubic has3simple roots.
fibre_data=[]
for rr in (a,-a):
 c=s.factor((r**4*(r-1)**2*(r-a*a)**2).subs(r,rr))
 discriminant=s.factor(s.discriminant(x**3-c,x))
 assert c!=0
 fibre_data.append(dict(r=str(rr),cubic_constant=str(c),
     cubic_discriminant=str(discriminant),finite_fixed_points=3,zero_section_fixed_points=1))
# Smoothness: the bad bases0,1,a²,infinity avoid ±a on a!=0,±1.
assert s.factor((a-1)*(a-a*a))==-a*(a-1)**2
assert s.factor((-a-1)*(-a-a*a))==a*(a+1)**2
# Recover the generic source from r satisfying r²-u*r+a²=0:
# x=X*r², y=v*r³/(r-a²/r). This gives at most2 preimages.
recoverx=X*r*r; recovery=v*r**3/(r-a*a/r)
assert s.cancel(recoverx.subs({X:invs[X]})-x)==0
assert s.cancel(recovery.subs({v:invs[v]})-y)==0
# Generic nontriviality of deck r->a²/r proves degree exactly2.
assert s.cancel(io[r]-r)!=0
out=dict(schema='Theory437K3SuccessorInvolutionCheck-v1',status='PASS',
 receiver='actual Q_a:y²=x³-r⁴(r−1)²(r−a²)²',guard='a≠0,+1,−1 over C; no nonisogeny assumption needed',
 involution={str(k):str(val) for k,val in io.items()},order=2,
 equation_multiplier=str(a**12/r**12),holomorphic_two_form_multiplier=1,
 invariants={str(k):str(val) for k,val in invs.items()},target_equation=str(target),
 target_remainder_zero=True,fixed_fibres=fibre_data,total_fixed_points=8,
 inverse_quadratic='r²-u*r+a²=0',generic_function_field_degree=2,
 authority='Exact rational-function and polynomial identities; written argument binds smooth-fibre2-torsion and zero-section fixed points.',
 non_claims=['No identification of the target with a Kummer surface.',
   'No proof this is Morrison’s Shioda–Inose involution.',
   'No exact target transcendental lattice or marked abelian equations.'],automatic_promotions=0)
print(json.dumps(out,indent=2,sort_keys=True))
