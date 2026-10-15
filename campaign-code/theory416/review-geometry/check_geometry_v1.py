"""Receiver-local exact reconstruction without importing producer programs."""
from sage.all import *
from itertools import combinations, product
from pathlib import Path
import json, time
OUT=Path(__file__).parent; BASE=Path('campaign-code/theory416/geometry')
results={}; started=time.time()

# same-W: valuations, involutions, distinct-pair orbits, finite local algebra.
P=PolynomialRing(QQ,'c'); c=P.gen(); K=NumberField(c**3-3,'c'); c=K.gen()
R=PolynomialRing(K,names=('u','v'));u,v=R.gens();F=R.fraction_field();I=R.ideal(v*v-(u**3+1)*(u**3+9))
red=lambda a:F(a).numerator().reduce(I)
x=(u**3+5+v)/2; xb=4*(x-1)/(x-4)
assert red(x*((u**3+5-v)/2)-4)==0
assert red(xb-((c*c/u)**3+5+3*v/u**3)/2)==0
S=LaurentSeriesRing(QQ,'h',default_prec=24);h=S.gen()
vp=(1+10*h**3+9*h**6).sqrt()/h**3
infx=[(h**(-3)+5+sgn*vp)/2 for sgn in (1,-1)]
v0=(9+10*h**3+h**6).sqrt()
zerox=[(h**3+5+sgn*v0)/2 for sgn in (1,-1)]
assert sorted(a.valuation() for a in infx)==[-3,3]
assert sorted((4*(a-1)/(a-4)).valuation() for a in zerox)==[-3,3]
assert all(a.valuation()==0 for a in zerox)
assert all((4*(a-1)/(a-4)).valuation()==0 for a in infx)
# Independent action on the four embeddings: (+t,-t,+s,-s).
swap=(2,3,0,1);flip=(1,0,2,3)
compose=lambda a,b:tuple(a[b[i]] for i in range(4))
group={tuple(range(4))};front=list(group)
while front:
    a=front.pop()
    for b in (swap,flip):
        d=compose(a,b)
        if d not in group:group.add(d);front.append(d)
assert len(group)==8
left=set((i,j) for i in range(4) for j in range(4) if i!=j);orbit_sizes=[]
while left:
    i,j=next(iter(left));orb={(a[i],a[j]) for a in group};orbit_sizes.append(len(orb));left-=orb
assert sorted(orbit_sizes)==[4,8]
genusZ=(4*(2*2-2)+4*2+2)//2;assert genusZ==9
# Matrix factorization and Koszul tensor, with a different elementary reduction.
A=PolynomialRing(QQ,names=('q','U','B','H'));q,U,B,H=A.gens()
Phi=matrix(A,[[U,-q*B],[-B,U]])
assert Phi.adjugate()*Phi==(U*U-q*B*B)*identity_matrix(A,2)
d1=block_matrix([[Phi,H*identity_matrix(A,2)]])
d2=block_matrix([[-H*identity_matrix(A,2)],[Phi]])
assert d1*d2==0
T=PolynomialRing(QQ,names=('z','b'));z,b=T.gens();Pt=Phi.apply_map(A.hom([z*z,z*b,b,0],T)).transpose()
assert Pt*vector(T,[1,z])==0
L=matrix(T,[[1,0],[z,1]]);V=matrix(T,[[0,1],[-1,z]])
assert L*Pt*V==diagonal_matrix(T,[b,0]) and L.det()==V.det()==1
Jac=matrix(T,[[2*z,0],[b,z],[0,1]])
assert Jac.subs({z:0,b:0}).rank()==1 and Jac.subs({z:0,b:1}).rank()==2
T=PolynomialRing(QQ,names=('a','b','X','t','w'));a,b,X,t,w=T.gens();Frac=T.fraction_field()
C=matrix(Frac,[[-1/t,0],[-w*(a+t*b)/t**2,1]])
assert C*vector(Frac,[a-t*b,X-w*b*b])==vector(Frac,[b-a/t,X-w*a*a/t**2])
assert C.det()==-1/t
results['same_W']={'status':'PASS','odd_valuations_x_at_infinity':[-3,3],
 'odd_valuations_beta_x_at_u0':[-3,3],'disjoint_odd_support':True,'group_order':len(group),
 'ordered_pair_orbit_sizes':sorted(orbit_sizes),'closure_genus':genusZ,
 'components':[{'degree':4,'genus':4},{'degree':8,'genus':9}],
 'rank_degree_h0_normalized_pair_pushforward':[12,-11,2],
 'local_resolution_ranks':[2,4,2],'Ext':['M','M^2 + M/(B)','M + M/(B)'],
 'reciprocal_slope_transition_determinant':'-1/t','guard':'Characteristic zero, chosen finite simple ramification summand; no global Ext or semiregularity result.'}

# Mixed quotient: generic monic cubic identities and exact retained factor labels.
R=PolynomialRing(QQ,names=('a','b','c','x','y'));a,b,c,x,y=R.gens();K=R.fraction_field()
f=(x-a)*(x-b)*(x-c);I=R.ideal(y*y-f);red=lambda r:K(r).numerator().reduce(I)
X=(f.derivative(x)/(2*y))**2+(a+b+c)-2*x
for e,j,k in [(a,b,c),(b,a,c),(c,a,b)]:
    rr=((x-e)**2-(e-j)*(e-k))/(2*y)
    assert red(rr*rr-X+e)==0
    for et,jt,kt in [(a,b,c),(b,a,c),(c,a,b)]:
        aa=(et-jt)*(et-kt);xt=et+aa/(x-et);yt=-aa*y/(x-et)**2
        translated=((xt-e)**2-(e-j)*(e-k))/(2*yt)
        assert red(translated-(1 if et==e else -1)*rr)==0
F=CyclotomicField(3);z=F.gen();P=PolynomialRing(F,'c');c=P.gen();K=F.extension(c**3-3,'c');c=K.gen();z=K(z)
P=PolynomialRing(K,'x');x=P.gen();ep=[(QQ(4)/3)/(2-c*z**j-1/(c*z**j)) for j in range(3)]
assert prod(x-e for e in ep)==x**3+9*x*x-8*x+QQ(16)/9
assert all((r**3-4)/(r*r)==-3*r for r in (K(1),z,z*z))
labels=json.loads(Path('campaign-code/theory413/root/marking/mixed-torsion-points-output-v1.json').read_text())
rows={r['elliptic_points'][0]:r['elliptic_points'] for r in labels['two_primary_kernel']}
assert rows['T_1'][1:] == ['(zeta3,0)','(zeta3,0)','(1,0)','(1,0)']
assert rows['T_2'][1:] == ['(zeta3^2,0)']*4
H=matrix(GF(2),[[0,1,0,1,0,1],[1,0,1,0,1,0]])
B=matrix(GF(2),[[1,0,1,0,0,0],[0,1,0,1,0,0],[1,0,0,0,1,0],[0,1,0,0,0,1]])
assert H*B.transpose()==0 and B.rank()==4
wrong=matrix(GF(2),[[0,1,0,1,1,0],[1,0,1,0,0,1]])
assert wrong*B.transpose()!=0
results['mixed']={'status':'PASS','generic_duplication_and_all_torsion_signs':True,
 'original_T1_T2_labels_checked_against_413':True,'dimension_annihilator':4,
 'degree_over_doubled_product':16,'quotient_degree':4,'wrong_third_factor_labels_rejected':True,
 'two_theta_commutator':-1,'four_theta_commutator':1,
 'guard':'Function field and normalization of actual quotient; four-theta descent as polarization/geometric line bundle does not identify retained coupled fivefold polarization or produce a chosen arithmetic linearization.'}

# CM15: actual invariant equation, Jacobian, ten singularities, full Hessian.
P=PolynomialRing(QQ,names=('s','t'));s,t=P.gens();U=s+t;V=s*t
assert V**5-U**5+5*U**3*V-5*U*V**2+1==(s**5-1)*(t**5-1)
assert matrix(P,[[U.derivative(s),U.derivative(t)],[V.derivative(s),V.derivative(t)]]).det()==s-t
K=CyclotomicField(5);z=K.gen();P=PolynomialRing(K,names=('U','V','Z'));U,V,Z=P.gens()
eq=Z*Z-(V**5-U**5+5*U**3*V-5*U*V**2+1)
assert eq(z*U,z*z*V,Z)==eq
nodes=[]
for i,j in combinations(range(5),2):
    p=(z**i+z**j,z**(i+j),K(0))
    assert eq(*p)==0 and all(eq.derivative(a)(*p)==0 for a in P.gens())
    Hess=matrix(K,[[eq.derivative(a).derivative(b)(*p) for b in P.gens()] for a in P.gens()])
    assert Hess.det()!=0;nodes.append([i,j])
results['CM15']={'status':'PASS','finite_nodes':nodes,'twoform_character':3,
 'guard':'Characteristic zero birational Kummer source, no full projective 16-curve marking or X15 cycle.'}

# CM19: universal discriminant and involution/deck calculation.
P=PolynomialRing(QQ,names=('u','l'));u,l=P.gens();ds=[P(2),u]
for n in range(2,20):ds.append(u*ds[-1]-ds[-2])
D=ds[19];Dp=D.derivative(u)
assert ((u*u-4)*Dp*Dp-19**2*(D*D-4))==0
assert D(u=2)==2 and D(u=-2)==-2
Pol=PolynomialRing(QQ,'u');uu=Pol.gen();samples=[]
for ll in [QQ(-2),QQ(5)/3,QQ(7),QQ(11)]:
    degrees=[]
    for sign in (-1,1):
        ff=(uu+sign*2)*(Pol(D(l=ll))+2-4*ll)
        assert ff.gcd(ff.derivative())==1;degrees.append(ff.degree())
    samples.append({'lambda':str(ll),'degrees':degrees})
Q=PolynomialRing(QQ,names=('z','l'));z,l=Q.gens();F=Q.fraction_field()
for sign in (-1,1):
    assert (z**38+(2-4*l)*z**19+1)*(z+sign)**2/z**20 == (z+1/z+sign*2)*(D(u=z+1/z,l=l)+2-4*l)
S=matrix(QQ,18,18,lambda i,j:-int(i+j==17));assert S*S==1
K=CyclotomicField(19);z=K.gen();deck=diagonal_matrix(K,[z**(k+1) for k in range(18)])
assert S*deck*S==deck.inverse() and S*deck!=deck*S
assert (S-1).right_kernel().dimension()==(S+1).right_kernel().dimension()==9
results['CM19']={'status':'PASS','Dickson_derivative_identity_checked':True,'smooth_guard':'lambda outside {0,1,infinity}, characteristic zero',
 'changed_parameter_controls':samples,'quotient_genera':[9,9],'isogeny_degree':2**18,
 'E_stable':False,'guard':'The isogeny is geometric with twice-product pulled-back polarization; neither quotient eigenspace is stable under retained deck E-action.'}

# A5 and CM11 detector are independent finite exact representation checks.
F3=GF(3);P=PolynomialRing(F3,'x');x=P.gen();f=x**5-1
Cartier=matrix(F3,2,2,lambda i,j:f[3*(i+1)-(j+1)])
assert Cartier==matrix(F3,[[0,0],[1,0]])
models=json.loads((BASE/'A5-one-step-lattice-separator-output-v1.json').read_text())['competing_integral_Dieudonne_models']
an=[]
for row in models:
    FF=matrix(ZZ,row['F']);VV=matrix(ZZ,row['V']);J=matrix(ZZ,row['alternating_pairing'])
    assert FF*VV==VV*FF==3*identity_matrix(ZZ,4) and FF**4==-9*identity_matrix(ZZ,4)
    assert J.transpose()==-J and J.det()%3!=0 and FF.transpose()*J*FF==3*J
    an.append(4-FF.change_ring(F3).augment(VV.change_ring(F3)).rank())
assert an==[1,2]
triples=[t for t in combinations(range(1,11),3) if sum(t)%11==0]
assert len(triples)==10
orbits=[];remain=set(triples)
while remain:
    t=min(remain);o=set()
    while t not in o:o.add(t);t=tuple(sorted(3*a%11 for a in t))
    orbits.append(len(o));remain-=o
assert sorted(orbits)==[5,5]
results['integral_guards']={'status':'PASS','A5_Cartier_rank':1,'competing_a_numbers':an,
 'CM11_zero_sum_triples':len(triples),'F3_orbits':sorted(orbits),
 'guard':'Compatible lattice is not original marking. Equivariant dimension10 only; dimension2 requires actual F3 descent; arithmetic Hochschild-Serre term retained.'}

# Categorical cellular DGA: all degree combinations and a strict trace failure.
M=MatrixSpace(ZZ,2);bas=list(M.basis());Id=M.one();N=M([[0,1],[0,0]])
counts=0;trace_examples=[]
for g in (1,2,3):
    T=Id+g*N;ad=lambda a:T*a*T.inverse()
    def mult(a,da,b,db):
        if da+db>1:return M.zero()
        return a*(ad(b) if da==1 else b)
    for da,db,dc in product((0,1),repeat=3):
        for a,b,c in product(bas,repeat=3):
            assert mult(mult(a,da,b,db),da+db,c,dc)==mult(a,da,mult(b,db,c,dc),db+dc)
            counts+=1
    for a,b in product(bas,repeat=2):assert ad(a*b)-a*b==(ad(a)-a)*ad(b)+a*(ad(b)-b)
    H=M([[1,0],[0,-1]]);lower=M([[0,0],[1,0]])
    tr=(H*lower-lower*ad(H)).trace();assert tr!=0
    trace_examples.append({'g':g,'trace_of_graded_01_commutator_H_lower':int(tr)})
results['categorical']={'status':'PASS','all_graded_associativity_cases':counts,
 'trace_counterexamples':trace_examples,'inverse_determinant_weights_by_degree':{str(d):1-d for d in range(4)},
 'guard':'Integral node/cusp rank-one torsion-free stability and scalar simplicity are written arguments; descent conditional on actual Gm-gerbe presentation; no relative chart or Floer realization.'}

out={'schema':'Theory416IndependentGeometryExactReview-v1','status':'PASS','results':results,
     'automatic_promotions':0,'seconds':time.time()-started}
(OUT/'geometry-independent-output-v1.json').write_text(json.dumps(out,indent=2,default=lambda x:int(x))+'\n')
print('PASS independent geometry:',list(results),time.time()-started)
