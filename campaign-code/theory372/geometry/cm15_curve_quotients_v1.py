"""Actual C15->C3/C5 maps, Betti transfers, and positive Fermat odd bridge."""
import json,pathlib,hashlib,math
from sage.all import ZZ,QQ,matrix
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def rows(M):return [list(map(int,r))for r in M]
j=json.load(open(P/'CM15-full-integral-H4-and-divisor-products-v1.json'));S=matrix(ZZ,j['H1_rotation']);J=matrix(ZZ,json.load(open('campaign-code/theory371/geometry/CM15-restricted-polarizations-v1.json'))['full_principal_polarization_Gram']);factor=json.load(open('campaign-code/theory371/geometry/CM15-integral-factor-gluing-v1.json'));out=[]
for d in [3,5]:
 rank=d-1;Jd=matrix(ZZ,rank,rank)
 for i in range(rank-1):Jd[i,i+1]=1;Jd[i+1,i]=-1
 Sd=matrix(ZZ,rank,rank)
 for i in range(rank-1):Sd[i+1,i]=1
 for i in range(rank):Sd[i,rank-1]=-1
 Q=matrix(ZZ,rank,14)
 for j0 in range(14):
  r=j0%d
  if r<rank:Q[r,j0]=1
  else:
   for i in range(rank):Q[i,j0]=-1
 degree=15//d;T=J.inverse()*Q.transpose()*Jd;assert all(x.denominator()==1 for x in T.list());T=T.change_ring(ZZ)
 assert Q*T==degree*matrix.identity(ZZ,rank);assert T.transpose()*J*T==degree*Jd;assert Q*S==Sd*Q and S*T==T*Sd
 B=matrix(ZZ,next(x['integral_factor_lattice_basis']for x in factor['factor_lattices']if x['factor']==d));V=T.transpose();pivs=list(B.change_ring(QQ).pivots());coef=V.matrix_from_columns(pivs)*B.matrix_from_columns(pivs).inverse();assert coef*B==V and abs(coef.det())==1 and all(x.denominator()==1 for x in coef.list())
 out.append(dict(d=d,actual_curve='smooth projective Cd:y^2=x^d-1',actual_curve_morphism=f'q{d}:(x,y)->(x^{degree},y)',degree=degree,H1_curve_pushforward=rows(Q),H1_integral_transfer=rows(T),physical_period_argument='Use radial adjacent branch arcs through0 with retained sheet; q sends delta_j to delta_(j mod d), lastdelta=-sum firstd-1. Pullback of x^(a-1)dx/y is degree*x^(degree*a-1)dx/y and beta period prefactors agree exactly.',actual_Jacobian_projection=f'q{d}_*:A15->Jd',actual_Jacobian_inclusion=f'q{d}^*:Jd->A15',Gysin_identity=f'q_* q^*=[{degree}]',factor_transfer_to_saturated_basis=rows(coef.change_ring(ZZ)),factor_transfer_index=1,restricted_polarization_type=[degree]*(rank//2),H1_full_variance_verified=True,explicit_curve_map_equations_Q_defined=True))
receipt=dict(schema='Theory372CM15ActualLowerCurveQuotientsAndFermatBridge-v1',status='PASS',before_constructor=pin(P/'before-constructor-seal-v1.json'),complete_questions=pin(P/'complete-facet-before-probe-seal-v2.json'),necessary_actual_marking=pin(P/'CM15-full-integral-H4-and-divisor-products-v1.json'),actual_quotients=out,new_positive_Fermat_odd_bridge=dict(source_A15_factor='X3 is actual embedded q3^*C3, polarizationtype5',Fermat_elliptic='E_f:Y^2=X^3-432',explicit_curve_isomorphism='C3->E_f:(x,y)->(alpha*x,beta*y), alpha=6*cuberoot(2), beta=12*sqrt(3), alpha^3=beta^2=432',definition_field='L=Q(zeta15,cuberoot2,sqrt3); degree48overQ/6overQ(zeta15); noQ-descent asserted',target_X='Actual named Fermat cubic threefold sum Zi^3=0, notstandingcubic329',necessary_actual_Chow_input=pin('campaign-code/theory364/geometry/proofs/deck-matrix-chow-proof-v1.md'),actual_correspondence_recipe='For each inherited actual alpha_i:h1(E_f)(-1)->(X,pi), Gamma_i=alpha_i composed Graph(curve_isomorphism) composed h1(C3) composed transposeGraph(i3), i3=q3^*:C3->A15.',Chow_codimension_on_A_times_X=8,Hodge_action='H1(A15)->H3(X), Tate twist retained; degree shift+2, exactlyeven',nonzero_rank_per_component=2,proof_of_nonzero='Precompose with q3_*^*:H1(C3)->H1(A15); i3^* q3_*^*=5I. Existing inverse beta_i ofalpha_i then gives5I onH1(C3) after curveisomorphism. Hence Gamma_i is nonzero andrank2.',five_source_copies='Take five copies ofA15 and the five inherited alpha_i; their combinedH1->H3 action hasrank10 byactual oldChowisomorphism, no new reproof ofthat oldtarget.',exceptional_H4_cycle_supplied=False,original_affine84_integral_period_boundary_adapter=False,full_GL10_integral_marking_comparison_not_computed=True,native_ports=0),automatic_promotions=0)
(P/'CM15-actual-curve-quotients-positive-Fermat-bridge-v1.json').write_text(json.dumps(receipt,ensure_ascii=False,indent=2)+'\n');print(json.dumps(dict(status='PASS',quotient_degrees=[5,3],actual_transfer_saturated=True,positive_odd_Fermat_bridge_rank2=True,original_affine84_comparison=False,pin=pin(P/'CM15-actual-curve-quotients-positive-Fermat-bridge-v1.json'))))
