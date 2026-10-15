from sage.all import *
from pathlib import Path
from itertools import product
import json,gzip
import sympy as S
D=Path(__file__).parent;P=Path('campaign-code/theory415/integral-history');out={}

# Independently derive the complete curl from the declared velocity and force.
r=S.symbols('r',positive=True);y,A,k=S.symbols('y A k');bb=S.Function('b')(r);cc=S.Function('c')(r)
psi=A*r**S.Rational(3,2)*y*y+bb*y+cc
vel=[S.diff(psi,y)/r,-S.diff(psi,r)/r]
res=[r*(vel[0]*S.diff(v,r)+vel[1]*S.diff(v,y))-S.diff(r*S.diff(v,r),r)-r*S.diff(v,y,2)-(r-1 if j==1 else 0) for j,v in enumerate(vel)]
curl=S.Poly(S.expand(S.diff(res[1],r)-S.diff(res[0],y)),y)
saved=json.load(open(P/'physical-full-coefficients-v1.json'))
for i in range(3):
    # Sympy expressions are compared after direct reconstruction of full curl.
    got=S.sympify(saved['curl_coefficients_by_y_degree'][i],locals={'r':r,'A':A,'b':S.Function('b'),'c':S.Function('c')})
    assert S.simplify(curl.coeff_monomial(y**i)-got)==0
bmode=curl.coeff_monomial(y*y).subs(bb,r**k).doit()
particular=curl.coeff_monomial(y*y).subs(bb,-S.Rational(1,2)).doit()
assert S.simplify(particular)==0
hom=S.simplify((bmode-particular).expand())
# Subtract the constant forcing before recovering the Euler polynomial.
linear=S.simplify(bmode-curl.coeff_monomial(y*y).subs(bb,0).doit())
roots=[S.Rational(3,2),(17-S.sqrt(313))/8,(17+S.sqrt(313))/8]
assert all(S.simplify(linear.subs(k,v))==0 for v in roots)
for root in roots[1:]:
    coefficient=S.simplify(-3*root*(2*root-7)*(2*root-3)/(4*(2*root-5)))
    assert coefficient!=0
B,C0,C1,C2=S.symbols('B C0 C1 C2')
bfinal=-S.Rational(1,2)+B*r**S.Rational(3,2)
cfinal=C0+C1*r**S.Rational(3,2)+C2*r**S.Rational(7,2)+(A/7)*r**S.Rational(7,2)*S.log(r)
final=S.simplify(curl.as_expr().subs({bb:bfinal,cc:cfinal}).doit())
expected=(42*A*S.log(r)+229*A+294*C2-56*S.sqrt(r))/(56*S.sqrt(r))
assert S.simplify(final-expected)==0
v=-r*r/4+r;assert S.diff(r*S.diff(v,r),r)+(r-1)==0
out['physical']={'all_curl_coefficients_independently_reconstructed':True,'three_indicial_roots':list(map(str,roots)),'two_extreme_coefficients_nonzero':True,'final_curl':str(final),'A_zero_same_force_control':True,'restriction':'Stationary quadratic-y ansatz with nonzero A only; no endpoint-clock closure.'}

# Exact Q8 free-word identities reconstructed from original pair words/actions.
q=json.load(gzip.open('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz','rt'))
act=json.load(gzip.open('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz','rt'))
pairs={(z['left'],z['right']):z['actual_N_word'] for z in q['actual_Q8_pair_words']};gg=sorted({g for g,h in pairs});mul=q['quotient_multiplication']
images={g:act['outer_actions'][g]['outer22words'] for g in gg}
def invert(w):return [-a for a in reversed(w)]
def reduce_word(w):
    acc=[]
    for a in w:
        if acc and acc[-1]==-a:acc.pop()
        else:acc.append(a)
    return acc
def action(g,w):
    ans=[]
    for a in w:ans.extend(images[g][a-1] if a>0 else invert(images[g][-a-1]))
    return ans
nontrivial=0
for g,h,k in product(gg,repeat=3):
    lhs=pairs[g,h]+pairs[mul[g][h],k]
    rhs=action(g,pairs[h,k])+pairs[g,mul[h][k]]
    assert reduce_word(lhs+invert(rhs))==[]
    if reduce_word(lhs):nontrivial+=1
out['Q8']={'all512_relator_free_cancellations':True,'nonempty_common_words':nontrivial,'no_full_pair_track_or_degree7_obstruction_assertion':True}

# Changed noncompact generator g=diag(4,1,1), and its composition with a shear.
cells=json.load(open(P/'projective-building-transport-v1.json'))['finite_cylinders'][1]['cells']
def norm(x):return max(QQ(2)**(-a.valuation(2)) for a in x if a)
def normalized(x):
    j=max((i for i,a in enumerate(x) if a),key=lambda i:QQ(2)**(-x[i].valuation(2)))
    return x/x[j]
def abs2(a):return QQ(2)**(-a.valuation(2))
def rho(g,x):return abs2(g.inverse().det())/norm(g.inverse()*normalized(x))**3
g=diagonal_matrix(QQ,[4,1,1]);h=matrix(QQ,[[1,1,0],[0,1,0],[0,0,1]])
dens=[rho(g,vector(QQ,x)) for x in cells]
assert sum(dens)/28==1
for x in cells:
    x=vector(QQ,x)
    assert rho(g*h,x)==rho(g,x)*rho(h,g.inverse()*x)
    assert rho(3*g,x)==rho(g,x)
out['projective_action']={'changed_generator':'diag(4,1,1)','28_exact_cocycle_and_scalar_descent_tests':True,'density_counts':{str(t):dens.count(t) for t in set(dens)},'strong_continuity':'Written dense-cylinder proof checked; coefficient change retained.'}

# Changed A11 local divisor calculation stresses the full multiplicity formula.
n=12;cart=matrix(ZZ,n-1,lambda i,j:2 if i==j else -1 if abs(i-j)==1 else 0)
mult=vector(ZZ,range(n-1,0,-1));assert cart*mult==vector(ZZ,[n]+[0]*(n-2))
assert list(cart.smith_form()[0].diagonal())==[1]*(n-2)+[n]
out['local_octic_mechanism']={'changed_A11_class_order':12,'integral_exceptional_multiplicity_check':True,'historical_global_markings_unidentified':True}
out['status']='PASS';out['automatic_promotions']=0
(D/'independent-structures-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n')
print('PASS independent force, Q8, changed projective action and multiplicity controls')
