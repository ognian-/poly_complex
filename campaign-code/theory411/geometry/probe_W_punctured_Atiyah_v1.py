from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent
R=PolynomialRing(QQ,names=('r','k','a','b'));r,k,a,b=R.gens();K=R.fraction_field();rows=[]
for m in [2,3,4]:
 # a=v-k^m,b=s-k^(m+1), k=u/r; the v-chart uses u-rs/v,s^m-v^(m+1).
 v=k**m+a;s=k**(m+1)+b;h1=r*k-r*s/v;h2=s**m-v**(m+1)
 A=matrix(K,[[r/k**(m-1),-r/k**m],[-(m+1)*k**(m*m),m*k**(m*m-1)]])
 I2=R.ideal(a*a,a*b,b*b)
 for h,co in zip([h1,h2],A.rows()):
  res=h-co[0]*a-co[1]*b;assert res.numerator().reduce(I2.groebner_basis())==0
 assert A.det()==-r*k**(m*(m-1));N=A.inverse().transpose();assert N*A.transpose()==identity_matrix(K,2)
 # Atiyah connection-change form C=A^-1 dA: trace equals dlogdet.
 Cr=A.inverse()*A.derivative(r);Ck=A.inverse()*A.derivative(k)
 assert Cr.trace()==1/r and Ck.trace()==m*(m-1)/k
 assert Ck.derivative(r)-Cr.derivative(k)+Cr*Ck-Ck*Cr==0
 # Determinant conormal conventions and hostile transpose test.
 assert N.det()==-1/(r*k**(m*(m-1)))
 assert A.transpose()!=A.inverse().transpose()
 rows.append({'m':m,'actual_W':m in [2,3],'first_chart':'r invertible, k=u/r, equations a=v-k^m,b=s-k^(m+1)','second_chart':'v invertible, k=s/v, equations u-rs/v,s^m-v^(m+1)','punctured_normalization_cover':'D(r) union D(k), complement only (r,k)','conormal_transition':[[str(z)for z in zrow]for zrow in A],'normal_transition':[[str(z)for z in zrow]for zrow in N],'det_conormal':str(A.det()),'matrix_Atiyah_r':[[str(z)for z in zrow]for zrow in Cr],'matrix_Atiyah_k':[[str(z)for z in zrow]for zrow in Ck],'determinant_Atiyah_form':f'dr/r+{m*(m-1)} dk/k','Maurer_Cartan_curvature_zero':True,'local_reflexive_defect_retained':m-1})
# Division by m is not needed by this transition, unlike the old Ext1 splitting.
Fp=GF(3);S=PolynomialRing(Fp,names=('r','k'));rr,kk=S.gens();m=3;AA=matrix(S.fraction_field(),[[rr/kk**2,-rr/kk**3],[-4*kk**9,3*kk**8]])
assert AA.det()==-rr*kk**6
out={'schema':'Theory411SameWPuncturedAtiyah-v1','rows':rows,'changed_characteristic_transition_test':'m=3 overF3 transition remains invertible on r*k!=0; no transfer of characteristic-zero actual-W formal charts or old Ext1 splitting is inferred','authority':'exact local algebra and written identification with inherited same-W completed charts','source_mechanism':'Buchweitz-Flenner Atiyah class via actual local resolution transitions; conductor localization keeps module, not just reduced support','not_global_Ext_dimension':True,'remaining':'Ambient chart formal coordinate substitutions, remaining image self-intersections, complete global cover and Cech cocycle, local-to-global Ext differentials, reduced obstruction image and original HKR lifts remain','automatic_promotions':0}
(D/'same-W-punctured-Atiyah-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual W punctured local cover m2,m3; conormal/normal transitions and full 2x2 connection forms; hostile normal convention')
