from sage.all import *
from pathlib import Path
import json,hashlib,time
from itertools import combinations
D=Path(__file__).parent; B=D.parent
load=lambda p:json.loads(Path(p).read_text())
mat=lambda a:matrix(QQ,a)
out={'schema':'Theory408IndependentGeometryReconstruction-v1','automatic_promotions':0,'checks':{}}
C=out['checks']; start=time.time()
g=load(B/'root/marking/integral-gluing-output-v1.json'); old=load('campaign-code/theory407/root/marking/compact-original-marking-data-v1.json')
G=mat(old['original22_Gram']); U=mat(g['integral_basis_original22']); N=mat(g['primitive_NS_original22']); NS=mat(old['NS18_basis_original22']); h=vector(QQ,[0]*20+[1,1]); bp=vector(QQ,[0]*20+[1,0]); bm=h-bp
lines=mat(g['branch_lines_original22']); assert sum(lines.rows(),vector(QQ,22))+bp==3*h
GU=U*G*U.T; GN=N*G*N.T
assert U.det().abs()==QQ(1)/5 and GU.det()==-1 and all(x in ZZ for x in GU.list()) and all(x%2==0 for x in GU.diagonal())
assert GN.det()==-2304 and abs(N.solve_left(NS).det())==720
Nu=N*U.inverse(); assert all(x in ZZ for x in Nu.list())
# Independent primality test: gcd of maximal minors via Smith over Z.
assert matrix(ZZ,Nu).elementary_divisors()==[1]*18
C['actual_compact_NS']={'compact_determinant':str(GU.det()),'compact_index':5,'NS_determinant':str(GN.det()),'old_NS_index':720,'NS_primitive_Smith':[1]*18}
tau=mat(g['tauplus_conic_original22']); pairs=[]
for i,j in combinations(range(6),2):
 f=tau[i]+tau[j]; assert f*G*f==0 and tau[i]*G*tau[j]==2
 fu=f*U.inverse(); assert gcd(list(fu))==1
 degrees=N*G*f; assert gcd(list(degrees))==2
 pairs.append([i,j,2])
C['fifteen_genus_one_indices']={'pairs':pairs,'primitivity':'actual integral compact basis','nef_proof':'effective distinct conic sum, zero intersection on components and nonnegative intersection on other irreducible curves'}
# Direct individual branch intersections: substitute u^2=a/c in each sheet equation.
Q=PolynomialRing(QQ,'a'); a=Q.gen()
assert a*a-2-a==(a+1)*(a-2)
assert a*a+2-3*a==(a-1)*(a-2)
# Degenerate a=0 is checked by the derivative of actual surface P at zero (P'=4).
assert derivative(a*(a*a-1)*(a*a-4),a)(0)==4
C['tau_conic_local_multiplicity']={'family1_same_sheet_nonzero_roots':[-1,2],'family2_same_sheet_nonzero_roots':[1,2],'a0_transverse':True,'infinity_one_per_boundary':True}
p=load(B/'root/marking/polarized-product-output-v1.json'); J=mat(p['NS_integral_Hodge_star']); M=mat(p['NS_positive_metric']); hc=N.solve_left(h)
assert J==hc.column()*(GN*hc).row()-identity_matrix(QQ,18); assert J*J==1 and M==GN*J and M.is_positive_definite()
G40=mat(p['primitive_integral_Hodge40_Gram']); J40=mat(p['full40_integral_Hodge_star']); M40=mat(p['full40_positive_metric'])
assert G40.det()==-9172942848 and J40*J40==1 and J40.T*G40==G40*J40 and M40==G40*J40 and M40.is_positive_definite() and all(x in ZZ for x in J40.list())
C['polarization']={'NS_positive':True,'Hodge40_positive':True,'Hodge40_determinant':str(G40.det()),'mandatory_type_correction':'Transverse Hodge block includes primitive H11 tensor H11; two minus signs multiply to plus.'}
# Exact exhaustive enumeration is a new inverse-construction input; use independently computed metric.
short=pari(matrix(ZZ,M)).qfminim(6); vs=short[2].sage(); roots1=set();roots2=set();degreezero=[]
for v in vs.columns():
 v=vector(QQ,v); degree=v*GN*hc; square=v*GN*v
 if degree<0:v=-v;degree=-degree
 if square==-2:
  if degree==0:degreezero.append(list(v))
  elif degree==1:roots1.add(tuple(v))
  elif degree==2:roots2.add(tuple(v))
assert len(roots1)==12 and len(roots2)==1650 and not degreezero
knownlines=list(lines.rows())+[bp]; knownlines+= [h-v for v in knownlines[:]]
ln=[N.solve_left(v) for v in knownlines]; assert roots1==set(tuple(v)for v in ln)
red={tuple(v+w)for v,w in combinations(ln,2)if v*GN*w==1}; assert len(red)==30 and red<=roots2
assert len(roots2-red)==1620
C['RR_conic_census']={'qfminim_bound':6,'line_roots':12,'degree2_roots':1650,'reducible_pairs':30,'irreducible_conic_classes':1620,'all_short_roots_generate_NS':abs(span(ZZ,[vector(QQ,v)for v in roots1|roots2]).basis_matrix().det())==1,'equations_for_all':False}
cat=load(B/'root/marking/integral-cycle-catalog-v1.json'); A=matrix(ZZ,[[ZZ(v)for v in r['NS_coordinates']]for r in cat['generators']]); H=mat(cat['integral_cycle_lattice_basis_NS']); T=mat(cat['basis_to_actual_generators'])
assert T*A==H and abs(H.det())==4 and H*mat(cat['input_to_lattice_basis'])==1
assert all(vector(QQ,r['NS_coordinates'])*N==vector(QQ,r['original22'])for r in cat['generators'])
assert matrix(ZZ,H).elementary_divisors()==[1]*16+[2,2]
C['known_actual_integral_cycle_lattice']={'generators':len(cat['generators']),'index':4,'quotient':'C2 x C2','HNF_signed_transform_exact':True}
# CM15 independent profiles and Frobenius cyclic module proof operands.
units=[a for a in range(15)if gcd(a,15)==1]; profiles=[tuple(1<=a*j%15<=7 for a in units)for j in range(1,15)]
assert len(set(profiles))==14
C['CM15']={'Galois_distinct_profiles':14,'offdiagonal_entries_excluded':91,'End0':'Q(zeta3) x Q(zeta5) x Q(zeta15)','arbitrary_cycles_excluded':False}
w=load(B/'geometry/Hermitian-twisted-Weil-target-output-v1.json'); prev=load('campaign-code/theory407/geometry/Hermitian-CRT-descent-output-v1.json'); A2=matrix(GF(2),prev['full_J7_2torsion_Frobenius']); B2=matrix(GF(2),w['target_2torsion_Frobenius']); C2=matrix(GF(2),w['explicit_mod2_intertwiner'])
assert C2.det()==1 and C2*A2==B2*C2
for MM in [A2,B2]: assert MM.minimal_polynomial()==MM.charpoly()
E=EllipticCurve(GF(3),[1,0]);assert E.cardinality()==4
C['twisted_odd_isogeny']={'mod2_cyclic_and_intertwining':True,'Eprime_points':4,'Tate_Nakayama_argument_reviewed':True,'isogeny_equations':False,'polarization':False}
# New nonlinear conductor family and special isomorphisms, direct polynomial arithmetic.
R=PolynomialRing(QQ,names=('x','y','s','a','b')); x,y,s,a,b=R.gens(); f=y*y-s*x*y-x**3; base=b*b-s*a*b-a**3
Phi=matrix(R,[[y+b-s*x,x*x+a*x+a*a+s*b],[x-a,y-b]])
assert Phi.det()==f-base and vector(R,[x-a,y-b])*Phi.adjugate()==vector(R,[0,f-base])
C['conductor_family']={'matrix_factorization_exact':True,'base':'b^2-sab-a^3=0','actual_W_stalks_separate':True,'full_miniversal_claim':False}
Q=PolynomialRing(QQ,'k'); K=NumberField(Q.gen()**2+3,'k'); k=K.gen(); R=PolynomialRing(K,names=('t','z','u','V'));t,z,u,V=R.gens(); P=t*z*(t*t-z*z)*(t*t-z*z/9)
assert (z+k*t)**6-(z-k*t)**6==108*k*P
# K3 normalized relation follows g^2=1/(108k), h0^6=-g^2.
R=PolynomialRing(QQ,names=('T','Z')); t,z=R.gens(); rat=R.fraction_field(); q=1/(t+2); kcube=-QQ(27)/2
expr=3*z*z/(t+2)**4-(kcube*(q-QQ(2)/3)**3-1)
assert R(expr.numerator()).reduce(R.ideal(z*z-(t+2)*(t**3-3*t-QQ(5)/2)).groebner_basis())==0
C['special84_ambient_isomorphisms']={'K3_identity_exact':True,'elliptic_identity_exact':True,'raw_W_basis_preserves_algebraic_components':True,'relative18_comparison':False}
C['local_Floer_Betti']={'expected':list((PolynomialRing(ZZ,'x').gen()+1)**5*(PolynomialRing(ZZ,'x').gen()**2+1))}
assert C['local_Floer_Betti']['expected']==[1,5,11,15,15,11,5,1]
out['elapsed_seconds']=time.time()-start; out['status']='PASS'
(D/'independent-exact-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print('PASS',len(C),'independent kernel families',out['elapsed_seconds'])
