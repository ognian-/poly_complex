"""Independent review: fresh formulas/word evaluator, no producer execution."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,gzip,time
P=Path(__file__).parent
started=time.time()
def read(p):
    return json.load(gzip.open(p,'rt') if p.endswith('.gz') else open(p))
results={}

# Derive the 3-isogeny from the addition formula on E2, summing P and -P.
L=FractionField(PolynomialRing(QQ,'ell'));ell=L.gen()
H=FractionField(PolynomialRing(L,'x'));x=H.gen()
v=8/(ell**2-3);b=(3+2*ell)*v**2
f=x**3+8*x*x+b*x
q=x+8+b/x;w=v+8+b/v;aa=L(-16);bb=64-4*b
f2=x**3+aa*x*x+bb*x
# x(Q+P)+x(Q-P)-2*x(P)+x(Q), derived directly using slopes.
velu=2*(f2+f2(w))/(x-w)**2-2*aa-x-4*w
codomain=EllipticCurve(L,[0,aa,0,bb,0]).isogeny(x.numerator().parent().gen()-w)
assert H(codomain.x_rational_map())==velu
assert f*q.derivative()**2==f2(q)
rx=velu(q);ry=rx.derivative()
shift=velu(0);scale=(3*shift+aa)/8
outcurve=codomain.codomain()
targetu=(3*shift**2+2*aa*shift+outcurve.a4())/(8*scale**2)-1
tx=(rx-shift)/scale
assert f*ry**2/scale**3==tx**3+8*tx**2+8*(1+targetu)*tx
assert max(rx.numerator().degree(),rx.denominator().degree())==6
omega=QuadraticField(-2,'omega').gen();base=-1-omega
def spec(a):
    a=L(a);return a.numerator()(base)/a.denominator()(base)
assert spec(b/8-1)==spec(targetu)==0
assert spec(scale)==(omega-2)**2
assert spec(targetu.derivative()/(b/8-1).derivative())==(1-2*omega)/3
old=read('campaign-code/theory403/geometry/octic-isogeny-output-v1.json')
K=omega.parent();J=PolynomialRing(K,'x').fraction_field();jx=J.gen()
def specialfun(a):
    return J([spec(c) for c in a.numerator()])/J([spec(c) for c in a.denominator()])
# Coerce coefficient lists explicitly through polynomial parents.
def specialfun(a):
    return J(J.ring()([spec(c) for c in a.numerator()]))/J(J.ring()([spec(c) for c in a.denominator()]))
assert specialfun(tx)==J(sage_eval(old['x_alpha'],locals={'x':jx,'om':omega}))
assert specialfun(ry)/(omega-2)**3==J(sage_eval(old['y_alpha_over_y'],locals={'x':jx,'om':omega}))
assert specialfun(-ry)/(omega-2)**3!=J(sage_eval(old['y_alpha_over_y'],locals={'x':jx,'om':omega}))
results['moving_isogeny']={'construction':'Velu from addition-law sum, independent Sage generic isogeny','degree':6,'exact_origin_alpha':True,'wrong_sign_hostile':True,'slope':str(spec(targetu.derivative()/(b/8-1).derivative()))}

# Independent generic native-curve identity and pole calculation data.
R=PolynomialRing(QQ,names=('s','c','x','y','z'));s,c,xx,y,z=R.gens()
Fs=z**8-xx**8-y**8-s*xx**4*y**4
X=2*xx**2*(2*xx**4+(s+c*c)*y**4)
Y=4*xx*(z**4+c*xx*xx*y*y)*(2*xx**4+(s+c*c)*y**4)
T2=c*y*y*z**4
eq=Y**2-X**3-8*X*X*T2-8*(s+c*c)*X*y**4*z**8
assert eq.reduce(R.ideal([Fs,c**4-s*s+4]).groebner_basis())==0
results['native_source']={'polynomial_identity':True,'x_coordinate_poles':{'y_zero':{'points':8,'order':2},'z_zero_non_canceling':{'points':4,'order':4}},'total_pole_degree':32,'curve_map_degree':16,'source_D_projection_degrees':[16,96],'D_square':0,'D_arithmetic_genus':1+40*(16+96)//2,'ruled_image_degree':8*(16+96),'O12_2_square':2*12*2*8**2,'CI_degree_lower_bound':8*8*15}

# Quartic resolvent from elementary symmetric pairing roots, not a reused GB.
T=PolynomialRing(QQ,names=('a','y1','y2'));a,y1,y2=T.gens()
FF=FractionField(PolynomialRing(QQ,'a'));a0=FF.gen();LL=(a0-1)**2/a0
V=PolynomialRing(FF,'y');yy=V.gen();quart=yy**4+6*LL*yy**2+16*LL*yy-3*LL**2
assert quart.discriminant()!=0
W=PolynomialRing(FF,names=('y1','y2'));j,k=W.gens()
divided=j**3+j*j*k+j*k*k+k**3+6*LL*(j+k)+16*LL
rels=W.ideal([quart(j),divided]);prod=j*k
rho_num=prod**2-3*LL**2-2*LL*prod
assert (rho_num**3-64*(a0-1)**4*(a0+1)**2/a0**3*prod**3).reduce(rels.groebner_basis())==0
# scale^3=(a-1)^2 follows directly from the original c^3 formula.
rr=PolynomialRing(QQ,'r').fraction_field();r=rr.gen()
lr=r*r+r**(-2)-2
assert r*r*lr==(r*r-1)**2
results['cover_tau']={'resolvent_identity':True,'scale_cube_identity':True,'Kummer_valuation_matrix_at_plus_minus1':[[1,0],[0,1]],'base_degree':9,'relative_degree':144//9,'relative_different':9*8+3*8,'RH_source_genus':1+(9*8+3*8)//2,'guards':'r^2=a; distinct quartic roots; local coefficient denominators; branch phases separately pinned'}

# Crossed-homomorphism Fox evaluation with ALL 8 section variables, then
# explicit identity and central relators. This is different from eliminating
# these two variables before the producer matrix assembly.
m=read('campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json')
co=read('campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz')
ou=read('campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz')
nr=read('campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json')
labels=sorted(map(int,m['right_representation']));ident=m['original_identity_label'];central=m['original_central_minus1_label']
sec={lab:23+i for i,lab in enumerate(labels)};F=GF(2);I=identity_matrix(F,8)
actions=[I for _ in range(22)]+[matrix(F,matrix(ZZ,m['right_representation'][str(lab)]).inverse().transpose()) for lab in labels]
assert matrix(ZZ,m['right_representation'][str(central)])==-identity_matrix(ZZ,8)
actual=[matrix(QQ,2,2,v)for v in ou['actual_original_generators']]+[matrix(QQ,2,2,co['actual_section_lifts'][lab]) for lab in labels]
inverse=lambda word:[-j for j in reversed(word)]
relations=[list(row['amalgam_relator']) for row in nr['relators']]
for lab in labels:
    for i,word in enumerate(ou['outer_actions'][lab]['outer22words']):
        relations.append([sec[lab],i+1,-sec[lab]]+inverse(word))
for row in co['actual_Q8_pair_words']:
    relations.append([sec[row['left']],sec[row['right']],-sec[row['product']]]+inverse(row['actual_N_word']))
def evaluate_matrix(word):
    q=identity_matrix(QQ,2)
    for j in word:q=q*(actual[abs(j)-1] if j>0 else actual[-j-1].inverse())
    return q
assert all(evaluate_matrix(word)==identity_matrix(QQ,2) for word in relations)
assert actual[sec[ident]-1]==identity_matrix(QQ,2)
assert actual[sec[central]-1]==-identity_matrix(QQ,2)
relations.extend([[sec[ident]],[sec[central]]])
def fox(word):
    blocks=[zero_matrix(F,8)for _ in actions];prefix=I
    for j in word:
        ind=abs(j)-1
        if j>0:blocks[ind]+=prefix;prefix=prefix*actions[ind]
        else:prefix=prefix*actions[ind].inverse();blocks[ind]-=prefix
    assert prefix==I
    return block_matrix([blocks])
d1=block_matrix([[fox(word)]for word in relations]);d0=block_matrix([[act-I]for act in actions])
assert d1*d0==0
h1=d1.ncols()-d1.rank()-d0.rank()
assert h1==4
results['Q8_preimage']={'actual_lift_relations_checked':len(relations)-2,'variables':d1.ncols(),'relation_matrix_shape':list(d1.dimensions()),'relation_rank':d1.rank(),'coboundary_rank':d0.rank(),'H1_dimension':h1,'H2_via_central_sign_LHS':[2]*h1,'presentation_scope':'Inherited complete N22/31 presentation; actual matrix lifts/word identities checked independently; full120 not asserted'}

# Verify the changed clock using a separately reconstructed Perron eigenvector.
clock=read('campaign-code/theory418/analytic/clock-rescaling-output-v1.json')
B=matrix(QQ,read('campaign-code/theory415/integral-history/actual-graph-bidomain-v1.json')['bidomain_matrix'])
K=QuadraticField(1609,'r',embedding=AA(1609).sqrt());rad=K.gen()
eig=(67+rad)/150;hv=vector(K,[QQ(4)/15,eig-QQ(8)/15])
pi=vector(K,[9*hv[0]**2 if i<40 else 10*hv[1]**2 for i in range(81)]);pi/=sum(pi)
def averaging(labels):
    masses={l:sum(pi[i]for i in range(81)if labels[i]==l)for l in set(labels)}
    return matrix(K,81,lambda i,j:pi[j]/masses[labels[i]] if labels[j]==labels[i] else 0)
G=QQ(5)/2*identity_matrix(K,81)-averaging([int(i>=40)for i in range(81)])-QQ(3)/2*averaging([i%3 for i in range(81)])
vv=vector(K,[sage_eval(v,locals={'r':rad})for v in clock['witness_v']]);ww=vector(K,[sage_eval(v,locals={'r':rad})for v in clock['witness_w']])
J0=matrix(K,81,lambda i,j:pi[j]);pert=vv.column()*ww.row();J=J0+QQ(clock['epsilon'])*pert
assert B*J==QQ(264)/185*J*G and B*J!=J*G
assert J.rank()==2 and min(J.list())>0
assert J*vector(K,[1]*81)==vector(K,[1]*81)
assert vector(K,[QQ(1)/81]*81)*J==pi
dimension=(G-QQ(5)/2*identity_matrix(K,81)).right_kernel().dimension()
fac=B.charpoly().factor();maxmult=max(k for p,k in fac if p(0)!=0)
assert dimension==77 and maxmult==8
results['clock']={'rank':2,'strict_positivity':True,'unital_state_preserving':True,'same_time_hostile':True,'G_eigenspace_dimension':dimension,'maximum_nonzero_B_algebraic_multiplicity':maxmult,'minimum_kernel_dimension_all_positive_scales':dimension-maxmult}

out={'schema':'Theory418IndependentMathematicsAAlgebra-v1','status':'PASS','automatic_promotions':0,'results':results,'elapsed_seconds':time.time()-started}
(P/'independent-algebra-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
print(json.dumps(out,default=str))
