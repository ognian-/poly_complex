"""New coefficient-sensitive residual bound for the inherited exact angular metric."""
import sys,json,runpy
from pathlib import Path
from sage.all import QQ,RealIntervalField
ROOT=Path(__file__).resolve().parents[3];sys.path.insert(0,str(ROOT/'campaign-code/theory388/analytic'))
from common_v1 import enc,R,ri,Q
jet=runpy.run_path(str(ROOT/'campaign-code/theory381/analytic/original_damped_stein_v1.py'))['jet']
x=json.load(open(ROOT/'campaign-code/theory388/analytic/angular-output-v1.json'))
energy=R(*map(QQ,x['actual_Rayleigh']));C=R(QQ(3724)/3721);D0=R(QQ(7445)/7442);gap=9/(C*D0**2)
a=R(3).sqrt()/61;der=(1+a)/61;Dj=2*a*der;beta=(3+R(3).sqrt()/2)*Dj;diag=R(QQ(1)/3721)
variance=162*C**R(QQ(3)/2)*(diag**2+beta**2);err=variance/(4*gap**2)
lam=jet(Q(2973,200),Q(1),1024,34)[0];lo=jet(Q(str(QQ(energy.lower()))),Q(1),1024,34)[0]-err;hi=jet(Q(str(QQ(energy.upper()))),Q(1),1024,34)[0];kappa=R(lo.lower(),hi.upper())/lam;threshold=R(*map(QQ,x['threshold']));assert kappa.lower()>threshold.upper()
out=dict(status='checked-original-q4955-sign',q='991/200',input_Rayleigh=enc(energy),max_metric_derivative_Dj=enc(Dj),max_beta1=enc(beta),variance_upper=enc(variance),clock_Jensen_error_upper=enc(err),kappa=enc(kappa),threshold=enc(threshold),positive_margin=enc(kappa-threshold),automatic_promotions=0,native_ports=0)
print(json.dumps(out,indent=2))
