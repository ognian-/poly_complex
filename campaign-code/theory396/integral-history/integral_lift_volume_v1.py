from pathlib import Path
from fractions import Fraction as Q
import sys,json
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).parent;labels=C.top_labels();duals=C.top_dual();weights=[1+Q(i%3,5)for i in range(324)];bounds=[sum(abs(duals[l].get(i,0))for l in labels)/(2*weights[i])for i in range(324)];K=max(bounds)
# Actualchangedall84phase vector, withdenominatorvaryingbycoordinate; sectionusesliteralintegralduals.
p=[Q((7*i+3)%23,23)for i in range(84)];center=[x-(x+Q(1,2)).numerator//(x+Q(1,2)).denominator for x in p];co=C.add(*[(duals[l],a)for l,a in zip(labels,center)]);got=[C.evaluate(co,C.top_basis()[l])for l in labels];assert got==center
assert max(abs(co.get(i,0))/weights[i]for i in range(324))<=K
out=dict(schema='Theory396Original84IntegralLiftingVolume-v1',tests=[1,55],source_action=19,actual_integral_section='S:R84->C3(X;R), S(q)=sum_l q_l phi_l withliteralintegraltopduals. P*S=I84 exactly. ForR/Zperiodclasseschoosecenteredq_l∈[-1/2,1/2); thisisafulldomainmeasurablesectionofcoefficientreduction.',weighted_lifting_volume_upper_bound=str(K),all324_coordinate_bounds=list(map(str,bounds)),changed84phase=list(map(str,p)),centered84phase=list(map(str,center)),changed324cochain=[str(co.get(i,0))for i in range(324)],proof='UnitintegralpairingsshowprescribedperiodsmodZ. Triangleinequalitygives |S(q)_j|/w_j<=sum_l|phi_l(j)|/(2w_j). Thisis anexplicitfinitecohomologicalliftingvolume upperboundontheoriginalgradedcomplex, forarbitrary84phases, notonlytheone-dimensionalWork2ray.',guard='Theboundisafeasibleall-phaseconstruction, nottheoptimalradiusorasecondaryminimizer. Itretainsall85periodrelationsviatheactual85x84matrix. Centeredselectionjumpsatphasehalf-walls; no continuousglobalsectionorcanonicalstabilizerchoiceisclaimed.',automatic_promotions=0)
(D/'integral-lift-volume-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('originalall84phase lift bound',K)
