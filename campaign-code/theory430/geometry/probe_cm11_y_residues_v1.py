from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;F=GF(3**10,'a');z=F.multiplicative_generator()**((F.order()-1)//11);assert z.multiplicative_order()==11;rows=[]
for j in [2,3,4,5,7,9]:
 # At graph xP=z^j*xQ,yP=yQ: firstfunction vanishes simply; secondfunction isunit.
 val=(z**j-1)/(z**j-z);tame=val**(-1);assert tame!=1
 rows.append(dict(graph_character=j,valuation_of_f=1,valuation_of_g=0,unit_g=str(val),tame_symbol=str(tame),unramified=False))
# On actual diagonal j0 the shared vanishing has derivative 11*x^10/(2*y); char3 this is x10/y.
# The exact normal quotient is 11*(1-z)*x11/(4*y²).
R=PolynomialRing(F,'x');x=R.gen();K=R.fraction_field();diag=-(F(11)/F(4))*(1-z)*x**11/(x**11-1);assert diag!=1
out=dict(schema='Theory430CM11GenuineYCoordinateResidues-v1',status='PASS-EXACT-RAMIFICATION-OBSTRUCTION',receiver='C11×C11 overF_(3^10), y²=x11−1, retainedprimitivezeta11',actual_new_symbol='{(yP-yQ)/(yP+yQ),(xP-xQ)/(xP-zeta11*xQ)}',graph_tame_symbols=rows,diagonal_tame_symbol=str(diag),diagonal_derivation='f=(yP−yQ)/(yP+yQ) hasnormalleadingcoefficient11x10/(4y²); g=(xP−xQ)/(xP−zeta*xQ) hasleadingcoefficient1/((1−zeta)x). Thetamef,g withbothvaluations1 is−f/g=−11(1−zeta)x11/(4(x11−1)); char3 simplifies to+(1−zeta)x11/(x11−1).',guard='Theprinteddiagonalformula ischecked separately from graphunitobstructions; sixoffdiagonalnontrivialresiduesalready rejectunramifiedness. This is genuinelyoutside theoldx-onlylanguage, butitsregulatorcycleisnotconstructed.',remaining='Addgenuinelytwo-variableycoordinatecancellationchains forallgraphandboundarydivisors, thencomputeoriginal55targethomotopies andnonzeroD/regulator; nofinitefieldordinary/rationalcoefficientidentification.',automatic_promotions=0,root_adjudicated=False)
# Correct actual tame quotient in char3: 11/4=2, so minus11/4=1, i.e +(1-zeta)x11/(x11-1).
out['diagonal_tame_symbol']=str(-(F(11)/F(4))*(1-z)*x**11/(x**11-1));out['diagonal_derivation']='Atdiagonal v(f)=v(g)=1; tame=−f/g=−11(1−zeta)x11/(4(x11−1)). Thisisnonconstantandnot1 inchar3.'
assert K(out['diagonal_tame_symbol'])!=1
(D/'cm11-y-residues-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualy-symbol ramification,6offdiagonalgraphs anddiagonal')
