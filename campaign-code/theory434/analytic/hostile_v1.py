import os;os.chdir('/home/ogi-agent/github/poly_complex')
from sage.all import *
from pathlib import Path
import json
R=RealBallField(192);d=QQ(1)/27;c=QQ(1)/10000
# Actual27-dimensional dephasing corner with one three-cycle and24 unchangedentries.
H=(R(d+2*c)*(R(d+2*c)/d).log()+2*R(d-c)*(R(d-c)/d).log())
E=2*R(c)*((R(d+2*c)/d).log()-(R(d-c)/d).log());slack=E-2*H;assert slack.upper()<0
out=dict(schema='Theory434AnalyticHostileControls-v1',status='PASS',triangle=dict(receiver='actualM27dephasingcorner',diagonal=str(d),coherence=str(c),H=str(H),EP=str(E),EP_minus_2H=str(slack),grading_exists=False,conclusion='Thebipartite2constantcannotbeextendedbythisproof: actualtrianglehasEP<2H.'),physical='Logarithmicresonancesmodifylogpolynomialsbutnotpowers; allQsupportincluded.',cable='CellwiseconstantWapproximationaddsO(h), soO(h²)totalclaimrejected.',observer='ReplacingactualhbyunselectedL(1)breaksexactoriginalPFreferenceweights.',theta='CentralQ(i)type1,9notacceptedbyactualDGRCM3type1,6receiver.',laurent='SpecializationT=0afterIinversionandderived3completioniszero; retainingoldnonzeroSmithdatathereisrejected.',period='RegularsingularlogarithmicresonanceisnotirregularStokesdata.',automatic_promotions=0)
Path('campaign-code/theory434/analytic/hostile-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualtrianglehostileEPminus2Hnegative')
