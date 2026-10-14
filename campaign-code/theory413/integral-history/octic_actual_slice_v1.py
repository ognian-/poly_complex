from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K=NumberField(cyclotomic_polynomial(32),'d');d=K.gen();assert d**16==-1;R=PolynomialRing(K,names=('A','q','z','U','V'));A,q,z,U,V=R.gens()
# Literal originalquadrics witha=u=v=C=x=1, D=d, y=d², retainingz.
I=R.ideal(-A+z*z*q,-d*d*A+d*d*z*z*q,1+d**16-z**8);want=R.ideal(A-z*z*q,z**8);assert I==want
# CompareambientRees(q,z8), thenbasechangez8=0, withReesofrestrictedprincipalq.
ambient=R.ideal(z**8*U-q*V);basechanged=ambient+R.ideal(z**8);assert basechanged==R.ideal(q*V,z**8)
sat=basechanged.saturation(R.ideal(q))[0];assert sat==R.ideal(V,z**8)
assert V.reduce(basechanged)!=0 and (q*V).reduce(basechanged)==0
out={'schema':'Theory413OriginalOcticActualDegreeEightSlice-v1','status':'PASS','automatic_promotions':0,'field':'K=Q(zeta32), d=zeta32, d16=-1','literal_original_coordinate_slice':{'a':1,'u':1,'v':1,'C':1,'D':'d','x':1,'y':'d²','A':'z²q'},'original_residual_ideal_after_slice':'(A-z²q,z8); sourcecurveequation1+(d²)^8-z8=-z8','actual_closed_center':'Addingq=0 givesK[q,z]/(q,z8), length8 withbasis1,z,...,z7. This identifies an actualoriginalcoordinateclosedsubscheme withthegeometrylength8center.','Rees_comparison':{'ambient_S':'K[q,z]','ambient_ideal':'(q,z8)','ambient_Rees':'S[U,V]/(z8U-qV)','restricted_curve_R':'S/(z8), freeofrank8overK[q]','base_changed_Rees':'R[U,V]/(qV)','actual_Rees_of_restricted_q':'R[U]; qisanonzerodivisor inR','comparison_kernel':'(V), nonzero qtorsioninbasechangedRees','q_saturation':'(qV,z8):q∞=(V,z8)'},'new_result':'The originalcoordinate map supplies theliteraldegree8center butbasechanging theambientblowup retains extra qtorsion anddoesnot equalblowingup the restrictedprincipalcenter. The geometric toric eightstepresolution thereforecannotbe pulledbackas theoriginalexceptionaldiagramwithouttheambient mapandtorsioncorrection.','hostile':'V!=0 butqV=0 inbasechangedRees; deletingthisclass byflatbasechange assumptionis false. Radicalcenter wouldlose7length.','remaining':'Actualunrestrictedfamilyambientmap, namedE1/E2a/E2b/E3 transitionandpropertransformmaps, all24markedcolumns. This closed specialslice isnot a fullglobalnormalcone identification.'}
(D/'octic-actual-slice-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS literaloriginaldegree8slice andnonflatReesbasechange qtorsion')
