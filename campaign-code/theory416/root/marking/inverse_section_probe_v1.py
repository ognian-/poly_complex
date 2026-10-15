"""Prospective internal exact inverse section for a missing catalog relation."""
from sage.all import *
from sage.rings.qqbar import number_field_elements_from_algebraics
from pathlib import Path
from hashlib import sha256
import json,time
D=Path(__file__).parent
catp='campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json';sp='campaign-code/theory415/root/marking/catalog-section-expansion-output-v1.json'
cat=json.load(open(catp));old=json.load(open(sp));cs=cat['generators'];A=matrix(ZZ,old['NS_class_matrix']);G=matrix(ZZ,cat['primitive_NS_Gram']);sh=json.load(open('campaign-code/theory413/root/marking/opposite-tau-sheets-output-v2.json'));h=vector(ZZ,sh['hyperplane_NS_coordinates'])
v=vector(ZZ,192);v[0]=v[41]=1;v[35]=v[45]=-1
assert v*A==0 and v not in matrix(ZZ,old['relation_basis']).row_module()
opp=lambda i:next(j for j in range(96) if A[j]==2*h-A[i])
inds=[0,41,opp(35),opp(45)];print('effective support',inds,flush=True)
assert sum((A[i] for i in inds),vector(ZZ,18))==4*h
R=PolynomialRing(QQbar,['t','u','z','V']);t,u,z,V=R.gens();ii=QQbar(I);zz=QQbar.zeta(3);rt2=QQbar(2).sqrt()
Q=PolynomialRing(QQ,'w');w=Q.gen();p=Q(sage_eval(cs[0]['coefficient_field']['g_polynomial'],locals={'w':w}));roots=p.roots(QQbar,multiplicities=False);roots.sort(key=lambda a:(a.real(),a.imag()))
rows=[];equations=[]
for i in inds+[35,45]:
 f=cs[i]['coefficient_field'];g=roots[f['g_root_index']];c=-sage_eval(f['c_equation'],locals={'g':g,'c':QQbar(0)})
 env={'g':g,'c':c,'ii':ii,'zz3':zz,'rt2':rt2,'t':t,'u':u,'z':z,'V':V}
 q=R(sage_eval(cs[i]['ideal_generators'][0],locals=env));b=R(sage_eval(cs[i]['ideal_generators'][1],locals=env));assert q.monomial_coefficient(u*u)==1 and b.monomial_coefficient(V)==1
 equations.append((i,q,b));print('equations',i,flush=True)
# Convert the finite coefficient set to an explicit embedded number field.
coefs=[]
for i,q,b in equations:coefs.extend(q.coefficients()+b.coefficients())
K,vals,emb=number_field_elements_from_algebraics(coefs,minimal=True)
print('coefficient field degree',K.degree(),flush=True)
S=PolynomialRing(K,['t','u','z','V'],order='degrevlex');tt,uu,zzv,VV=S.gens();it=iter(vals)
converted=[]
for i,q,b in equations:
 polys=[]
 for f in [q,b]:polys.append(S({e:next(it) for e in f.exponents()}))
 converted.append((i,*polys))
mons=[tt**a*uu**b*zzv**(4-a-b) for a in range(5) for b in range(5-a)]+[VV*tt,VV*uu,VV*zzv]
assert len(mons)==18
for i,q,b in converted[:4]:
 B=VV-b;Q0=uu*uu-q
 remainders=[]
 for m in mons:
  f=m(VV=B);nf=S(0)
  for e,coef in f.dict().items():
   a,n,c,d=e;assert d==0
   nf+=coef*tt**a*zzv**c*uu**(n%2)*Q0**(n//2)
  remainders.append(nf)
 exps=sorted(set(e for f in remainders for e in f.exponents()))
 rows.extend([[f.monomial_coefficient(S.monomial(*e)) for f in remainders] for e in exps]);print('constraints',i,len(exps),flush=True)
M=matrix(K,rows);ker=M.right_kernel();print('matrix',M.dimensions(),'rank',M.rank(),'kernel',ker.dimension(),flush=True)
assert ker.dimension()==1
co=ker.basis()[0];F=sum((a*m for a,m in zip(co,mons)),S(0));print('section found',flush=True)
# Independent ideal membership on each actual prime curve, plus ample degree.
checks=[]
for i,q,b in converted[:4]:
 J=S.ideal([q,b]);red=J.reduce(F);assert red==0;checks.append({'catalog_index':i,'remainder':str(red),'H_degree':int(A[i]*G*h)})
assert F!=0 and sum(z['H_degree'] for z in checks)==8 and len(set(inds))==4
H=converted[4][1]*converted[5][1]
assert H!=0

def pin(p):
 b=Path(p).read_bytes();return {'path':str(p),'bytes':len(b),'sha256':sha256(b).hexdigest()}
o={'schema':'Theory416InverseQuarticSectionProbe-v1','status':'PASS','automatic_promotions':0,'inputs':[pin(catp),pin(sp),pin(__file__)],'first_origin':'Internal prospective inverse-section construction; no external-source credit.','catalog_relation':list(map(int,v)),'effective_section_support':inds,'coefficient_field':{'polynomial':str(K.polynomial()),'generator_embedding':str(emb(K.gen())),'degree':int(K.degree())},'matrix_dimensions':list(M.dimensions()),'rank':int(M.rank()),'kernel_dimension':int(ker.dimension()),'numerator':str(F),'denominator':str(H),'monomials':list(map(str,mons)),'coefficient_vector':list(map(str,co)),'ideal_checks':checks,'divisor_proof':'F is a nonzero weighted-degree4 section, contains four distinct previously proved prime conics whose ample degrees sum8=(4H).H; hence multiplicity1 and exhaustive divisor including infinity. The denominator q35*q45 has the previously proved two pairs; subtraction gives the declared missing relation.','guards':['Actual retained algebraic embedding; no smaller field descent asserted.','No full catalog reconstruction claimed from this one relation.','Original312 products and marks remain separate.']}
(D/'inverse-section-probe-v1.json').write_text(json.dumps(o,indent=2)+'\n')
