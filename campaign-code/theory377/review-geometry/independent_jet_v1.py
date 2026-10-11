import sympy as s
from itertools import product
from pathlib import Path
import json
O=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory377/review-geometry')
v,w,a,b,c,d,y,g,h,i,j=s.symbols('v w a b c d y g h i j'); jets=(v,w,a,b,c,d)
W=v*b-w*a; C=v*d-w*c
basis=[v**(5-r)*w**r for r in range(6)]+[W*v**(2-r)*w**r for r in range(3)]+[v*C-3*a*W,w*C-3*b*W]
monomials=[s.prod(x**n for x,n in zip(jets,ex)) for ex in product(range(6),range(6),range(3),range(3),range(2),range(2)) if sum(e*q for e,q in zip(ex,[1,1,2,2,3,3]))==5]
assert len(monomials)==30
def ds(P):return s.expand(v*s.diff(P,a)+w*s.diff(P,b)+3*a*s.diff(P,c)+3*b*s.diff(P,d))
def dr(P):return s.expand(v*s.diff(P,c)+w*s.diff(P,d))
assert all(ds(P)==dr(P)==0 for P in basis)
# Encode derivations into a common basis of output monomials.
images=[[s.Poly(D(m),*jets) for m in monomials] for D in [ds,dr]]
blocks=[]
for polys in images:
    exps=sorted({e for p in polys for e,_ in p.terms()})
    blocks.append(s.Matrix([[p.coeff_monomial(e) for p in polys] for e in exps]))
constraint=blocks[0].col_join(blocks[1])
assert 30-constraint.rank()==11
P=s.Matrix([[s.Poly(f,*jets).coeff_monomial(m) for f in basis] for m in monomials]); assert P.rank()==11
rows=P.T.rref()[1]; square=P[list(rows),:]
def transition(new):
    transformed=[s.Poly(s.expand(f.subs(dict(zip(jets,new)),simultaneous=True)),*jets) for f in basis]
    coeff=s.Matrix([[pol.coeff_monomial(m) for pol in transformed] for m in monomials])
    M=(square.inv()*coeff[list(rows),:]).T.applyfunc(s.factor)
    assert (coeff-P*M.T).applyfunc(s.simplify)==s.zeros(30,11)
    return M
# Direct chain-rule third derivatives for Y=g(x)y and Y=1/y.
line=transition((v,g*w+h*y*v,a,g*b+2*h*v*w+i*y*v*v+h*y*a,c,g*d+3*h*v*b+3*h*a*w+3*i*v*v*w+3*i*y*v*a+j*y*v**3+h*y*c))
inv=transition((v,-w/y**2,a,2*w*w/y**3-b/y**2,c,-6*w**3/y**4+6*w*b/y**3-d/y**2))
reverse={g:1/g,h:-h/g**2,i:2*h*h/g**3-i/g**2,j:-6*h**3/g**4+6*h*i/g**3-j/g**2,y:g*y}
assert (line.subs(reverse,simultaneous=True)*line-s.eye(11)).applyfunc(s.simplify)==s.zeros(11)
assert (inv.subs(y,1/y)*inv-s.eye(11)).applyfunc(s.simplify)==s.zeros(11)
assert line[9:,9:]==s.Matrix([[g,0],[g*h*y,g*g]])
assert inv[9:,9:]==s.diag(-1/y**2,1/y**4)
# Only now compare independently reconstructed full matrices to author receipt.
author=json.loads((O.parent/'geometry/ruled-third-jet-weight-five-v1.json').read_text())
for key,M in [('full_line_transition',line),('full_infinity_transition',inv)]:
    target=s.Matrix([[s.sympify(x,locals={str(x):x for x in [v,w,a,b,c,d,y,g,h,i,j]}) for x in row] for row in author[key]])
    assert (M-target).applyfunc(s.simplify)==s.zeros(11)
out={'schema':'Theory377IndependentFullJetReview-v1','weighted_monomials':30,'constraint_rank':int(constraint.rank()),'invariant_dimension':11,'full_matrices_equal_author':True,'both_inverse_cocycles':True,'lower_dimension':9,'top_dimension':2,'line_matrix':[[str(x) for x in row] for row in line.tolist()],'infinity_matrix':[[str(x) for x in row] for row in inv.tolist()],'top_bundle':'Omega_S tensor K_S','fibre_quotient':['O(-2)','O(-4)'],'all_weight_theorem':False,'native_adapter':False,'automatic_promotions':0}
(O/'independent-jet-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps({k:v for k,v in out.items() if 'matrix' not in k}))
