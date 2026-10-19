"""Inspectable ideal and membership certificates for the surface and its origin."""
from sage.all import *
from pathlib import Path
import importlib.util,json,hashlib,time
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2];start=time.time()
spec=importlib.util.spec_from_file_location('ci',ROOT/'campaign-code/theory435/octic/check_complete_intersection_v1.py');ci=importlib.util.module_from_spec(spec);spec.loader.exec_module(ci)
L,R,x,F,z,c,s=ci.setup();x0,x1,x2,x3,x4,x5=x
A=x0*x1;B=x3*x4;U=x0**4+x1**4;V=x3**4+x4**4;C=x2**4;D=x5**4;K=s*A*A;M=s*B*B;T=prod(x)
q=[A*x5*x5-B*x2*x2,K*U-C*V,K*K-V*V+M*M]
I=R.ideal(q).saturation(R.ideal(T))[0]
old=json.load(open(ROOT/'campaign-code/theory433/root/octic-diagonal-base-output-v1.json'))
assert I==R.ideal([R(f.replace('zeta8','('+str(z)+')'))for f in old['surface_generators']])
assert I.radical()==I and I.hilbert_polynomial()==64*PolynomialRing(QQ,'t').gen()**2-512*PolynomialRing(QQ,'t').gen()+1184
J=R.ideal(F,q[0],q[1]);E=J.quotient(I)
Z=[]
for cc in [c,-c,z*z*c,-z*z*c]:
    Z.append(R.ideal(x2*x2-cc*A,x5*x5-cc*B,U-(cc*cc/s)*V))
union=Z[0]
for Zi in Z[1:]:union=union.intersection(Zi)
T0=R.ideal(x0,x2,F);T1=R.ideal(x1,x2,F)
support=union.intersection(T0).intersection(T1)
assert I.intersection(E)==J and (I+E).dimension()==2
assert E.saturation(R.ideal(T))[0]==union and E.radical()==support
print('PASS global linkage and all boundary support',flush=True)
# Membership witnesses for every printed generator of the saturated ideal.
# These establish I subset Q:T^N directly, without a black-box degree test.
Q=R.ideal(q);witnesses=[]
for g in I.gens():
    n=0
    while n<=12 and T**n*g not in Q:n+=1
    assert n<=12
    multipliers=(T**n*g).lift(Q)
    assert sum(a*b for a,b in zip(multipliers,q))==T**n*g
    witnesses.append({'generator':str(g),'coordinate_product_power':n,'multipliers':list(map(str,multipliers))})
assert I.quotient(R.ideal(T))==I
print('PASS printed torus-saturation membership witnesses',flush=True)
# Exact rational-scroll origin; this is a different complete intersection
# presentation from the old Qplus/Qminus relation.
P=PolynomialRing(L,['y0','y1','y2','y3','y4','y5']);k,l,v,a,b,u=P.gens()
target=P.ideal(k*b-l*a,k*u-v*a,l*u-v*b,v*v-k*k-l*l,u*u-a*a-b*b,v*u-k*a-l*b)
assert target.dimension()==3 and target.is_prime()
target_hp=target.hilbert_polynomial();assert 2*target_hp[2]==4
phi=P.hom([K,M,V,C,D,U],R)
pull=R.ideal([phi(f)for f in target.gens()]).saturation(R.ideal(x))[0]
minus=R.ideal(A*x5*x5+B*x2*x2,q[1],q[2]).saturation(R.ideal(T))[0]
phase=R.hom([x0,x1,x2,x3,x4,z*z*x5],R)
assert minus==R.ideal([phase(g)for g in I.gens()])
assert pull==I.intersection(minus) and pull.radical()==pull
assert pull.hilbert_polynomial()[2]==128 and (I+minus).dimension()==2
base=R.ideal(K,M,V,C,D,U);assert base.radical()==R.ideal(x)
assert pull.saturation(R.ideal(T))[0]==pull
print('PASS degree4 scroll pullback, two exchanged degree128 sheets, no boundary extras',flush=True)
def ideal_data(A):
    return {'generators':list(map(str,A.gens())),'reduced_Groebner_basis':list(map(str,A.groebner_basis())),'affine_cone_dimension':int(A.dimension()),'Hilbert_polynomial':str(A.hilbert_polynomial())}
def equality_row(name,left,right):
    B=list(left.groebner_basis());C=list(right.groebner_basis());assert B==C
    return {'identity':name,'common_reduced_Groebner_basis':list(map(str,B)),
        'left_generators':list(map(str,left.gens())),'right_generators':list(map(str,right.gens())),
        'left_in_right_lifts':[list(map(str,g.lift(right)))for g in left.gens()],
        'right_in_left_lifts':[list(map(str,g.lift(left)))for g in right.gens()]}
checks=[equality_row('I intersect E = (F,Q1,Q2)',I.intersection(E),J),
        equality_row('E torus saturation = union of four residual CI surfaces',E.saturation(R.ideal(T))[0],union),
        equality_row('radical(E) = four CI surfaces union T0 union T1',E.radical(),support),
        equality_row('quartic pullback scroll = S union its x5-to-i*x5 translate',pull,I.intersection(minus)),
        equality_row('I:(coordinate product)=I',I.quotient(R.ideal(T)),I)]
out={'schema':'Theory436OcticLinkageScrollCertificate-v1','status':'PASS','automatic_promotions':0,
 'field_model':ci.FIELD_MODEL,'field_polynomial':str(L.defining_polynomial()),'zeta8':str(z),'sqrt2':str(s),'c':str(c),'ring_order':str(R.term_order()),
 'F':str(F),'unsaturated_Q':list(map(str,q)),'coordinate_product':str(T),
 'surface':ideal_data(I),'linkage_CI':ideal_data(J),'residual':ideal_data(E),
 'four_residual_ideals':[ideal_data(ZZ)for ZZ in Z],'boundary_ideals':[ideal_data(T0),ideal_data(T1)],
 'saturation_memberships':witnesses,'exact_ideal_equalities':checks,
 'boundary_multiplicity_certificate':{'local_elimination':'x0=B*x2^2/(x1*x5^2); Q2=x2^4*(sqrt2*B^2*U/x5^4-V)','unit_numerator_T0':str(s*B*B*x1**4-V*x5**4),'unit_remainder_T0':str(T0.reduce(s*B*B*x1**4-V*x5**4)),'symmetry':'swap x0 and x1','multiplicity_each':4,'degree_equation':'256 = 128 +4*16+4*8+4*8'},
 'scroll':{'target_coordinates':['K','L','V','C','D','U'],'target_ideal':ideal_data(target),'quartic_map':list(map(str,[K,M,V,C,D,U])),'target_degree':4,'pullback':ideal_data(pull),'opposite_sheet':ideal_data(minus),'pullback_degree':256,'each_sheet_degree':128,'sheet_exchange':'x5 maps to i*x5','scheme_equal_and_reduced':True,'no_coordinate_boundary_components':True,
 'geometric_argument':'The six quartics have no projective common zero, define phi with phi*O(1)=O(4), and hence phi is finite. The target is Segre(P1 times smooth conic), degree4. Its pullback degree is 4^3*4=256; on the dense torus its rank-one relation KD=LC splits into the two square-root signs. The exact saturated union equality excludes hidden boundary components. The phase exchange and reducedness give degree128 per sheet.'},
 'nonclaims':['No irreducibility inference for either S sheet','The residual boundary surfaces T0,T1 are not the historical excess curves','No ambient H4 saturation or old marking from these ideal certificates'],
 'elapsed_seconds':time.time()-start}
with (HERE/'linkage-scroll-certificate-v1.json').open('x')as fh:json.dump(out,fh,indent=2);fh.write('\n')
print(json.dumps({'status':'PASS','surface_generators':len(I.gens()),'saturation_max_power':max(w['coordinate_product_power']for w in witnesses),'seconds':time.time()-start}),flush=True)
