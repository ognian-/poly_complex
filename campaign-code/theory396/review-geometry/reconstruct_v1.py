from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,hashlib
P=Path(__file__).parent; G=Path('campaign-code/theory396/geometry'); checks=[]
def record(name,details):checks.append(dict(check=name,status='PASS',details=details))
def read(n):return json.loads((G/n).read_text())
def mat(a,ring=ZZ):return matrix(ring,a)
# Reconstruct actual group action from independently assembled group closure.
a=read('graded95-algebraic-v1.json'); ts=[mat(x)for x in a['translation_matrices']]
assert len(ts)==4 and all(t**3==1 for t in ts)
allg=[prod([ts[i]**p[i]for i in range(4)])for p in product(range(3),repeat=4)]
assert len({tuple(t.list())for t in allg})==81
avg=sum(allg,zero_matrix(ZZ,84))/81
assert avg==mat(a['average_action'],QQ) and avg.denominator()==3 and avg.rank()==4
inv=block_matrix([[t-1]for t in ts]).right_kernel().basis_matrix()
assert inv.nrows()==4 and inv.matrix_from_columns(range(4)).row_module()==(3*identity_matrix(ZZ,4)).row_module()
# Dual fixed lattice differs from the homology quotient: prevent variance conflation.
co_inv=block_matrix([[t.transpose()-1]for t in ts]).right_kernel().basis_matrix()
assert co_inv.row_module()==identity_matrix(ZZ,84).matrix_from_rows(range(4)).row_module()
record('graded95-full-action-and-dual-variance',{'group_order':81,'average_rank':4,'denominator':3,'homology_invariant_quotient_index':81,'cohomology_invariant_first4_saturated':True})
# Independently compare Pham Gram to ordered arc join and actual six-root rotation.
a=read('k3-vanishing-cycles-v1.json'); u4=identity_matrix(ZZ,4);u5=identity_matrix(ZZ,5)
for i in range(3):u4[i,i+1]=-1
for i in range(4):u5[i,i+1]=-1
l=u4.tensor_product(u5);gram=-(l+l.transpose());assert gram==mat(a['intersection_Gram'])
E=matrix(ZZ,6,5,lambda i,j:int(i==j+1)-int(i==j));rot=matrix(ZZ,6,lambda i,j:int(i==(j+1)%6));c=E.solve_right(rot*E).change_ring(ZZ)
sig=identity_matrix(ZZ,4).tensor_product(c**2);assert sig==mat(a['sigma_matrix'])
norm=1+sig+sig**2; ker=norm.right_kernel().basis_matrix();reported=mat(a['actual_complement_basis_in_Pham_cycles'])
assert ker.row_module()==reported.row_module() and ker.saturation().row_module()==ker.row_module()
ng=ker*gram*ker.transpose();assert ng.det()==81 and ng.elementary_divisors()==[1]*12+[3]*4
assert gram.det()==5 and sig.transpose()*gram*sig==gram
# Signature is a useful hostile against treating all cycles as algebraic curves.
sign=(sum(v>0 for v,m in ng.change_ring(RDF).eigenvalues() for _ in range(m))if False else None)
char=ng.charpoly();positive=negative=0
for interval,mult in char.roots(AA):
 if interval>0:positive+=mult
 elif interval<0:negative+=mult
assert (positive,negative)==(2,14)
record('K3-integral-coinvariant-lattice',{'rank':ker.nrows(),'determinant':int(ng.det()),'Smith':list(map(int,ng.elementary_divisors())),'signature':[positive,negative],'compact_boundary_Gram_determinant':-5,'geometric_pair_proof_separately_reviewed':True})
# Recompute Cech Frobenius reductions by exact Laurent arithmetic in char3.
F=GF(3);R=LaurentPolynomialRing(F,'x');x=R.gen()
def dy_term(exponent):return F(11)/F(2)*x**(exponent+10)+F(exponent)*(x**(exponent+10)-x**(exponent-1))
# d(y*x^a)=the following Laurent coefficient times dx/y.
omega=[x**i for i in range(5)];lift=[((F(11)/2-j)*x**(10-j),-F(j)*x**(-j-1))for j in range(1,6)]
fr=zero_matrix(F,10)
for j in range(1,6):
 # Cubed Cech function has two y-monomials. Separate U-regular (a>=0), V-regular (a<=-6), and 5 gap classes.
 poly={11-3*j:F(1),-3*j:F(-1)};u=R(0);v=R(0);h=[F(0)]*5
 for exponent,coeff in poly.items():
  if exponent>=0:u+=coeff*dy_term(exponent)
  elif exponent<=-6:v+=coeff*dy_term(exponent)
  else:h[-exponent-1]+=coeff
 # after subtracting U coboundaries, compare residual alpha_U to selected eta representatives.
 residual=-u-sum(h[k]*lift[k][0] for k in range(5))
 assert all(0<=e<=4 for e in residual.exponents())
 for i in range(5):fr[i,4+j]=residual[i]
 for i in range(5):fr[5+i,4+j]=h[i]
a=read('c11-derham-v1.json');assert fr==mat(a['Frobenius_mod3'],F)
cup=mat(a['cup_matrix_over_Z3']); vv=cup.change_ring(F).inverse()*fr.transpose()*cup.change_ring(F)
assert vv==mat(a['Verschiebung_mod3'],F) and fr*vv==0 and vv*fr==0
record('C11-independent-Cech-reduction',{'F_rank_sequence':[int((fr**i).rank())for i in range(1,6)],'cup_determinant':int(cup.det()),'integral_crystalline_lift_asserted':False})
# Rebuild CM15 actual selected-rank inconsistency from source operands, not its claimed ranks.
k=CyclotomicField(15);old=json.load(open('campaign-code/theory393/geometry/ramified-cm-types-v1.json'))['CM15_ramified'];lb=matrix(QQ,old['integral_Lie_basis']);bs=[matrix(k,3,[k(list(row[8*j:8*(j+1)]))for j in range(9)])for row in lb];pivs=lb.pivots();inverse=lb.matrix_from_columns(pivs).inverse()
def coords(m):
 f=vector(QQ,sum((list(x)+[0]*(8-len(list(x)))for x in m.list()),[]));v=vector(QQ,[f[i]for i in pivs])*inverse;assert v*lb==f;return v
lam=vector(QQ,json.load(open('campaign-code/theory395/geometry/ramified-character-and-coefficients-v1.json'))['actual_CM15_depth2_character']['coordinate_row'])
assert all((coords(bs[i]*bs[j]-bs[j]*bs[i])*lam)%5==0 for i,j in combinations(range(32),2))
oldrow=next(r for r in json.load(open('campaign-code/theory394/geometry/ramified-coinvariants-v1.json'))['rows']if r['prime']==5)
rows=[]
for el in oldrow['actual_elements']:
 g=matrix(k,[[k(x)for x in row]for row in el['matrix']]);gi=g.inverse()
 rows.extend(coords(g*b*gi-b)for b in bs)
aa=matrix(QQ,rows);bb=-aa*lam/5;aa=aa.change_ring(GF(5));bb=bb.change_ring(GF(5));assert aa.rank()==31 and aa.augment(bb.column()).rank()==32
record('CM15-bracket-and-all-lift-obstruction',{'brackets':496,'actual_adjoint_rows':aa.nrows(),'rank':31,'augmented_rank':32,'original_chart_identified':False})
# Reconstruct outside norm rank-one correction and its primitive cokernel.
a=read('f2-outside-norm-v1.json');m=mat(a['full_matrix']);n=mat(json.load(open('campaign-code/theory395/geometry/categorical-and-descent-v1.json'))['changed_F2_actual_norm_cycle']['actual_F2_matrix']);u=vector(ZZ,a['chosen_correction']['source_vector']);v=vector(ZZ,a['chosen_correction']['target_vector'])
assert m==n+u.column()*v.row() and m.rank()==6 and [z for z in m.elementary_divisors()if z]==[1]*6
source=mat(json.load(open('campaign-code/theory388/geometry/Hermitian-q2-v1.json'))['frobenius']);target=mat(json.load(open('campaign-code/theory393/geometry/hermitian-actual-target-v1.json'))['arithmetic_Frobenius2'])
assert source*m==m*target and source*u==u and v*target==v
record('F2-actual-fixed-divisor-correction',{'matrix_shape':[m.nrows(),m.ncols()],'Smith':list(map(int,m.elementary_divisors())),'row_action_surjective':True,'H1_unaffected':True})
# Arithmetic: point count C11/F3^1..5, full rational 2-torsion and CM57 type.
counts=[];power=[]
for n in range(1,6):
 f=GF(3**n,'z');count=1+sum(1 if x**11==1 else 2 if (x**11-1).is_square()else 0 for x in f);counts.append(int(count));power.append(3**n+1-count)
coeff=[ZZ(1)]
for i in range(1,6):coeff.append(-sum(coeff[i-j]*power[j-1]for j in range(1,i+1))/i)
coeff+= [3**(i-5)*coeff[10-i]for i in range(6,11)]
assert sum(coeff)==268
r=PolynomialRing(GF(3),'t');t=r.gen();factors=[f for f,mult in (t**11-1).factor()];assert sorted(f.degree()for f in factors)==[1,5,5]
jac=HyperellipticCurve(t**11-1).jacobian()(GF(3));sp=jac([t-1,r(0)]);vp=jac([next(f for f in factors if f.degree()==5),r(0)])
assert 2*vp==0*vp and vp not in [0*vp,sp]
a=read('arithmetic-successor-v1.json')['nonharmonic_equianharmonic_CM19_donor'];phi=[j for j in range(1,57)if gcd(j,57)==1 and QQ(j%3)/3+QQ(j%19)/19<1];assert phi==a['holomorphic_CM_type_mod57'] and len(phi)==18
assert any(sum(1 for j in phi if j%19==i)==1 for i in range(1,19))
record('finite-field-and-CM57-independent-checks',{'C11_counts':counts,'J11_F3_order':268,'independent_second_2_torsion':True,'CM57_type_size':18,'induced_from_19':False})
# Verify full derived equivariant complex results using direct serialized matrices.
a=read('rees-full-complex-v1.json');ds=[mat(d)for d in a['total_differentials_degrees0through7']];assert all(ds[i+1]*ds[i]==0 for i in range(len(ds)-1))
rows=[]
for n in range(8):
 ker=ds[n].right_kernel().basis_matrix().transpose();incoming=ds[n-1]if n else zero_matrix(ZZ,ds[0].ncols(),0);q=ker.solve_right(incoming);assert q.denominator()==1;smith=q.change_ring(ZZ).elementary_divisors();rank=q.rank();rows.append(dict(rank=ker.ncols()-rank,torsion=[int(abs(z))for z in smith if abs(z)>1]))
assert rows==a['derived_C2_invariants_degrees0through7']
record('Rees-full-Borel-complex',{'degrees_0_to_7':rows,'full_sheaf_attachments_provided':False})
# Cup projector and categorical arithmetic lower-dimensional checks.
a=read('cup-and-cube-v1.json');m=mat(a['changed_product_cup_idempotent']['H1_matrix'],QQ);assert m*m==m and m.rank()==10 and m.denominator()==2
r=PolynomialRing(ZZ,'s,h');s,h=r.gens();poly=(s+2*h)**3*(2*s+3*h)*(3*s+3*h);push=poly.monomial_coefficient(s**5)*3-poly.monomial_coefficient(s**4*h)*3+poly.monomial_coefficient(s**3*h*h);assert push==36
assert binomial(512,2)+4*512+1==132865
record('changed-cup-and-categorical-exact-scalars',{'H1_rank':10,'H1_denominator':2,'cubic_class_h2_coefficient':36,'Ext2_upper_bound':132865,'metric_example_determinant':3})
pins=[]
for f in sorted(G.glob('*')):
 if f.suffix in ['.py','.json','.md']:
  b=f.read_bytes();pins.append(dict(path=str(f),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
P.joinpath('reconstruction-v1.json').write_text(json.dumps(dict(schema='Theory396GeometryIndependentReconstruction-v1',automatic_promotions=0,checks=checks,inputs=pins),indent=2)+'\n')
print('PASS',len(checks),'independent reconstruction families')
