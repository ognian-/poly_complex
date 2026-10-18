from sage.all import *
from pathlib import Path
import json,time
D=Path(__file__).resolve().parent;ROOT=D.parents[2];G=D.parent/'geometry';O=D.parent/'root';start=time.time();out={}
def read(p):return json.loads(p.read_text())
def save():
 (D/'independent-geometry-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print(list(out),time.time()-start,flush=True)
# Reconstruct the diagonal orbit ideal from the printed saturated surface generators.
oct=read(O/'octic-diagonal-base-output-v1.json');K=CyclotomicField(8);R=PolynomialRing(K,6,'x');xs=R.gens();loc={str(x):x for x in xs};loc['zeta8']=K.gen()
surface=[R(sage_eval(s,locals=loc))for s in oct['surface_generators']];pieces=[]
for f in surface:
 groups={}
 for ex,a in f.dict().items():
  key=tuple(int(v)%8 for v in ex);groups[key]=groups.get(key,R(0))+a*R.monomial(*ex)
 pieces.extend(groups.values())
J=R.ideal(pieces).saturation(R.ideal(xs))[0];printed=R.ideal([R(sage_eval(s,locals=loc))for s in oct['universal_base_generators']]);assert J==printed
assert str(J.hilbert_polynomial())=='112*t + 592'
for van,eq in [([0,3,4],xs[1]**8-xs[2]**8-xs[5]**8),([1,3,4],xs[0]**8-xs[2]**8-xs[5]**8),([0,1,2,5],xs[3]**8+xs[4]**8)]:
 S=R.ideal([xs[j]for j in van]+[eq]);assert all(S.reduce(f)==0 for f in J.gens())
P=PolynomialRing(QQ,names=('t','a','b'));t,a,b=P.gens()
# Quartic discriminant independent of sqrt2: general biquadratic discriminant.
Q=PolynomialRing(QQ,names=('t','c'));tt,c=Q.gens();assert (tt**4-c*tt**2+1).discriminant(tt)==16*(c*c-4)**2
assert P.ideal(a**8-b**8-1).reduce(16*(2*a**8-4)**2)==64*(b**8-1)**2
out['octic']=dict(character_parts=len(pieces),ideal_equality=True,projective_hilbert_polynomial=str(J.hilbert_polynomial()),reduced_components_substitute_to_zero=True,generic_branches=4,scheme_degree=112,reduced_curve_degree=16,primitive_nonzero_claim=False);save()
# Independently recompute the finite-place theta section values, using regular
# multiplication matrices for trace, not the author's companion power traces.
data=read(G/'theta-trace-basis-output-v1.json');old=read(ROOT/'campaign-code/theory432/geometry/theta-algebraic-h2-output-v1.json')
P=PolynomialRing(QQ,'y');poly=P(old['coefficient_field']);NF=NumberField(poly,'a');an=NF.gen();NR=PolynomialRing(NF,'x');xx=NR.gen();NQ=NR.fraction_field();floc={'a':an,'x':xx,'y':NF(1)}
kk=GF(data['prime']);aa=kk(data['field_root']);assert poly.change_ring(kk)(aa)==0 and poly.derivative().change_ring(kk)(aa)!=0
R=PolynomialRing(kk,'x');x=R.gen();F=R.fraction_field()
def red(c):return sum((kk(QQ(q))*aa**j for j,q in enumerate(NF(c).list())),kk(0))
def parse(s):return sage_eval(s,locals=floc)
def rf(s):
 r=NQ(parse(s));return F(R([red(a)for a in r.numerator().list()]))/R([red(a)for a in r.denominator().list()])
px,nx,py=[rf(old[n])for n in ['psi_x','nu_x','psi_y']];a4,a6=[red(parse(s))for s in old['F_coefficients'][3:]];ga4,ga6=[red(parse(s))for s in old['Gprime_coefficients'][3:]]
qp=R([red(parse(s))for s in old['kernel_psi_polynomial']]);qn=R([red(parse(s))for s in old['kernel_nu_polynomial']]);cp=kk(px.derivative()/py);assert cp**2==-144
E=EllipticCurve(kk,[a4,a6]);psi8=E.division_polynomial(8,two_torsion_multiplicity=0)
def rat(f,t):return f.numerator()(t)/f.denominator()(t)
def double(P):
 x,y=P;s=(3*x*x+a4)/(2*y);z=s*s-2*x;return z,s*(x-z)-y
def tangent(P,Q):
 x,y=P;z,w=Q;return w-y-(3*x*x+a4)/(2*y)*(z-x)
selected=[]
for ri in data['minor_rows']:
 ev=data['evaluations'][ri];X,Y,Z,W=[kk(ev[n])for n in ['X','Y','Z','W']];f=(nx.numerator()-X*nx.denominator()).monic();assert f.is_squarefree()
 B=R.quotient(f,'t');t=B.gen();uy=9*Y/rat(nx.derivative(),t);assert uy**2==t**3+ga4*t+ga6
 P=(rat(px,t),uy*rat(py,t));s=(W-P[1])/(Z-P[0]);vx=s*s-P[0]-Z;vy=s*(P[0]-vx)-P[1];V=(vx,vy);P2=double(P);P4=double(P2)
 miller=tangent(P,V)**4*tangent(P2,V)**2*tangent(P4,V)/((vx-P2[0])**4*(vx-P4[0])**2)
 rigid=psi8(P[0])*2*P[1]*miller*(-cp*uy*qp(t))**72/(9*qn(t))**63
 def trace(v):return sum((v*t**j).lift()[j]for j in range(9))/9
 vals=[trace(vx**k/rigid)for k in range(5)]+[trace(vx**k*vy/rigid)for k in range(4)]
 assert list(map(int,vals))==data['evaluation_matrix'][ri][:9];selected.append(vals)
assert matrix(kk,selected).det()==302
out['theta']=dict(independently_recomputed_section_values=81,minor=302,prime=1201,field_root=1127,trace_method='diagonal of multiplication by quotient element',lift_guard='Simple number-field root, smooth target curves, etale degree9 fiber and all denominators units. Inherited global sections and h0=9 required.');save()
# Degree2 Grassmannian chart, all denominators and exact original row identity.
d=read(G/'cubic-regular-chart-output-v1.json');A=PolynomialRing(QQ,8,'a');AK=A.fraction_field();loc={str(a):a for a in A.gens()};N=matrix(AK,[[AK(sage_eval(s,locals=loc))for s in r]for r in d['basis_matrix']]);p=[QQ(x)for x in d['basepoint']]
assert all(c.denominator()(*p)!=0 for c in N.list());assert N.matrix_from_columns(d['pivot_columns'])==identity_matrix(AK,4)
den=A(sage_eval(d['common_denominator'],locals=loc));assert den(*p)==QQ(1)/3
old=read(ROOT/'campaign-code/theory421/geometry/cubic-coordinates-output-v1.json');S=PolynomialRing(AK,6,'x');mons=list(S.monomials_of_degree(2));eq=[S(s)for s in old['equations']];M=matrix(AK,[[f.monomial_coefficient(m)for m in mons]for f in eq]);assert M.matrix_from_columns(d['pivot_columns'])*N==M
out['cubic']=dict(all84_normalized_entries_regular=True,exact_original_rowspace_identity=True,pivot_columns=d['pivot_columns'],Delta_at_base='1/3',claim='Entire8parameter degree2rowspace chart; every arc/jet follows by regularity; fullidealflatness unproved');save()
# Actual conic graph and full pencil, checked from literal output coefficients.
d=read(G/'conic-explicit-partner-output-v1.json');cat=read(ROOT/'campaign-code/theory409/root/marking/integral-cycle-catalog-v1.json')['generators'];fld=d['coefficient_field'];P=PolynomialRing(QQ,'x');K=NumberField(P(fld['absolute_polynomial']),'k');k=K.gen();z12=sage_eval(fld['z12_in_k'],locals={'k':k});gg=sage_eval(fld['g_in_k'],locals={'k':k});CP=PolynomialRing(K,'c');ce=sage_eval(cat[0]['coefficient_field']['c_equation'],locals={'g':gg,'c':CP.gen()});cv=-ce[0]/ce[1]
S=PolynomialRing(K,names=('u','t','z'));u,t,z=S.gens();W=PolynomialRing(S,'V');V=W.gen();loc=dict(u=u,t=t,z=z,V=V,k=k,g=gg,c=cv,ii=z12**3,i=z12**3,zz3=z12**4,zeta3=z12**4)
q=S(sage_eval(d['partner_quadratic'],locals=loc));b=S(sage_eval(d['partner_cubic_graph'],locals=loc));H=t*z*(t*t-z*z)*(t*t-4*z*z)-u**6
assert S.ideal(q).reduce(b*b-H)==0
assert matrix(K,3,3,lambda i,j:q.derivative(S.gen(i)).derivative(S.gen(j))/2).det()!=0
eq=[W(sage_eval(s,locals=loc))for s in cat[116]['ideal_generators']];qc=S(eq[0]);bc=-S(eq[1][0])/K(eq[1][1]);T=PolynomialRing(K,names=('u','t'));uu,tt=T.gens();aff=S.hom([uu,tt,T(1)],T);I=T.ideal([aff(q),aff(qc),aff(b-bc)]);assert I.vector_space_dimension()==2
assert I+T.ideal(matrix(T,[[f.derivative(x)for x in T.gens()]for f in I.gens()]).minors(2))==T.ideal(1)
Z=PolynomialRing(K,'w');w=Z.gen()
for vals in [[w,Z(1),Z(0)],[Z(1),w,Z(0)]]:
 ev=S.hom(vals,Z);assert Z.ideal([ev(q),ev(qc),ev(b-bc)])==Z.ideal(1)
pen=[W(sage_eval(s,locals=loc))for s in d['pencil_degree4_sections']];rel=read(G/'conic-relative-pencil-output-v1.json');qq=[S(sage_eval(s,locals=loc))for s in rel['quartic_coefficients_lambda0_1_2']];q0,q3=[S(sage_eval(cat[j]['ideal_generators'][0],locals=loc))for j in [0,3]];f0,f1,L0,L1=map(S,[pen[0][0],pen[1][0],pen[0][1],pen[1][1]])
assert [f0*f0-L0*L0*H,-2*f0*f1+2*L0*L1*H,f1*f1-L1*L1*H]==[q0*q3*x for x in qq]
out['conic']=dict(exact_graph_identity=True,smooth=True,contact_length=2,contact_reduced=True,infinity_contact=False,relative_pencil_exact_all_three_coefficients=True,field_degree=64,old_missing_count=120);save()
out['elapsed_seconds']=time.time()-start;out['automatic_promotions']=0;save()
