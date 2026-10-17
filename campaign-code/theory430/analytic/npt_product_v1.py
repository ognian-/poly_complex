"""Strict NPT product-corner states approaching an asymmetric classical reset bound."""
from sage.all import *
import importlib.util
from service_common_v1 import run,rational,pin
sp=importlib.util.spec_from_file_location('npt429','campaign-code/theory429/analytic/npt_global_v1.py');old=importlib.util.module_from_spec(sp);sp.loader.exec_module(old)
R=RealBallField(192)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','delta','corner_weight'}or z['schema']!='Theory430NPTProductRequest-v1'or z['receiver']!='actual-M27-plus-M27-q2over5-dephase17over10-reset1-product-corners':raise ValueError('exact original reset product receiver required')
 d=rational(z['delta'],QQ,QQ(1)/1000000,QQ(1)/100);w=rational(z['corner_weight'],QQ,QQ(9)/20,QQ(11)/20);q=QQ(2)/5;lam=QQ(17)/10
 norm=2+25*d*d;B=matrix(R,[[1,d/2],[d/2,1]])/norm;DB=diagonal_matrix(R,B.diagonal());L=old.logmat(B);LD=diagonal_matrix(R,[x.log()for x in DB.diagonal()]);HQ=(B*(L-LD)).trace();PQ=((B-DB)*(L-LD)).trace()
 HC=R(w)*R(w/q).log()+R(1-w)*R((1-w)/(1-q)).log();PC=R(w-q)*R(w*(1-q)/(q*(1-w))).log();H=HC+HQ;P=PC+lam*PQ
 quotient=P/H;classical=PC/HC;assert quotient.upper()<2 and HQ.lower()>0 and PQ.lower()>0 and d**4-d**2/4<0
 # Increasing d lowers diagonal degeneracy but increases dephasing contribution.
 return dict(schema='Theory430NPTProductOutput-v1',status='PASS',request=z,exact_state='A_delta=(diag(1 atindices1,9;delta² elsewhere)+(delta/2)(E19+E91))/(2+25delta²);rho=(w*A_delta,(1-w)*A_delta).',actual_full_conditional_marginal='E_*rho=(q*diagA,(1-q)*diagA),q=2/5; same A inboth resetcorners.',strict_NPT_determinant=str((d**4-d*d/4)/norm**2),positive_state_block_minimum=str((1-d/2)/norm),classical_entropy=str(HC),quantum_dephasing_entropy=str(HQ),full_entropy=str(H),full_production=str(P),quotient=str(quotient),source_alpha_upper=str(quotient/2),boundary_classical_quotient=str(classical),boundary_limit='Asdelta->0, both strictNPT corners remain positive fordelta>0, whileHQ,PQ->0. EP/D tends Q_q(w)<2 ondisplayedw range. The strictNPTinfimum is therefore atmostQ_(2/5)(1/2)=1.98650317248..., andalpha upperhalf.',family_guard='Everypositive delta is NPT; the limitingstate is diagonal/rankdeficient and PPT. This supplies an infimum upper bound by NPTapproach, not a stationarypoint, minimumattainment orsharpglobal lowerbound.',original_complete_lower_bound='alpha_complete>=1/2 remains the separately provednonsharp globalbound.',source=pin('../poly-assist/sources/arxiv/2609.15902v1/source/main.tex'),remaining='ExactNPTinfimum, othercomponents, originalfullM54/spatialgenerator andgeometric/Floer/physicalclock maps remain.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
