from sage.all import *
from pathlib import Path
import json,time
D=Path('campaign-code/theory434/geometry');start=time.time();cat=json.load(open('campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json'))['generators'];fld=cat[116]['coefficient_field'];P=PolynomialRing(QQ,'x');K=NumberField(P(fld['absolute_polynomial']),'k');k=K.gen();z12=sage_eval(fld['z12_in_k'],locals={'k':k});gg=sage_eval(fld['g_in_k'],locals={'k':k});U=PolynomialRing(K,'c');cc=U.gen();ce=sage_eval(cat[0]['coefficient_field']['c_equation'],locals={'g':gg,'c':cc});cv=-ce[0]/ce[1]
RR=PolynomialRing(K,'r');rt=RR.gen();rrpoly=rt**3-gg**2;assert rrpoly.is_irreducible();KK=K.extension(rrpoly,'r');rr=KK.gen();K=KK;gg=K(gg);z12=K(z12);k=K(k);cv=K(cv)
S=PolynomialRing(K,names=('u','t','z'),order='lex');u,t,z=S.gens();W=PolynomialRing(S,'V');V=W.gen();loc=dict(u=u,t=t,z=z,V=V,k=k,g=gg,c=cv,ii=z12**3,i=z12**3,zz3=z12**4,zeta3=z12**4);curves={}
for j in [91,147,25]:
 loc['c']=rr if cat[j]['coefficient_field'].get('c_equation')=='c³-g²' else cv
 eq=[W(sage_eval(e,locals=loc))for e in cat[j]['ideal_generators']];q=S(eq[0]);b=-S(eq[1][0])/K(eq[1][1]);curves[j]=(q,S(b));assert q.degree()==2
print('curves loaded',time.time()-start,flush=True)
mons=list(S.monomials_of_degree(4));cub=list(S.monomials_of_degree(3));quad=list(S.monomials_of_degree(2));lin=[u,t,z];forms=[W(m)for m in mons]+[V*m for m in lin];m4=list(S.monomials_of_degree(4));blocks=[]
for j in [91,147]:
 q,b=curves[j];rems=[S(f(-b)).reduce([q])for f in forms];blocks.append(matrix(K,[[f.monomial_coefficient(m)for f in rems]for m in m4]))
M=block_matrix([[blocks[0]],[blocks[1]]]);N=M.right_kernel_matrix();print('pencil kernel',N.nrows(),time.time()-start,flush=True);assert N.nrows()==2
pencil=[sum((N[j,i]*forms[i]for i in range(len(forms))),W(0))for j in range(2)]
qC,bC=curves[25];rest=[S(f(bC)).reduce([qC])for f in pencil];R=matrix(K,[[f.monomial_coefficient(m)for f in rest]for m in m4]);ker=R.right_kernel_matrix();assert ker.nrows()==1;row=ker[0];member=row[0]*pencil[0]+row[1]*pencil[1];L=S(member[1]);f=S(member[0]);assert L;H=t*z*(t*t-z*z)*(t*t-4*z*z)-u**6
res=f*f-L*L*H;q0,b0=curves[91];q3,b3=curves[147];qD,rem=res.quo_rem(q0*q3*qC);assert rem==0 and qD.degree()==2;qD=qD/qD.leading_coefficient();qD=S(qD);print('partner quadratic recovered',time.time()-start,flush=True)
# Find an ambient cubic lifting the graph section on the new conic.
cols=[m*L for m in cub]+[-m*qD for m in quad];MM=matrix(K,[[a.monomial_coefficient(m)for a in cols]for m in m4]);rhs=vector(K,[-f.monomial_coefficient(m)for m in m4]);sol=MM.solve_right(rhs);bD=sum((sol[i]*cub[i]for i in range(len(cub))),S(0));assert (bD*L+f).reduce([qD])==0;assert (bD*bD-H).reduce([qD])==0
Aq=matrix(K,3,3,lambda i,j:qD.derivative(S.gen(i)).derivative(S.gen(j))/2);assert Aq.det();print('graph and smoothconic verified',time.time()-start,flush=True)
# Exact scheme contact on z=1, plus explicit exclusion of infinity.
T=PolynomialRing(K,names=('u','t'),order='degrevlex');uu,tt=T.gens();toaff=S.hom([uu,tt,T(1)],T);I=T.ideal([toaff(qC),toaff(qD),toaff(bC-bD)]);GB=I.groebner_basis();dim=I.vector_space_dimension();Jac=matrix(T,[[p.derivative(v)for v in T.gens()]for p in I.gens()]);JJ=I+T.ideal(Jac.minors(2));etale=JJ==T.ideal(1)
# Homogeneous infinity equations inP1; test both projective charts.
Z=PolynomialRing(K,'w');ww=Z.gen();inf=[]
for vals in [[ww,Z(1),Z(0)],[Z(1),ww,Z(0)]]:
 hh=S.hom(vals,Z);ig=Z.ideal([hh(qC),hh(qD),hh(bC-bD)]);inf.append(ig==Z.ideal(1))
assert all(inf)and dim==2
out=dict(schema='Theory434MissingConic4Explicit-v1',status='PASS-EXPLICIT-PARTNER-AND-CONTACT',coefficient_field=dict(fld,extension='r^3-g(k)^2',relative_degree=3,embedding_r='uniquerealroot overretainedrealg'),known_fiber='C91+C147',pencil_degree4_sections=list(map(str,pencil)),member_coefficients=list(map(str,row)),member=str(member),partner_quadratic=str(qD),partner_cubic_graph=str(bD),partner_ideal=[str(qD),'V-('+str(bD)+')'],surface_identity_remainder_zero=True,residual_factorization='f4²-L1²*(tz(t²-z²)(t²-4z²)-u6)=scalar*q0*q3*q116*qpartner',smooth_conic_determinant=str(Aq.det()),contact_affine_GB=list(map(str,GB)),contact_length=int(dim),contact_reduced=bool(etale),no_contact_at_infinity=inf,fiber_type='I2'if etale else'III-or-refine',multiplicities=[1,1],NS_mark='C91+C147-C25 equals exact historicalmissing132index4; residualdivisor inactualpencil' ,field_degree_upper_bound=192,minimal_field_proved=False,remaining='Minimalfield, other119historicalmissingconic equations, fullJacobian/singularfibers oforiginalpencil andoriginalmarkings.',automatic_promotions=0,root_adjudicated=False,seconds=time.time()-start)
(D/'missing-conic4-explicit-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS conic partner',out['fiber_type'],time.time()-start,flush=True)
