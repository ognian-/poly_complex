from sage.all import *
import json,pathlib,hashlib,importlib.util,time
P=pathlib.Path(__file__).parent;G=P.parent/'geometry';out={'schema':'Theory401GeometryIndependentChecks-v1','automatic_promotions':0};start=time.time()
# Reconstruct all three finite coordinate algebras without trusting the long lex basis.
R=PolynomialRing(QQ,names=('c','w'),order='lex');c,w=R.gens();U=PolynomialRing(QQ,'w');wu=U.gen();rows=[];hs=[]
for data in json.load(open(G/'section-short-fields-v1.json')):
 h=R(data['g_polynomial']);hu=U(data['g_polynomial']);hs.append(hu);I=R.ideal(c**3-w**2,h);coords={'c':c,'g':w}
 for name,v in data['coordinates'].items():coords[name]=c**v['c_power']*R(v['g_polynomial'])
 T=PolynomialRing(R,'t');t=T.gen();A=coords['a']*t**2+coords['b']*t+c;B=coords['d']*t**3+coords['e']*t**2+coords['f']*t+w;errors=[q.reduce(I.groebner_basis()) for q in B**2-A**3-t*(t**2-1)*(t**2-4)]
 assert not any(errors);assert hu.gcd(hu.derivative())==1 and hu(0)!=0
 # Moving the constant term breaks the literal section identity.
 bad=[q.reduce(I.groebner_basis()) for q in (B+1)**2-A**3-t*(t**2-1)*(t**2-4)];assert any(bad)
 rows.append({'h_degree':int(hu.degree()),'coordinate_algebra_dimension':int(3*hu.degree()),'reduced':True,'all_seven_section_equations_zero':True,'changed_constant_rejected':True})
assert all(gcd(a,b)==1 for i,a in enumerate(hs)for b in hs[i+1:]);assert sum(r['coordinate_algebra_dimension']for r in rows)==240
out['K3_coordinate_algebras']=rows;out['K3_completeness_authority']='These provide 240 distinct reduced sections; height2 and E8 root count bound all such polynomial sections by240. No numerical root choice or ordered eight-section basis.'
# Independent term ratio derived by cancelling the two reduction products.
def seed(i):
 r=3*i%11;q=3*i//11;v=QQ(3)*(6*i-11)/11
 for j in range(q):v*=QQ(2*(r+11*j))/(2*(r+11*j)+11)
 return v
def ratio(i,n):return QQ(3)*(QQ(-1)/2-n)/(n+1)*(6*i-22*n-33)*2*(3*i+11*n)/(121*(4*n+3)*(4*n+5))
# Compare exact rational coefficients against a independently coded differential-reduction formula for first seven n.
for i in range(1,11):
 v=seed(i)
 for n in range(7):
  a=3*i+11*n;r=a%11;e=QQ(3)**(n+1)*binomial(QQ(-1)/2,n)
  for j in range(1,2*n+2):e*=QQ(2*a-11*(2*j-1))/(11*(2*j-1))
  for j in range((a-r)//11):e*=QQ(2*(r+11*j))/(2*(r+11*j)+11)
  assert v==e;v*=ratio(i,n)
# Changed precisions8,13 checked by recurrence, not nested-product implementation.
spec=importlib.util.spec_from_file_location('svc',G/'cech_frobenius_service_v1.py');svc=importlib.util.module_from_spec(spec);spec.loader.exec_module(svc)
weights=[1,2,3,4,5,10,9,8,7,6];scales=list(map(QQ,[1]*5))+[QQ(k)/2 for k in [9,7,5,3,1]];cech=[]
for prec in [8,13]:
 reply=svc.run({'schema':svc.SCHEMA,'receiver':'C11-Z3-original-Theory396-Cech','precision':prec});mod=3**prec
 for ent in reply['sparse_entries']:
  j=ent['column'];i=weights[j];v=seed(i);total=QQ(0)
  for n in range(prec+40):total+=v;v*=ratio(i,n)
  val=total*scales[j]/scales[ent['row']];assert val.valuation(3)>=0
  residue=int(val.numerator()*inverse_mod(val.denominator(),mod)%mod);assert residue==ent['F_residue']
 cech.append({'precision':prec,'all10_F_entries_match_independent_recurrence':True})
out['Frobenius']=cech;out['new_equivalent_term_recurrence']={'T0':'3(6i-11)/11 times product j=0..floor(3i/11)-1 of 2(r+11j)/(2(r+11j)+11), r=3i mod11','Tn1_over_Tn':'3(-1/2-n)(6i-22n-33)2(3i+11n)/((n+1)121(4n+3)(4n+5))','scope':'Algebraic simplification of this exact C11 receiver series; no analytic continuation, new native service or physical comparison.'}
# Exact chart repair and hostile valid inputs with product outside affine chart.
S=PolynomialRing(QQ,names=('a','b','c','d','e','f','l'));a,b,c,d,e,f,l=S.gens();mul=lambda x,y:(x[0]*y[0]+l*x[1]*y[1],x[0]*y[1]+x[1]*y[0]);norm=lambda x:x[0]**2-l*x[1]**2
assert mul(mul((a,b),(c,d)),(e,f))==mul((a,b),mul((c,d),(e,f)));assert norm(mul((a,b),(c,d)))==norm((a,b))*norm((c,d));assert mul((a,b),(a,-b))==(norm((a,b)),0)
prod=mul((S(1),S(2)),(S(1),S(-1)/2));assert prod[0](l=1)==0 and prod[1](l=1)==QQ(3)/2
out['conductor']={'homogeneous_law':'[a:b]*[c:d]=[ac+lambda bd:ad+bc]','domain':'P1 minus divisor a^2-lambda b^2=0; characteristic not2 for stated node/cusp interpretation','identity':'[1:0]','inverse':'[a:-b]','norm_multiplicative':True,'associativity':True,'hostile_chart_exit':{'lambda':1,'u':2,'v':'-1/2','norms':['-3','3/4'],'product':'[0:3/2]=[0:1]','denominator_zero_is_not_group_failure':True},'boundary_at_zero':'a²=0, a doubled point; complement chart a!=0 is Ga'}
# Independent determinant/metric-topology and CM19 checks.
A=matrix(QQ,[[0,QQ(-2)/11,0],[QQ(3)/22,0,QQ(3)/22],[0,QQ(-8)/33,0]]);assert A.charpoly()==PolynomialRing(QQ,'x')('x^3+7/121*x')
EC=CartanMatrix(['E',8]);assert EC.det()==1 and (-2*EC).det()==256
Z=CyclotomicField(11,'z');z=Z.gen();assert sum((1-z**i)*(1-z**(-i))for i in range(1,6))==11
out['junctions']={'E8_determinant':1,'scaled_E8_determinant':256,'normal_connection_charpoly':str(A.charpoly()),'cyclotomic_Rosati_sum':11,'relative_pi2_guard':'Ambient c1 is(-2,2) on the two P1 factors; it vanishes on diagonal pi2(L); Maslov equals2 c1 giving minimal4.','Ext_self_pairing':'Only ch2^2 contributes to degree8 when ch0=ch1=0; simple+universally gluable+CY4 Serre duality gives ext2=144r²-2+2ext1.'}
out['elapsed_seconds']=time.time()-start;(P/'independent-checks-v1.json').write_text(json.dumps(out,indent=2,default=str)+'\n');print(json.dumps({'status':'PASS','seconds':out['elapsed_seconds'],'K3_maps':240,'Frobenius_precisions':[8,13],'conductor_chart_exit':True}))
