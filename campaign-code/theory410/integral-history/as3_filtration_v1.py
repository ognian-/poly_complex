from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;p=json.load(open('campaign-code/theory409/integral-history/as3-gluing-v1.json'));rows=[]
for row in p['rows']:
 F=matrix(ZZ,row['F']);V=matrix(ZZ,3*F.inverse());I=matrix(ZZ,row['q0_pull_model']);R=matrix(ZZ,row['q0_push_model']);E=I*R/3;assert E*E==E and E*F==F*E
 K=GF(3);im=I.change_ring(K).column_space();fil=V.change_ring(K).column_space();intersection=im.intersection(fil);sf=I.smith_form()[0].diagonal();den=lcm(x.denominator()for x in E.list());assert den==3
 rows.append({'antiisometry':row['antiisometry_mod3'],'pull_lattice_smith':list(map(int,sf)),'q0_pull_mod3_rank':im.dimension(),'HodgeFil1_Vimage_dim':fil.dimension(),'pull_intersection_Hodge_dim':intersection.dimension(),'rational_projector_min_denominator':int(den),'rational_projector':[[str(x)for x in r]for r in E.rows()]})
assert len({(tuple(r['pull_lattice_smith']),r['q0_pull_mod3_rank'],r['pull_intersection_Hodge_dim'],r['rational_projector_min_denominator'])for r in rows})==1
out={'schema':'Theory410AS3ActualModelHodgeSelectionProbe-v1','rows':rows,'result':'AllsixinheritedF,Vcompatiblemarkedmodels have thesameprimitivepull-latticeSmithtype, mod3pullrank, actualmodelV-imageHodgeintersection andprojectordenominator3. Thus theseadditionalintegral/Hodge tests stilldonotselecttheactualq0marking.','guard':'Thecanonicalpolynomialrepresentationofe0hasdenominator9; ontheseexplicitoverlatticesitsoperatorhasdenominator3. Polynomialcoefficientdenominatormustnotbeconfusedwithoperatorintegrality. Neitherfactidentifiesamarkedmodelwiththeactualcurve.','remaining':'Actualq0crystallinepull/pushintheoriginalAS3markedbasis, withcomparisonofHodgefiltrationandpolarization; donotimportaheight4,a1sourceintoheight6,a2.','automatic_promotions':0};(D/'as3-filtration-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS sixAS3modelHodgetests',rows[0])
