from pathlib import Path
from fractions import Fraction as Q
import runpy,json
from sage.all import RealIntervalField,QQ
P=Path(__file__).resolve().parent;ROOT=P.parents[2];R=RealIntervalField(160)
j=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'));jet=j['jet'];enc=j['enc']
e=Q(1,4);q=100;C=1+3*e**6/(1-3*e**3)**2;B=18*C*C
num=jet(B,Q(1),64,24)[0];den=jet(Q(3*q),Q(1),64,24)[0];bound=num/den
threshold=json.loads((P/'exact-primary-checks-v1.json').read_text())['angular_rayleigh_threshold'];lower=Q(threshold[0]);assert Q(str(bound.upper().exact_rational()))<lower
out={'status':'PASS','original_carrier_epsilon':str(e),'original_deck_weight':q,'metric_H_upper':str(C),'angular_geometric_Rayleigh_upper':str(B),'Psi_Rayleigh_upper_enclosure':enc(num),'Psi_3q_enclosure':enc(den),'actual_angular_kappa_upper_enclosure':enc(bound),'scalar_minimum_threshold_lower':str(lower),'strict_angular_descent':True,'observer':'cos(6pi theta1)-its_actual_full_metric_mean','same_original_family_parameters':True,'no_changed_flat_metric':True,'automatic_promotions':0}
(P/'actual-angular-descent-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
