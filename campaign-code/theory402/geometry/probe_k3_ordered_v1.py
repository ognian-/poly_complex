from sage.all import *
import json,pathlib,time
P=pathlib.Path(__file__).parent
src=json.load(open('campaign-code/theory401/geometry/section-short-fields-v1.json'));Qw=PolynomialRing(QQ,'w');w=Qw.gen();models=[(Qw(x['g_polynomial']),x) for x in src]
for p in prime_range(101,30000):
 if p%12!=1:continue
 try:
  F=GF(p);T=PolynomialRing(F,'w');n=sum(len(T(h).roots(multiplicities=False)) for h,_ in models)
  if n==80 and all(g**((p-1)//3)==1 for h,_ in models for g in T(h).roots(multiplicities=False)):break
 except (ZeroDivisionError,TypeError):pass
else:raise RuntimeError('no split prime in bound')
print('SPLIT PRIME',p,flush=True)
T=PolynomialRing(F,'t');t=T.gen();sections=[]
for mi,(h,m) in enumerate(models):
 for gg in sorted(PolynomialRing(F,'w')(h).roots(multiplicities=False),key=int):
  for cc in sorted((t**3-gg**2).roots(multiplicities=False),key=int):
   v={'g':gg,'c':cc}
   for k,r in m['coordinates'].items():v[k]=PolynomialRing(F,'w')(Qw(r['g_polynomial']))(gg)*cc**r['c_power']
   A=v['a']*t*t+v['b']*t+cc;B=v['d']*t**3+v['e']*t*t+v['f']*t+gg
   assert B*B-A**3==t*(t*t-1)*(t*t-4)
   sections.append({'model':mi,'g_residue':int(gg),'c_residue':int(cc),'coefficients':[int(v[k]) for k in 'abcdefg'],'A':A,'B':B})
assert len(sections)==240
# All roots specialize bijectively, so the smooth rational-surface intersection form and height pairing specialize.
def height(i,j):
 if i==j:return ZZ(2)
 s,r=sections[i],sections[j];D=s['A']-r['A'];E=s['B']-r['B'];gcdpol=gcd(D,E);inter=0 if gcdpol.is_constant() else gcdpol.degree()
 # intersection at infinity from local chart s=1/t. If both leading coefficients agree, use common vanishing order.
 if D.degree()<2 and E.degree()<3: inter+=min(2-D.degree() if D else 999,3-E.degree() if E else 999)
 return ZZ(1-inter)
G=matrix(ZZ,240,240,lambda i,j:height(i,j));assert G.rank()==8
# Select an integral basis greedily, then improve determinant until it equals1.
chosen=[]
for i in range(240):
 inds=chosen+[i]
 if G.matrix_from_rows_and_columns(inds,inds).det()!=0:chosen=inds
 if len(chosen)==8:break
while True:
 H=G.matrix_from_rows_and_columns(chosen,chosen);det=H.det();print('basis',chosen,'det',det,flush=True)
 if det==1:break
 improved=False
 for j in range(8):
  for i in range(240):
   cand=chosen[:];cand[j]=i;d=G.matrix_from_rows_and_columns(cand,cand).det()
   if 0<d<det:chosen=cand;improved=True;break
  if improved:break
 if not improved:break
H=G.matrix_from_rows_and_columns(chosen,chosen);assert H.det()==1
coords=H.inverse()*G.matrix_from_rows(chosen);assert all(x in ZZ for x in coords.list());assert coords.transpose()*H*coords==G
rows=[]
for i in chosen:
 s=sections[i];m=src[s['model']];h=Qw(m['g_polynomial']);K=NumberField(h,'g');gg=K.gen();U=PolynomialRing(K,'c');factor=(U.gen()**3-gg**2).factor();degs=[int(q.degree()) for q,n in factor]
 selected_factors=[]
 for q,nn in factor:
  qq=PolynomialRing(F,'c')([sum(F(a)*F(s['g_residue'])**j for j,a in enumerate(K(co).list())) for co in q.list()])
  if qq(F(s['c_residue']))==0:selected_factors.append(q)
 assert len(selected_factors)==1
 cq=selected_factors[0]
 aa=Qw(m['coordinates']['a']['g_polynomial']);bb=Qw(m['coordinates']['b']['g_polynomial']);dd=Qw(m['coordinates']['d']['g_polynomial']);ee=Qw(m['coordinates']['e']['g_polynomial']);ff=Qw(m['coordinates']['f']['g_polynomial'])
 rows.append({k:v for k,v in s.items() if k not in ['A','B']}|{'g_minpoly':str(h),'c_polynomial_over_Qg':'c^3-g^2','c_factor_degrees':degs,'selected_c_factor':str(cq),'section_field_degree':int(h.degree())*int(cq.degree()),'minimality':'g has irreducible polynomial overQ; c over Q(g) degrees certified by exact factorization; full section field equals Q(g,c) since these are coefficient entries.'})
 print('FIELD',i,degs,flush=True)
out={'schema':'Theory402K3OrderedSections-v1','split_prime':int(p),'all_geometric_roots':240,'ordered_section_indices':chosen,'ordered_sections':rows,'Gram':[[int(x) for x in r]for r in H.rows()],'Gram_det':int(H.det()),'all_root_coordinates':[[int(x)for x in r]for r in coords.transpose().rows()],'rational_K3_Gram':[[-2*int(x)for x in r]for r in H.rows()],'integer_undivided_K3_Gram':[[-72*int(x)for x in r]for r in H.rows()],'field_specification':'For each ordered row, take algebraic roots g,c with listed residues at the chosen good prime under one fixed embedding Qbar into Qpbar; the finite etale root scheme has unique Hensel lifts. The coordinate polynomials are inherited exact completed input.','guards':['Pairing derived using good-reduction specialization of the rational elliptic surface with six distinct typeII fibres; p>3 and p avoids discriminant and denominators.','Fields refer to each section, not their full compositum minimal field.','No ordered Pham period matrix or primitive K3 division by6 supplied.'],'automatic_promotions':0};(P/'k3-ordered-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
