from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(3);P=PolynomialRing(F,'e');e=P.gen();R=P.quotient(e**10,'eps');x=R.gen();basis=[];images=[]
# Omega_R^1 = R/(e^9) de; universal p-typical Witt-complex relations are used literally.
for i in range(9):
 j,r=divmod(i,3)
 if r==0:term=f'[e]^{j} d V([e])';image=x**(3*j)
 elif r==1:term=f'2 [e]^{j} d V([e^2])';image=2*x**(3*j)*(2*x)
 else:term=f'[e]^{j} d[e]';image=x**(3*j+2)
 v=[F(image.lift()[k])for k in range(9)];assert v==[F(int(k==i))for k in range(9)];basis.append({'target_basis':f'e^{i} de','actual_W2_form':term,'F_image':f'e^{i} de'});images.append(v)
mat=matrix(F,images).transpose();assert mat==identity_matrix(F,9)
# Coordinatewise ordinary differentiation is incompatible with the nonlinear second Witt addition coordinate.
a=e;b=P(1);carry=-(a*a*b+a*b*b);dcarry=carry.derivative();assert dcarry!=0
out={'schema':'Theory401SingularWittActualDegreeOneFrobeniusLifts-v1','ring':'R=F3[e]/e^10','ordinary_forms':'Omega_R^1=(R/(e^9)) de, dimension9 over F3','universal_relations':['F d V = d','F(d[a])=[a]^(3-1) d[a]','F([a] omega)=[a]^3 F(omega)','F is additive'],'nine_explicit_W2_forms':basis,'F_image_matrix_mod3':[[int(x)for x in row]for row in mat.rows()],'proved_result':'F:W2 Omega_R^1 -> W1 Omega_R^1=Omega_R^1 is surjective on this actual singular ring, despite coefficient F:R->R not being surjective. Every displayed preimage is a genuine universal deRham-Witt expression.','scope_of_lifts':'These nine lifts define a choice of representatives for the F3 basis after reduction. They are not an F3-linear section into W2 Omega: target lifts can have nontrivial3-torsion and scalar-linearity requires proof.','coefficient_guard':'Teich(e) still has no coefficient Frobenius preimage, and Teich(e4) remains nonzero p-torsion. The form lifts use dV; they do not supply coefficient F^-1.','coordinatewise_derivative_hostile':{'W2_sum_second_coordinate':'a1+b1-a0^2*b0-a0*b0^2','a0':'e','b0':'1','second_carry':str(carry),'nonzero_differential_carry':str(dcarry)+' de','result':'A direct-sum coordinate derivative (da0,da1) with componentwise additive target loses this carry and cannot define the initial deRham-Witt differential.'},'derived_guard':'The genuine cotangent complex [R --e^9--> R] still has nine negative classes. Surjectivity of the ordinary degree-one Witt F map does not compute the derived deRham-Witt negative terms, higher wedge degrees, Nygaard division, solid limits or original dyadic completed comparison.','next_exact_test':'Compute relations among these nine W2 preimages, their3multiplication/V images and the singular derived negative differential; test whether any chosen lift can compose with the original completed h-shift map without demanding a nonexistent coefficient F inverse.','automatic_promotions':0}
(D/'witt-form-frobenius-lifts-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('DONE actualnineF-preimages in W2Omega1; coefficientFstillnotonto',flush=True)
