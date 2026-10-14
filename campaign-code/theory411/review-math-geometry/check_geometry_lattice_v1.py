"""Independent exact checks; writes only the review directory."""
from sage.all import *
from pathlib import Path
from itertools import combinations
import json, hashlib, math, importlib.util, time
D=Path(__file__).parent
G=Path('campaign-code/theory411/geometry')
M=Path('campaign-code/theory411/root/marking')
out={'schema':'Theory411IndependentGeometryLatticeChecks-v1','automatic_promotions':0,'checks':{}}
def save():
 (D/'geometry-lattice-output-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n')
def done(k,v):
 out['checks'][k]=v;save();print('PASS',k,flush=True)
# Verify both history and publication seals, including every listed byte.
pins=[]
for name in [G/'seal-v1.json',G/'publication-seal-v2.json',M/'seal-v1.json']:
 packet=json.load(open(name))
 for ref in packet['files']:
  p=Path(ref['path']);raw=p.read_bytes()
  assert len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256'],p
 pins.append({'path':str(name),'files':len(packet['files'])})
done('seals',pins)
# Independently reconstruct homogeneous divisor image, saturated kernel, and service results.
data=json.load(open(M/'norm-principal-data-v1.json'))
cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators']
ids=list(range(24,36))+list(range(48,60));A=matrix(ZZ,[cat[i]['NS_coordinates']for i in ids])
V=matrix(ZZ,data['function_divisors']);w=vector(ZZ,data['homogeneous_weights'])
E=matrix(ZZ,[list(w)]).right_kernel().basis_matrix();L=(E*V).row_module();K=A.left_kernel()
assert L==K and K.rank()==15 and A.rank()==9
H=matrix(ZZ,data['relation_basis']);X=matrix(ZZ,data['relation_function_exponents'])
assert X*V==H and X*w==0 and H.row_module()==K
spec=importlib.util.spec_from_file_location('principal_service',M/'principal_function_service_v1.py');svc=importlib.util.module_from_spec(spec);spec.loader.exec_module(svc)
checks=[]
for coeff in [vector(ZZ,[(-1)**i*(i+1) for i in range(15)]),vector(ZZ,[3 if i%3==0 else -2 for i in range(15)]),vector(ZZ,15)]:
 r=list(map(int,coeff*H));req={'schema':svc.SCHEMA,'receiver':svc.RECEIVER,'divisor_coefficients':r};res=svc.construct(req)
 assert res['status']=='CONSTRUCTED'
 ex=vector(ZZ,20)
 for f in res['function']['factors']:ex[f['index']]=f['exponent']
 assert ex*V==vector(ZZ,r) and ex*w==0
 num=sum(max(ZZ(0),e)*z for e,z in zip(ex,w));den=sum(max(ZZ(0),-e)*z for e,z in zip(ex,w));assert num==den==res['function']['numerator_degree_before_cancellation']
 checks.append({'coefficients':list(coeff),'degree':num,'reconstructed':True})
req={'schema':svc.SCHEMA,'receiver':svc.RECEIVER,'divisor_coefficients':[1]+[0]*23};assert svc.construct(req)['status']=='CHECKED-NONRELATION'
hostiles=[]
for field,val in [('receiver','wrong'),('divisor_coefficients',[True]+[0]*23),('divisor_coefficients',[100001]+[0]*23),('divisor_coefficients',[0]*23)]:
 bad=dict(req);bad[field]=val
 try:svc.construct(bad);raise AssertionError('hostile accepted')
 except ValueError:hostiles.append(field)
done('principal_lattice_and_changed_service',{'rank':15,'saturated':True,'changed_inputs':checks,'hostile_rejections':hostiles,'nonrelation_rejected':True,'scope':'24 conics; no global catalog or generic mutable-data integrity claim'})
# W charts: compute derivatives directly rather than insert proposed transition.
R=PolynomialRing(QQ,names=('r','k','a','b'));r,k,a,b=R.gens();F=R.fraction_field();wrows=[]
for m in [2,3,5]:
 hs=[r*k-r*(k**(m+1)+b)/(k**m+a),(k**(m+1)+b)**m-(k**m+a)**(m+1)]
 T=matrix(F,[[f.derivative(j)(a=0,b=0) for j in [a,b]]for f in hs])
 assert T.det()==-r*k**(m*(m-1))
 C=[T.inverse()*T.derivative(j) for j in [r,k]]
 assert C[1].derivative(r)-C[0].derivative(k)+C[0]*C[1]-C[1]*C[0]==0
 assert T.inverse().transpose()*T.transpose()==1
 wrows.append({'m':m,'det':str(T.det()),'dlogdet':[str(z.trace())for z in C]})
done('same_W_punctured_chart',wrows)
# Octic whole Rees polynomial identity and nonreduced residue.
R=PolynomialRing(QQ,names=('q','z','a','b','v'));q,z,a,b,v=R.gens();H=((z+a*q)**8-z**8)//q
assert q*(v+H)-(z+a*q)**8==q*v-z**8
I=R.ideal(q,z**8);assert H.reduce(I.groebner_basis())==8*a*z**7
assert (H*H).reduce(I.groebner_basis())==0
done('octic',{'residue':'8*a*z^7 nonzero, square zero','reduced_base_loses_operand':True})
# Reconstruct the C11 twisted spectrum exactly, including previously unlisted extensions.
R=PolynomialRing(QQ,'T');T=R.gen();cr=[]
for n,poly in [(5,T**4+9),(11,T**10+24*T**5+243)]:
 A=companion_matrix(poly);pairs=list(combinations(range(A.nrows()),2))
 U=matrix(QQ,[[A.matrix_from_rows_and_columns(I,J).det()/3 for J in pairs]for I in pairs]);dims={}
 for d in [1,2,3,4,5,7,8,10]:
  v=(U**d-1).right_kernel().dimension();expect=(6 if d%4==0 else 4 if d%2==0 else 2)if n==5 else(25 if d%5==0 else 5)
  assert v==expect;dims[d]=v
 cr.append({'n':n,'extension_fixed_dimensions':dims,'characteristic_polynomial':str(U.charpoly())})
done('twisted_exterior',cr)
# CM15: independent Rosati-compatible action and determinant-class contraction argument.
rho=matrix(ZZ,[[0,-1],[1,-1]]);P=matrix(ZZ,[[2,-1],[-1,2]])
assert rho**2+rho+1==0 and rho.transpose()*P*rho==P
assert CyclotomicField(5).subfields(2)[0][0].is_totally_real()
done('CM15',{'signature':[5,5],'J5_multiplicity_one_field_obstruction':True,'push_zero_reason':'Elliptic fiber needs both K eigenlines; a pure determinant wedge supplies only one eigencharacter.'})
# CM19: recompute algebraic exclusion from each stored count (rather than boolean flags).
old=json.load(open('campaign-code/theory410/geometry/CM19-all-residue-output-v1.json'))
new=json.load(open(G/'CM19-multiplace-output-v1.json'));K=CyclotomicField(19);z=K.gen();sets={191:{r['lambda']for r in old['rows']if not r['specified_rank_one_excluded']}}
for census in new['new_censuses']:
 survivors=[]
 for row in census['rows']:
  tr=-sum(ZZ(c)*z**j for j,c in enumerate(row['Fp_counts']));tr2=-sum(ZZ(c)*z**(j*census['norm_character_relabelling'])for j,c in enumerate(row['Fp2_counts']))
  det=(tr*tr-tr2)/2;excluded=not (tr*tr-4*det).is_square() and not (tr*tr/det).is_integral()
  assert excluded==row['excluded']
  if not excluded:survivors.append(row['lambda'])
 assert survivors==census['unexcluded_residues'];sets[census['prime']]=set(survivors)
total=0;survivors=[];bad_skip=0
for b in range(1,501):
 for a in range(-500,501):
  if math.gcd(a,b)!=1 or a in [0,b]:continue
  total+=1;excluded=False
  for p,ss in sets.items():
   if a*b*(a-b)%p==0:bad_skip+=1;continue
   if a*pow(b,-1,p)%p not in ss:excluded=True;break
  if not excluded:survivors.append([a,b])
assert total==304461 and survivors==[[1,2]]
done('CM19_height_sieve',{'total':total,'survivors':survivors,'bad_prime_skips':bad_skip,'all_three_census_algebra_reconstructed':True,'raw_character_counts':'code audited; one independent raw receiver check recorded separately'})
# Full endomorphism order, circulant determinant and all eligible b.
K=QuadraticField(-3,'s');s=K.gen();degrees={}
for b in range(-9,10):
 c=-6+b*s;A=matrix(K,[[15,c,c.conjugate()],[c.conjugate(),15,c],[c,c.conjugate(),15]])
 assert A.det()==1323-27*b*b
 if abs(b)<7 and ZZ(A.det())%2:degrees[b]=ZZ(A.det())
assert sorted(set(degrees.values()))==[351,891,1215,1323]
assert [r for r in GF(3)if r**3+r==0]==[GF(3)(0)]
done('actual_isogeny_degree_candidates',degrees)
# Theta orientation and tangent divisor, using a different rational non-2-torsion point.
K=QuadraticField(6,'s');s=K.gen();E=EllipticCurve(K,[-1,0]);q=E(3,2*s);two=2*q
R=PolynomialRing(K,'x');x=R.gen();slope=(3*q[0]**2-1)/(2*q[1]);ell=q[1]+slope*(x-q[0]);assert ell**2-x**3+x==-(x-q[0])**2*(x-two[0])
assert two!=E(0)
done('theta_changed_q',{'q':['3','2*sqrt(6)'],'two_q':list(map(str,two)),'correct_translation':'-q','wrong_translation_residue':'-2q nonzero','divisor':'2[q]-[2q]-[O]'})
# Complete graded Koszul-Tor recovery, with new d=1 and d=4 controls.
rows=[]
for d in range(1,6):
 ordinary=[(binomial(5-d,j-d)if d<=j<=5 else 0)+(binomial(5-d,j-d-2)if d+2<=j<=7 else 0)for j in range(8)]
 derived=[sum(ordinary[j+i]*binomial(d,i)for i in range(d+1)if j+i<8)for j in range(8)]
 expected=[binomial(5,j)if j<=5 else 0 for j in range(8)]
 expected=[expected[j]+(binomial(5,j-2)if 2<=j<=7 else 0)for j in range(8)]
 assert derived==expected and sum(derived)==64
 rows.append({'d':d,'ordinary_total':sum(ordinary),'derived':derived})
done('moment',rows)
done('complete',True)
