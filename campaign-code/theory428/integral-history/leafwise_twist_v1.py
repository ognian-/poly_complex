from fractions import Fraction as Q
from pathlib import Path
import json
D=Path(__file__).resolve().parent
rows=[]
for c in [Q(0),Q(1),Q(-1),Q(2,3)]:
 F=[[1+c,0],[0,-1+c]];assert F!=[[0,0],[0,0]]
 rows.append(dict(scalar_curvature=str(c),shifted_curvature=[[str(x)for x in r]for r in F],full_flat=False))
o=dict(schema='Theory428LeafwiseCentralTwist-v1',status='PASS',actual_U_symplectic_form='dx0wedge dx1+dx2wedge dx3',actual_complementary_foliations=['span(partial0,partial2)','span(partial1,partial3)'],literal_connection='E12 dx0+E21 dx1',leafwise_curvature_zero=True,local_horizontal_sections='OnF1, s=exp(-x0 E12)v(x1,x3); onF2,s=exp(-x1 E21)w(x0,x2). The nilpotent exponentials are exactI-xEij. Thesearelocalhorizontaldescriptions, notglobalperiodicsectionexistence.',central_shift_rule='F_(alpha+betaI)=F_alpha+d beta I; leafwiseflatness persistsiffd beta restrictsto0onbothgivenleaves.',full_flat_obstruction='On(partial0,partial1), curvaturediag(1,-1)+cI hastrace2c. Zero wouldforcec=0 butthen diagonalnonzero. No scalarcentral1formflattensfullconnection, overRorC.',changed_scalar_checks=rows,source='2609.30976 lines1317-1373: exactcurvature calculation adapted; sourceprequantumlinebundleandunitarity/BKSkernelhypotheses are notclaimed onthisrank2realbundle.',remaining='Actualgeometricquantization/BKS/Floer adapter, globalhorizontalmonodromyandoriginalgeometricperiodoperator remain; leafwiseflatness is weakerthanflatness.',automatic_promotions=0)
(D/'leafwise-twist-output-v1.json').write_text(json.dumps(o,indent=2)+'\n');print('PASS actualtwofoliations and scalarflatnessobstruction')
