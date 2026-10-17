"""Full324-edge cable quantitative Galerkin resolvent and retained evolution bounds."""
from sage.all import *
from pathlib import Path
import json
from service_common_v1 import run,rational,pin
p=Path('campaign-code/theory414/analytic/cable-labels-output-v1.json');data=json.load(open(p));ells=list(map(QQ,data['lengths']))
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','level','time','euler_steps','spectral_cutoff'}or z['schema']!='Theory431CableRateRequest-v1'or z['receiver']!='actual324-ddstar-plus-W-endpoint-flux-full-data':raise ValueError('exact degree1 ddstar+W endpointflux receiver required')
 n=z['level'];m=z['euler_steps'];t=rational(z['time'],QQ,QQ(1)/8,4);L=rational(z['spectral_cutoff'],QQ,1,1024)
 if type(n)is not int or not 1<=n<=16 or type(m)is not int or not 2<=m<=1024:raise ValueError('level1..16 andEulersteps2..1024 required')
 h=max(ells)/2**n;s=QQ(m)/t;C=2+1/(4*s);space=C*C*h*h*(1+(s+QQ(1)/4)*h*h);potential=3*h*h/16;delta=space+potential/(s*s)
 scalar=max(t*t*L*L/(2*m),(1+t*L/m)**(-m));timebound=2*scalar+m*s*delta
 # Exact P1 potential integration on a cell, with linear interpolant W_h.
 x=polygen(QQ,'x');rows=[]
 for ell in sorted(set(ells)):
  hh=ell/2**n;left=ell/3;right=left+hh;wl=QQ(1)/4-1/(4*(1+left)**2);wr=QQ(1)/4-1/(4*(1+right)**2);wh=wl+(wr-wl)*x/hh;basis=[1-x/hh,x/hh];V=matrix(QQ,2,lambda i,j:(wh*basis[i]*basis[j]).integral()(hh));M=hh/6*matrix(QQ,[[2,1],[1,2]])
  assert V.is_positive_semidefinite()and(QQ(1)/4*M-V).is_positive_semidefinite();rows.append(dict(length=str(ell),cell_left=str(left),cell_width=str(hh),exact_linear_potential_matrix=[list(map(str,row))for row in V.rows()],potential_remainder_bound=str(3*hh*hh/16)))
 return dict(schema='Theory431CableRateOutput-v1',status='PASS',request=z,hmax=str(h),laplace_parameter=str(s),exact_Galerkin_resolvent_error_at_most=str(space),linear_potential_error_at_most=str(potential/(s*s)),full_resolvent_error_at_most=str(delta),scalar_backward_Euler_error_at_most=str(scalar),full_semigroup_operator_error_at_most=str(min(2,timebound)),uncapped_semigroup_bound=str(timebound),retained_evolution_error='||P(e^-tH f - i_n e^-tH_n P_n f)|| <= displayed_operator_bound*||f|| for everyfullL2initialdatumf, includingQf. Nozero-hidden-dataassumption.',local_exact_controls=rows,operator='H=d d*+W on324edges; formdomain directsumH1, vertexform||Dendpoint f||²; associatedoperator hasendpoint-flux derivativeconditions. Oldddstar alone isnotused.',derivation='Interiorusecond=(W+s)u-f gives||usecond||<=C_s||f||,C_s=2+1/(4s). Endpointinterpolation giveszerovertexdefect, ||eprime||<=h||usecond|| and||e||<=h²||usecond||. CeaandAubinNitschegive||R-R_n||<=C_s²h²(1+(s+1/4)h²). Concavity|Wsecond|<=3/2 gives||W-W_h||inf<=3h²/16. Resolventidentity adds3h²/(16s²).',time_derivation='Forlambda<=L,0<=(1+t lambda/m)^(-m)-exp(-t lambda)<=t²L²/(2m),by x-log(1+x)<=x²/2. Forlambda>L bothtermsareboundedby(1+tL/m)^(-m). Telescopingmcontractionsadds m*s*delta(s). Takingm=floor(h^-1/2),L=m^(1/4)/t givesaconvergentbound as hdown0.',remaining='Thisboundsactualfullandretainedtrajectories, notderivativesoftheretainedmemorykernel. Usualedgepositiveconeobstruction, normalCP/PFstate andWork2energyisometry, physicalclockandnativeoperator mapsremain.',source=pin('../poly-assist/sources/arxiv/2609.28986v1/source/Kahler_RCD.tex'),input=pin(p),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
