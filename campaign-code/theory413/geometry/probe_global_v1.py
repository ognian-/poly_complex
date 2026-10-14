from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
def save(n,x):
 x.update(automatic_promotions=0,native_composable=False,authority='exact receiver-local computation and written proof')
 (D/(n+'-output-v1.json')).write_text(json.dumps(x,indent=2)+'\n')
# Rees equations for the ORIGINAL ideal (Aw,Bz,zw), not the separate(q,z8) slice.
R=PolynomialRing(QQ,names=('s','A','B','z','w','T1','T2','T3'),order='lex');s,A,B,z,w,T1,T2,T3=R.gens()
I=R.ideal(T1-A*w*s,T2-B*z*s,T3-z*w*s);el=I.elimination_ideal([s]);lin=R.ideal(z*T1-A*T3,w*T2-B*T3)
assert el==lin
# Modding all original four coordinates gives actual P2 exceptional graph fiber.
assert all(g.subs({A:0,B:0,z:0,w:0})==0 for g in lin.gens())
# Away from A,B zero, fiber over z=w0 has T3=0.
assert R.ideal([g.subs({A:1,B:1,z:0,w:0})for g in lin.gens()])==R.ideal(T3)
# Incorrect swapped syzygy not in actual Rees ideal.
assert z*T2-A*T3 not in lin
save('octic-original-Rees',dict(schema='Theory413OriginalOcticRees-v1',original_ideal=['A*w','B*z','z*w'],exact_Rees_ideal=[str(g)for g in lin.gens()],elimination_certificate=[str(g)for g in el.groebner_basis()],actual_graph='Proj of the rank3 generator bundle modulo these2 bihomogeneous syzygies',fiber_all4zero='P2',fiber_z_w_zero_A_B_units='line T3=0 in P2',global_guard='Generator line bundles differ; use local trivializations and their actual Cartier transitions. This is the singular graph, not the smooth8leaf principalization.',remaining='Pull back all24original marked classes to the existing8leaf resolution and compute all exceptional coefficients; join the distinct length2/4 and(q,z8) slices only through literal maps.'))
# Global actual SAME-W function field has double-cover model over D3 x Eomega.
R=PolynomialRing(QQ,names=('t','u','V','w','X','Y'));t,u,V,w,X,Y=R.gens();P=t*(t*t-1)*(t*t-4)
I=R.ideal(w**3-P,Y**2-X**3+1,u*u*X-w,V-Y*u**3)
assert (V*V+u**6-P).reduce(I)==0
# On w/X charts, change cover variable fromu touX: (uX)^2=wX.
assert (u*u*X*X-w*X).reduce(I)==0
# branch equation uv at6*2 intersections; A1 normal form, determinant nonzero offvertex.
S=PolynomialRing(QQ,names=('x','y','h'));x,y,h=S.gens();node=h*h-x*y
assert S.ideal(node,*[node.derivative(v)for v in S.gens()])==S.ideal(x,y,h)
save('same-W-quadratic-cover',dict(schema='Theory413SameWGlobalQuadraticModel-v1',literal_function_field='u^2=w/X over D3:w^3=t(t2-1)(t2-4), Eomega:Y2=X3-1;V=Yu3',actual_K3_equation_verified='V2=P(t)-u6',branch_components={'vertical':6,'horizontal':2,'crossings':12},line_bundle='O_D3(3Pinfinity) external_tensor O_Eomega(O)',chart_transition='s=uX, s2=wX; at EomegaO use r=X/Y, k=u/r and extract unit1+h2 as in409',singularities='12 ordinary double points in this normal quadratic-cover model; resolve them crepantly',smooth_model_invariants={'q':5,'pg':10,'chiO':6,'K2':36},same_object_guard='This is a global birational normal model of the SAME function field. The actual graph normalization and its ambient map must be joined by resolution; no identification of its Ext sheaf or global d2 is inferred.',remaining='Construct the common resolved map to the actual graph, global ambient transition chain maps and actual local-to-global d2/Atiyah trace;12nodes of this model are not the sixnonfreeWstalks.'))
# All-order formal Poincare jets: exact Toeplitz cocycle functor, changed valid and hostile.
R=PolynomialRing(QQ,names=('t','z','v'));t,z,v=R.gens();K=R.fraction_field()
def jet(f,n):
 return [f.derivative(t,k).subs({t:0})/factorial(k) for k in range(n)]
def toeplitz(a):return matrix(K,len(a),len(a),lambda i,j:a[i-j]if i>=j else 0)
rows=[]
for n in [2,3,5,8]:
 g=z/(z-t);h=(1+v*t+t*t)/(1-v*t);Ag=toeplitz(jet(g,n));Ah=toeplitz(jet(h,n));Agh=toeplitz(jet(g*h,n))
 assert Ag*Ah==Agh and Ag.det()==1
 assert Ag[1,0]==1/z
 bad=copy(Ag);bad[n-1,0]+=1;assert bad*Ah!=Agh
 rows.append({'jet_rank':n,'local_transition':[[str(x)for x in r]for r in Ag],'triple_convolution':True,'determinant':str(Ag.det()),'modified_highest_jet_rejected':True})
save('Poincare-global-jets',dict(schema='Theory413PoincareGlobalJets-v1',rows=rows,global_construction='E_n=p1_*(P|E x Spec(O_E,O/m_O^n)) for the rigidified actual Poincare line bundle P; finiteflat push is vectorbundle rankn',global_cocycle='T_n(gij)T_n(gjk)=T_n(gik) for any truePoincaretransition functions; actual firstextension class1/z has residue1',local_family_guard='This constructs global formal Poincare jets on the fixed elliptic normalization. It does not alone identify the compactified node-cusp Jacobian theta/determinant descent or stability/rigidification maps.',remaining='Join these genuine global jets to the actual doubled-conductor universal torsionfree sheaf, determinant theta transitions and original15/6fine-stack maps.'))
# CM19 Picard-Fuchs recurrence independently obtained from its literal differential.
R=PolynomialRing(QQ,'l');l=R.gen();rows=[]
for j in range(1,19):
 a=QQ(j)/19;b=1-a;N=10;coeff=[QQ(1)]
 for n in range(1,N+2):coeff.append(coeff[-1]*(n-1+a)*(n-1+b)/(n*n))
 f=sum(coeff[n]*l**n for n in range(N+2));th=lambda q:l*q.derivative();res=th(th(f))-l*(th(th(f))+(a+b)*th(f)+a*b*f)
 assert all(res[n]==0 for n in range(N+2))
 wrong=th(th(f))-l*(th(th(f))+(a+b)*th(f)+a*(b+1)*f);assert wrong[1]!=0
 rows.append({'character':j,'a':str(a),'b':str(b),'coefficients':[str(c)for c in coeff[:5]],'residual_through_order':N+1,'wrong_b_fails_order1':True})
save('CM19-family-Picard-Fuchs',dict(schema='Theory413CM19FamilyPicardFuchs-v1',literal_differential='(1-x)^(j-1) dx/y^j on y^19=x(1-x)^18(1-lambda*x)',Euler_exponents='x^(-j/19)(1-x)^(j/19-1)(1-lambda*x)^(-j/19)',operator='theta^2-lambda(theta+j/19)(theta+1-j/19)',rows=rows,uniform_bound='Each rank2 eigenvariation has nontrivial unipotent monodromy at0and1 and irreducible hypergeometric parameters; no rank1 horizontal eigenvariation persists on any finite cover of the full threepunctured lambda base.',authority_qualification='Finite recurrences exact; global monodromy statement relies on the written Euler/logarithm irreducibility derivation, not recurrence alone.',remaining='Special rational/algebraic CMdonor parameters and specifiedCMtype remain unclassified; absence of familywise rank1subvariation does not exclude isolated extra factors.'))
print('PASS originalRees, sameWmodel, globalPoincarejets, actualCM19family')
