from sage.all import *
from itertools import product
from pathlib import Path
import json,hashlib
P=Path(__file__).parent
# Fresh cubic329 rational-plane chart, modular screen exact for this integral bounded chart.
fdata=json.load(open('theory329-scroll-receiver.json'));R=PolynomialRing(GF(101),names=('x0','x1','x2','x3','x4','x5'));xs=R.gens();F=R(fdata['integral_cubic']);T=PolynomialRing(GF(101),names=('a','b','c'));a,b,c=T.gens();linear=[i*a+j*b+k*c for i,j,k in product([-1,0,1],repeat=3)];candidates=[]
for i,L0 in enumerate(linear):
 for j,L1 in enumerate(linear):
  for k,L2 in enumerate(linear):
   if F(a,b,c,L0,L1,L2)==0:candidates.append([i,j,k])
# Exact all-precision eigenmodule model, explicitly not the current Cech identification.
K=QuadraticField(-11,'r');r=K.gen();pi=-12+3*r;pj=-12-3*r;assert pi+pj==-24 and pi*pj==243
orbits=[];unused=set(range(1,11))
while unused:
 x=min(unused);o=[];y=x
 while y not in o:o.append(y);unused.remove(y);y=3*y%11
 orbits.append(o)
assert sorted(sum(k<=5 for k in o)for o in orbits)==[1,4]
# Exact Frobenius-compatible pairing model over K. Choose a_k a_-k=3.
coeff={k:K(3 if k<=5 else 1)for k in range(1,11)}
o4=next(o for o in orbits if sum(k<=5 for k in o)==4);pivot=next(k for k in o4 if k>5);unit=pi/81;coeff[pivot]*=unit;coeff[11-pivot]/=unit
M=matrix(K,10,10,lambda i,j:coeff[j+1]if i+1==(3*(j+1))%11 else 0);J=matrix(K,10,10,lambda i,j:1 if i<5 and j==9-i else -1 if i>=5 and j==9-i else 0)
# Frobenius permutation may reverse chosen signs; choose coefficients paired by the signed ratio.
for k in range(1,6):
 sign0=J[k-1,10-k];sign1=J[(3*k)%11-1,(3*(11-k))%11-1];coeff[11-k]=3*sign0/(coeff[k]*sign1)
M=matrix(K,10,10,lambda i,j:coeff[j+1]if i+1==(3*(j+1))%11 else 0)
assert M.transpose()*J*M==3*J
# Its F^5 products acquire orientation signs; keep exact model polynomial, no hidden match.
coeff={k:-v for k,v in coeff.items()}; M=-M; poly=M.charpoly(); assert poly==poly.parent().gen()**10+24*poly.parent().gen()**5+243
Q3=Qp(3,30); rr=next(z for z in Q3(-11).sqrt(all=True) if (z-1).valuation()>0); ev=K.hom([rr],Q3); assert all(ev(coeff[k]).valuation()==int(k<=5) for k in coeff)
# Pin actual F9 divisor from previous producer, changed quotient push is new.
base=json.load(open('campaign-code/theory398/geometry/finitefield-lang-and-cm-curves-v1.json'))['actual_F9_five_primary_detail']
# Torus-diagonal metric frame: realflat dimension4, five total normal directions.
g=identity_matrix(QQ,4);diag=block_matrix(QQ,[[g],[g]]);normal=block_matrix(QQ,[[g],[-g]]);assert diag.transpose()*normal==0 and normal.transpose()*normal==2*g
out={'schema':'Theory400RemainingGeometryJunctions-v1','automatic_promotions':0,'cubic_plane_probe':{'receiver_sha256':hashlib.sha256(Path('theory329-scroll-receiver.json').read_bytes()).hexdigest(),'chart':'x3,x4,x5 integral linear forms inx0,x1,x2; nine coefficients in{-1,0,1}','prime':101,'planes_screened':27**3,'modular_candidates':candidates,'bound':'No characteristiczero plane in this exact box if listempty. Other charts, algebraic coefficients and nonplane surfaces remain.'},'crystalline_exact_model':{'orbit_weights':orbits,'F5_roots':[str(pi),str(pj)],'root_product':243,'root_sum':-24,'matrix_coefficients':{str(k):str(v)for k,v in coeff.items()},'model_characteristic_polynomial':str(poly),'cup_compatibility':True,'original_Cech_matrix_identified':False,'residual':'A coefficientwise allprecision comparison with original Cech basis must fix orbitunit and residueorientation; this exact model does not establish it.'},'quotient_Chow_detail':{'receiver':'B=(J7×J11)/diagonal order2 overF9; actual phi','input_divisor':base,'new_cycle':'Z=phi_*([0_J7]×(T_t C11−C11))','cycle_order':5,'all40_numerical_pairings':0,'Frobenius_eigenvalue':-1,'F9_F3_norm':0,'nonzero_detector':'L=Norm_phi(pr_J11^*Theta), Alb_B(L.Z)=8 phi(0,t), nonzero becausephi hasdegree2 andt hasorder5.','proof':'Projectionformula usesphi*L=2 prTheta in NS; possiblePic0 correction haszero net contribution ontranslation difference. One may take exactnormdivisor and trackitsPic0 term viafinitefieldCH0.','integral_odd_prime_transfer':'phi* identifies NS lattices afterinverting2. OnCH tensorZ5, inversephi*/2 sinceorder2translationcorrection vanishes.','original_state_map_supplied':False},'normal_frame':{'receiver':'Declared product FubiniStudy metric onP1 and flat polarizedmetric onA5; L=equator×Delta_A5 in(P1×A5)^-×A5','frame':'Unit normalJ(t_equator), togetherwith(Jv_j,-Jv_j)/sqrt2 fororthonormalparallelrealv_j ofTA5','pointwise_normal_Gram':'I5','normal_connection':'zero in this parallel product frame alongL; equatoris geodesic andJ parallel','original_Fourier_frame_identified':False,'disk_response':'Two P1 hemispheres withconstantA component; chosenstandardspin potential z+q/z. Original sixresponse andcontinuation map absent.'},'fine_conductor':{'declared_receiver':'Fixed irreducibleone-nodal genus2curve C=E/(p~q), p!=q, degree0rank1torsionfreecompactifiedJacobian, rigidifiedat a smoothmarkedpoint','normalization':'P_E(O_E⊕P_(p-q))','two_sections':'Nonfree limitsnu_*(M(-p)) andnu_*(M(-q));bothhavecurve degree0 because deg(nu_*L)=degL+1','gluing_translation':'M onpboundaryidentifiedwithM(q-p) onqboundary','normal_bundles':'P_(p-q) anditsdual, withdeclaredquotient-projectivebundle convention','Euler_identity':'chi(O_Jbar)=chi(O_Pbundle)-chi(O_E)=0','global_scope':'Globalproperfinecompactificationfor fixednodalcurve andoverp!=q; not fullmodulicollisionp=q ororiginal15/6cyclemaps.'},'moving_puncture_comparison':{'receiver':'ActualmarkedfiniteP⊂A andfamilyU_t=A minus(P+t)','isomorphism':'translationby−t mapsU_t→U_0 andeachmarkedboundarylinktop−p0','relative_one_motive':'[Z[P]^0→A], sum n_p(p+t)=sum n_pp because sum n_p=0','extension_exponents_preserved':[3,12,15],'secondary_guard':'Loopoftranslationscanmoveunbasedpaths; fibretrivializationdoesnotidentifyphysicalrecorderorstrictdiagonal. Characteristic3collisionsstillrequireactualnearbycycles.'}}
out['normal_frame']={'superseded_by':'moment-normal-v1.json','reason':'The equatorreductionmodel is notthe actualsource momentLagrangian. It iswithdrawn from test20; actualsource has7normaldirections andnonconstantconnection.'}
(P/'remaining-junctions-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS cubic',27**3,'candidates',len(candidates),'crystalpoly',poly,'changedquotient5torsion; sourceproductnormal/fineconductor')
