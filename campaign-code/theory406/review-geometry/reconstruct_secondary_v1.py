from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent;P=D.parent/'geometry';root=D.parents[2];start=time.time();out={'schema':'Theory406IndependentSecondaryGeometry-v1','automatic_promotions':0}
# Verify the exact written Nullstellensatz witnesses, without replaying Groebner search.
data=json.loads((P/'cubic-newplane-output-v1.json').read_text());R=PolynomialRing(QQ,6,'x');F=R(json.loads((root/'theory329-scroll-receiver.json').read_text())['integral_cubic']);A=PolynomialRing(QQ,6,'a');T=PolynomialRing(A,3,'s');rows=[]
for row in data['rows']:
 coords=list(map(T,row['coordinates']));assert coords[4]==0
 p=F(*coords);eqs=list(map(A,row['coefficient_equations']));assert eqs==p.coefficients()
 cert=list(map(A,row['unit_certificate']));assert len(cert)==len(eqs);assert sum(f*g for f,g in zip(cert,eqs))==1
 rows.append({'pivot':row['pivot'],'certificate_identity_verified':True,'coefficient_identity_verified':True})
 print('cubic certificate',row['pivot'],flush=True)
assert len(rows)==10
out['cubic10_certificates']=rows
# Independent CM19 trace construction using a multiplicative character table, with both embeddings.
E=CyclotomicField(19);zz=E.gen();Fp=GF(191);donors=[a for a in Fp if a*a-a-1==0];cts={int(a):[] for a in donors}
for degree in [1,2]:
 field=GF(191**degree,'cm19b');gen=field.multiplicative_generator();n=int(field.cardinality()-1)
 values={gen**((n//19)*j):j for j in range(19)}
 for donor in donors:
  counts=[0]*19
  for t in field:
   value=t*(1-t)**18*(1-field(donor)*t)
   if value:counts[values[value**(n//19)]]+=1
  assert sum(counts)==field.cardinality()-3
  cts[int(donor)].append(counts)
F2=GF(191**2,'cm19b');rel=int(discrete_log(Fp(F2.multiplicative_generator()**192),Fp.multiplicative_generator()))%19
cmrows=[]
for donor in donors:
 counts=cts[int(donor)];trace=-sum(counts[0][j]*zz**j for j in range(19));trace2=-sum(counts[1][j]*zz**(j*rel)for j in range(19));det=(trace*trace-trace2)/2;disc=trace*trace-4*det
 assert det==191 and not disc.is_square()and not (trace*trace/det).is_integral()
 cmrows.append({'donor':int(donor),'determinant':str(det),'nonsquare_discriminant':True,'trace_squared_over_determinant_denominator':int((trace*trace/det).denominator())})
out['CM19_changed_donor']=cmrows
out['CM15']=[{'m':m,'rank':m**14,'c5_theta5':str(binomial(m**14,5)/ZZ(m)**10),'qualification':'The twelve zero cups use the inherited exceptional-annihilates-divisor-algebra theorem. The author script inserts twelve zeros; it does not separately execute twelve cup products.'}for m in [2,3]]
# Exact finite modular kernel groups through independent integral Smith normal form.
old=json.loads((root/'campaign-code/theory405/geometry/CM11-AJ-output-v1.json').read_text());fixed=[]
for row in old['rows']:
 modulus=row['modulus'];Frob=matrix(ZZ,row['Frobenius_matrix'])
 for exponent in [1,5]:
  m=Frob**exponent-identity_matrix(ZZ,10);smith=m.smith_form()[0];inv=[int(gcd(smith[i,i],modulus))for i in range(10)if gcd(smith[i,i],modulus)>1]
  assert inv==([2]*2 if exponent==1 else[2]*10)
  fixed.append({'modulus':modulus,'power':exponent,'invariants':inv})
out['CM11_fixed_groups']=fixed
out['CM11_descent']={'signed_cycle':[1,3,2,5,4],'restriction_corestriction':'res(D0)=D and 4D=0 imply20D0=0; T=5D0 has4T=0 andres(T)=D.','dividing_by5_integrally':False,'Bloch_value_computed':False}
out['seconds']=time.time()-start
(D/'independent-secondary-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS secondary exact kernels',flush=True)
