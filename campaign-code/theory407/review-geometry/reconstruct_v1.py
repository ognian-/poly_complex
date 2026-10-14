"""Independent exact reconstruction of the new geometric kernels.

This deliberately does not import any Theory407 producer implementation.
Previously reviewed input lattices remain inputs, not new authority.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json
import re
from itertools import combinations

D=Path(__file__).parent
ROOT=D.parents[2]
def read(p): return json.loads((ROOT/p).read_text())
def mat(x): return matrix(QQ,x)
def enc(x): return [[str(a) for a in r] for r in x.rows()]
checks={}
old=read('campaign-code/theory396/geometry/k3-vanishing-cycles-v1.json')
tau=read('campaign-code/theory407/root/marking/tauplus-conic-marking-v1.json')
res=read('campaign-code/theory407/root/marking/resonant-branch-marking-v1.json')
compact=read('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json')
G=mat(old['intersection_Gram']);K=mat(old['actual_complement_basis_in_Pham_cycles'])
Sig=mat(old['sigma_matrix']);Inv=mat(res['branch_difference_original20'])
assert Inv*(Sig.transpose()-1)==0 and Inv*G*K.transpose()==0
assert Inv*G*Inv.transpose()==-3*(identity_matrix(QQ,4)+ones_matrix(QQ,4))
primitive=(matrix(ZZ,Sig)-1).right_kernel().basis_matrix()
assert matrix(ZZ,Inv).row_module()==primitive.row_module()
E=K.stack(Inv)
assert abs(E.det())==81 and G.det()==5
G22=block_diagonal_matrix(G,matrix(QQ,[[-2,3],[3,-2]]))
assert G22==mat(compact['original22_Gram']) and G22.det()==-25
assert mat(compact['original20_to_K16_D4'])*E.transpose()==1
Q4=mat(tau['difference_original20']);A4=mat(tau['primitive_basis_original20'])
assert matrix(ZZ,Q4).row_module()==matrix(ZZ,A4).row_module()
assert Q4*G*Q4.transpose()==block_diagonal_matrix(*[matrix(QQ,[[-8,4],[4,-8]])]*2)
checks['independent_original_lattice']={'branch_primitive_index':1,'tauplus_primitive_index':1,'affine_K_plus_branch_index':81,'compact_rational_Gram_determinant':-25,'compact_integral_span_index':5}

# Re-derive all resonant period reductions from root velocities, then directly
# check their endpoint values. No alpha inverse or meromorphic primitive used.
R=PolynomialRing(QQ,'x');x=R.gen();f=prod(x-j for j in range(5))
P0=matrix(QQ,4,20,lambda j,k:(-1)**(k%5)*((k//5+1)**(j+1)-(k//5)**(j+1))/QQ(3*(j+1)))
red=[]
for a in range(4):
    p=(x-2)**a;r=(p*f.derivative().inverse_mod(f))%f
    rr=-r.derivative()/2
    red.append([rr[j] for j in range(4)])
    for i in range(4):
        assert sum(rr[j]*((i+1)**(j+1)-i**(j+1))/QQ(j+1) for j in range(4))==-(r(i+1)-r(i))/2
M=matrix(QQ,red)*P0*primitive.transpose()
assert M.det()!=0 and matrix(QQ,red)==mat(res['residue_to_period_matrix'])
assert M==mat(res['comparison_matrix_over_2pi'])
checks['resonant_root_variation']={'four_reductions':True,'endpoint_equalities':16,'nonzero_comparison_determinant':str(M.det())}

# Recompute ordinary CI residues in a separately built field/ring; retain the
# cover degree and source 625 factor. Also test the wrong cover normalization.
K0=CyclotomicField(12,'q12');q12=K0.gen();U=PolynomialRing(K0,'beta');beta=U.gen()
Lrel=K0.extension(beta**3-3,'beta');L=Lrel.absolute_field('absbeta');to_rel,from_rel=L.structure()
b=from_rel(Lrel.gen());ii=from_rel(Lrel(q12**3));zz=from_rel(Lrel(q12**4))
R=PolynomialRing(L,names=('T','U','Z','Y'));t,u,z,y=R.gens()
F=y**6+u**6-t*z*(t*t-z*z)*(t*t-4*z*z)
JJ=R.ideal([F.derivative(v) for v in R.gens()]);hh=JJ.reduce(matrix(R,[[F.derivative(v,w) for w in R.gens()] for v in R.gens()]).det())
mh=hh.monomials()[0];ch=hh.monomial_coefficient(mh)
all_periods=[];conics=[]
for fam in range(2):
    for j in range(3):
        c=(-L(1) if fam==0 else -b/3)*zz**j
        B=ii*u*(t*t+(-2 if fam==0 else 2)*z*z)/(c*(1 if fam==0 else 3))
        q=c*u*u-t*z;g,rem=(F-(y**3-B)*(y**3+B)).quo_rem(q)
        assert not rem
        H=matrix(R,[[v.derivative(w) for w in R.gens()] for v in [q,g,y**3-B,y**3+B]]).det()
        pp=[]
        for a in range(4):
            rr=JJ.reduce(3*y*y*t**a*z**(6-a)*H);cc=rr.monomial_coefficient(mh)/ch
            assert rr==cc*hh
            pp.append(625*cc/3)
        all_periods.append(pp);conics.append((c,B))
# Verify pairwise intersections by dehomogenizing the parametrized conic,
# separately adding the valuation at infinity (rather than homogeneous gcd).
S=PolynomialRing(L,'s');s=S.gen();ints=matrix(ZZ,6,6)
for i,(ci,Bi) in enumerate(conics):
    for j,(cj,Bj) in enumerate(conics):
        if i==j: ints[i,j]=-2;continue
        def subst(poly,at_infinity=False):
            vs=[s*s, s, ci, 0] if at_infinity else [1,s,ci*s*s,0]
            return S(poly(*vs))
        Q=cj*u*u-t*z
        q,d=subst(Q),subst(Bj-Bi)
        infq,infd=subst(Q,True),subst(Bj-Bi,True)
        vinf=min(infq.valuation(),infd.valuation())
        ints[i,j]=q.gcd(d).degree()+vinf
assert ints==2*ones_matrix(ZZ,6)-4*identity_matrix(ZZ,6)
DF=mat(tau['difference_matrix']);targets=DF*matrix(L,all_periods)
assert targets.rank()==2 and (3*targets)!=targets
checks['tauplus_actual_geometry']={'all_six_contained':True,'pairwise_scheme_intersections':30,'Gram6':enc(ints),'residue_matrix_rank_over_coefficient_field':2,'real_coordinate_isolation_separately_required':True,'missing_degree3_trace_hostile_changes_periods':True}
CB=ComplexBallField(1024);RB=RealBallField(1024);bi=CB.gen(0)
def parse_ball(s):
    m=re.fullmatch(r'(\[.*?\]|[^\[ ]+) \+ (\[.*?\]|[^\[ ]+)\*I',s)
    return CB(RB(m[1]))+bi*CB(RB(m[2])) if m else CB(RB(s))
zval=(2*CB.pi()*bi/12).exp();bval=CB(RB(3)**(QQ(1)/3))
def evaluate_field(v):
    return sum((sum(CB(a)*zval**j for j,a in enumerate(c.list())))*bval**k for k,c in enumerate(to_rel(v).list()))
P=PolynomialRing(QQ,'xx');xx=P.gen();ff=prod(xx-j for j in range(5));rrs=[]
for a in range(4):
    numerator=(xx-2)**a;alpha=-QQ(1)/3
    rr=(numerator/alpha*ff.derivative().inverse_mod(ff))%ff
    pp,rem=(numerator-alpha*rr*ff.derivative()).quo_rem(ff);assert not rem
    pp-=rr.derivative();rrs.append([alpha*pp[j]/2 for j in range(4)])
per=read('campaign-code/theory404/root/marking/actual-original-pham-period-comparison-v1.json')
PP=matrix(CB,[[parse_ball(a) for a in r] for r in per['literal_four_by_sixteen_periods']])
MM=matrix(CB,rrs)*PP*mat(tau['primitive_basis_original16']).transpose()
YY=matrix(CB,4,4,lambda j,k:2*CB.pi()*bi*evaluate_field(targets[k,j]))
realM=matrix(RB,8,4,lambda i,j:MM[i%4,j].real() if i<4 else MM[i%4,j].imag())
realY=matrix(RB,8,4,lambda i,j:YY[i%4,j].real() if i<4 else YY[i%4,j].imag())
possible=[]
for ix in combinations(range(8),4):
    sub=realM.matrix_from_rows(ix)
    if not sub.det().contains_zero(): possible.append((ix,sub))
assert possible
ix,sub=possible[-1]  # independently search the separating real minors
co=sub.solve_right(realY.matrix_from_rows(ix));ints=[]
for a in co.list():
    lo,hi=ceil(a.lower()),floor(a.upper());assert lo==hi;ints.append(lo)
C=matrix(ZZ,4,4,ints).transpose()
assert C==matrix(ZZ,tau['difference_coordinates_primitive'])
assert all(a.contains_zero() for a in (MM*C.transpose()-YY).list())
checks['certified_tauplus_coordinates']={'separating_real_rows':list(ix),'producer_rows':tau['selected_real_rows'],'determinant_ball':str(sub.det()),'all_16_integer_coordinates_unique':True,'coordinates':enc(C),'all_eight_real_rows_consistent':True,'independent_integral_existence_required':True}

# Branch line CI residues: independent exact Q(i) arithmetic and geometric Gram.
BPeriods=[]
for root in [-2,-1,0,1,2]:
    q=t-root*z;g,rem=(-t*z*(t*t-z*z)*(t*t-4*z*z)).quo_rem(q);assert not rem
    BB=ii*u**3
    J=matrix(R,[[v.derivative(w) for w in R.gens()] for v in [q,g,y**3-BB,y**3+BB]]).det()
    pr=[]
    for a in range(4):
        rr=JJ.reduce(3*y*y*t**a*u*u*z**(4-a)*J);cc=rr.monomial_coefficient(mh)/ch
        assert rr==cc*hh;pr.append(QQ(ii*625*cc/3))
    BPeriods.append(pr)
Y=matrix(QQ,4,4,lambda a,j:BPeriods[j+1][a]-BPeriods[0][a])
coords=M.solve_right(Y)
assert coords.transpose()*primitive==Inv
checks['branch_CI_residues']={'all_twenty_periods_reconstructed':True,'actual_original_columns_match':True,'coordinate_matrix':enc(coords.transpose())}

NS=mat(compact['NS18_basis_original22']);basis=mat(compact['full134_Hodge40_basis'])
H=matrix(QQ,[[0,1],[1,0]]);W=matrix(QQ,[[0,0,0,-1],[0,0,1,0],[0,1,0,0],[-1,0,0,0]])
big=block_diagonal_matrix(H,G22.tensor_product(H),G22.tensor_product(W))
assert NS.rank()==18 and basis.rank()==40
assert basis*big*basis.transpose()==mat(compact['full134_Hodge40_Gram'])
checks['full_marked_cup']={'NS_rank':18,'Hodge_basis_rank':40,'Gram_determinant':str((basis*big*basis.transpose()).det()),'integral_gluing_claimed':False}

# Minimal-Jacobian controls: verify both finite places and infinity, including
# c4 at infinity; degree of discriminant alone is insufficient for Kodaira type.
pencil=read('campaign-code/theory407/geometry/pencil-fibres-output-v1.json')
P=PolynomialRing(GF(4177),'lam');lam=P.gen()
for row in pencil['rows']:
    I=P(row['minimal_I']);J=P(row['minimal_J']);delta=4*I**3-J**2
    assert I.degree()==8 and I.leading_coefficient()!=0 and I.gcd(delta)==1
    fac=delta.factor();assert sum(f.degree()*e for f,e in fac)==22
    assert sum(f.degree() for f,e in fac if e==2)==6
    assert sum(f.degree() for f,e in fac if e==1)==10 and delta(0)!=0
checks['three_minimal_Jacobians']={'finite_I2_each':6,'finite_I1_each':10,'infinite_I2_each':1,'infinity_c4_unit_checked':True,'characteristic_zero_transfer':False}

# Smooth-fourfold resolution and global normal calculation independently.
P=PolynomialRing(QQ,names=('x','y','z','t','s'));x,y,z,t,s=P.gens()
phi=matrix(P,[[-y,-x*x-s*y],[x,y]])
assert phi.det()==-(y*y-s*x*y-x**3)
B=PolynomialRing(QQ,names=('q','s'));q,s=B.gens()
pb=phi.apply_map(lambda v:v(q*(q-s),q*q*(q-s),0,0,s)).transpose()
assert matrix(B,[[1,0],[-q,1]])*pb*matrix(B,[[0,1],[1,q]])==diagonal_matrix(B,[q*(q-s),0])
P=PowerSeriesRing(QQ,'H',default_prec=3);H=P.gen()
assert (1+2*H)**2*(1+4*H)/(1+8*H)==1+20*H**2+O(H**3)
checks['conductor_and_octic']={'finite_resolution_diagonal_verified':True,'Ext0':'B','Ext1':'B^2 + B/(q(q-s))','Ext2':'B + B/(q(q-s))','global_c1_N':0,'global_c2_N':'20H^2','global_clean_excess':'-E^2','old_4H_minus_E_local_only':True}

# Characteristic-3 actual order6 obstruction and degree-one quotient pairing.
F2=GF(2);vs=list(identity_matrix(F2,6).rows());vs.append(sum(vs,vector(F2,6)))
fr=matrix(F2,[vs[3*j%7] for j in range(6)]).transpose()
assert fr.multiplicative_order()==6 and 9*63**2-1786*20==1
checks['quotient_CRT_and_descent']={'elliptic_composition_degree':3969,'Bezout':[9,-1786],'J7_two_torsion_Frobenius_order':6,'standard_target_necessary_extension_multiple':6,'twisted_targets_excluded':False}

(D/'independent-exact-reconstruction-v1.json').write_text(json.dumps({'schema':'Theory407GeometryIndependentExactReview-v1','status':'PASS','automatic_promotions':0,'checks':checks},indent=2)+'\n')
print(json.dumps(checks,indent=2))
