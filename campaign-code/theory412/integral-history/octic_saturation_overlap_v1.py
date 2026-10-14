from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(QQ,names=('A','a','u','v','x','y','C','D','q','h','k'));A,a,u,v,x,y,C,E,q,h,k=R.gens();F=x**8+y**8-1;I=R.ideal(-A*a*u*x+C*C*q,-A*a*v*y+E*E*q,F)
loc=R.ideal(h*a*v*y-1);J=I+loc;Delta=C*C-E*E*u*x*h*a # h*a=1/(vy)
assert J==R.ideal(A-q*E*E*h,q*Delta,F,h*a*v*y-1)
# Saturation byq ontheactualunitoppositechart.
Sat=J.saturation(R.ideal(q))[0];want=R.ideal(A-q*E*E*h,Delta,F,h*a*v*y-1);assert Sat==want
# Both actualunit charts onoverlap; residuals differbyanexplicitunit.
loc2=R.ideal(h*a*v*y-1,k*a*u*x-1,F);Delta2=E*E-C*C*v*y*k*a
assert (Delta2+v*y*k*a*Delta).reduce(loc2)==0
# Thezero u specialfiber is monic C² over the actuallocalizedbase, retaining length2.
assert (want+R.ideal(u))==R.ideal(A-q*E*E*h,C*C,F,h*a*v*y-1,u)
# Thedoublezero andazero corners havea differentlength4 transverseideal.
base=R.ideal(a,F);Z=I+R.ideal(a);SatZ=Z.saturation(R.ideal(q))[0];assert SatZ==base+R.ideal(C*C,E*E)
B=PolynomialRing(QQ,names=('c','d'));c,d=B.gens();fat=B.ideal(c*c,d*d);assert fat.vector_space_dimension()==4
out={'schema':'Theory412OriginalOcticSaturationAndOverlap-v1','status':'PASS','automatic_promotions':0,'actual_receiver':'Originaltworesidualquadrics onz=1 andx8+y8=1, noabstractlabelsubstitution','unit_v_chart':{'unit':'a*v*y','h':'1/(a*v*y)','A':'qD²h','residual':'q Delta, Delta=C²−D²ux/(vy)','q_saturation':'Delta=0 withsameAequation','u_zero_fiber':'C²=0, nonreducedlength2 inC; monicfamilyisflat overu'},'unit_u_chart':{'unit':'a*u*x','k':'1/(a*u*x)','residual':'q Delta2, Delta2=D²−C²vy/(ux)','actual_overlap_transition':'Delta2=−(vy)/(ux) Delta, aninvertiblefactor onthisoverlap'},'a_zero_q_saturation':{'ideal':'(C²,D²)','length':4,'basis':['1','C','D','CD']},'source_to_geometry_join':'Thegeometry(q,z8) toricSegredegree8 receivermustbeidentifiedwithanactualtransversesliceandcoordinate map. Theunitvchart suppliedherehasmonicDeltaandlength2 at u0; thea0cornerhaslength4. Neitherisautomaticallythedegree8slice. Preserveallthreeuntilliteralglobalmapsidentifytheirroles.','hostile':'Replacingq-saturationbyradicaldropsfatlength4to1; globallyinvertinguorvwoulddeleteactualspecialfibers. Acoordinate-freeSegredegree8cannotbelabeledoneoftheseoriginalexceptionaldivisorswithoutthemissingmap.','remaining':'NamedglobalE1/E2a/E2b/E3 charts, theirliteralReesmapsandall24markedcolumns. Actualunitchartq-saturationandtransitionarenowsuppliedinputs.'}
(D/'octic-saturation-overlap-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualoriginalsaturation andunitoverlap, length2/4branches retained')
