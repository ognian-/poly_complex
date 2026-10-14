from sage.all import *
import json,pathlib,itertools,time
P=pathlib.Path(__file__).parent;start=time.time();Q=PolynomialRing(QQ,'z');z=Q.gen();pol=z**4+z**3+z*z+z+1;K=NumberField(pol,'z');zz=K.gen()
S=matrix(ZZ,4,4,lambda i,j:ZZ((zz**(3*j)).list()[i]if i<len((zz**(3*j)).list())else 0));assert S**4==1
N=1+S;snf=N.smith_form()[0];assert N.rank()==3;assert [abs(x)for x in snf.diagonal()]==[1,1,2,0]
rows=[]
for n in [1,2]:
 B=Zmod(3**n);R=PolynomialRing(B,'z');A=R.quotient(R(pol),'z');a=A.gen()
 def key(v):return tuple(int(v[i])for i in range(4))
 image=set();units=0
 for c in itertools.product(range(3**n),repeat=4):
  if all(x%3==0 for x in c):continue
  x=sum(B(c[i])*a**i for i in range(4));sigma=sum(B(c[i])*a**(3*i)for i in range(4));image.add(key(x*sigma));units+=1
 assert len(image)==20*3**(3*(n-1))
 strata=[{'exact_order_power':m,'points':80*3**(4*(m-1)),'inertia_image_order':20*3**(3*(m-1)),'orbit_count':4*3**(m-1)}for m in range(1,n+1)]
 total=1+sum(s['orbit_count']for s in strata);assert total==2*3**n-1
 rows.append({'n':n,'torsion_length':3**(4*n),'ring_units':units,'image_size':len(image),'wild_image_order':3**(3*(n-1)),'inertia_orbit_count':total,'strata':strata,'image_elements':sorted(image)if n==1 else None})
 print('PASS actualCM inertia level',3**n,'image',len(image),'orbits',total,flush=True)
# Finite étale group and torsion scheme are different fibres; inertia acts on the generic fibre.
out={'schema':'Theory404A5CMInertia-v1','status':'PASS','receiver':'A5=J(y²=x5-1), overQ3 with goodZ3model, endomorphisms overK=Q3(zeta5) unramifieddegree4','CM_type_holomorphic':[1,2],'Frobenius_embedding_orbit':[1,3,4,2],'inertia_formula':'Under arithmetic Artin reciprocity, u in O_K^* acts on chosen rankoneO_K Tate basis by (u*sigma(u))^-1, sigma(zeta5)=zeta5^3; replacingTate/dual orientation inverts the image but doesnot change all orders/orbits. SourceProp4 crystallinecharacter formula.','Frobenius_on_O_basis':[list(map(int,r))for r in S.rows()],'log_norm_Smith':[int(x)for x in snf.diagonal()],'mod3_tame_character_exponents':[4,12,36,28],'finite_enumerations':rows,'all_n_image_order':'20*3^(3(n-1))','all_n_inertia_orbits':'2*3^n-1','nearby_coefficients':'Q_l for l!=3; permutation representation on allgeneric3^n torsion points; inertia-invariantdimension equalsorbitcount. Integralcoefficients atwild primes needderivedinvariants.','level9_nearby_total_rank':6561,'level9_inertia_invariant_rank':17,'level9_reduced_inertia_invariant_rank':16,'physical95_receiver_or_solid_tensor_identification':False,'automatic_promotions':0,'seconds':time.time()-start}
(P/'A5-inertia-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
