"""Original-law quantile enclosures composed through both damped Stein source legs."""
from sage.all import QQ,RealBallField,ComplexBallField,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;B=RealBallField(350);C=ComplexBallField(350);R=RealIntervalField(180)
quant=json.load(open(D/'original-quantile-output-v1.json'))['changed_valid'];enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for c in [QQ(1)/8,QQ(1)/2,QQ(2)]:
 z=C(0,1)*(B(QQ(3)*c/4)).sqrt();w=z.exp()*z.exp_integral_e(1);A=5*(z*w).real()/(2*c);assert R(A).lower()>0 and R(A).upper()<QQ(5)/(2*c)
 M=1/(B(1).exp()*c)+A;variation=A+2/(B(1).exp()*c)
 cell=[]
 for q in quant:
  x=R(*map(QQ,q['quantile_interval']));h=(x-R(A))*(-R(c)*x).exp();cell.append({'probability':q['probability'],'X_interval':q['quantile_interval'],'damped_Stein_interval':enc(h),'source_X_stream':q['stream'],'source_auxiliary_streams':['E','Eprime']})
 # Shared Exp hostile at two literal positive scales: denominator1+c(s+s') differs from independentproduct.
 s=QQ(1);sp=QQ(2);ind=s*sp/((1+c*s)*(1+c*sp));shared=s*sp/(1+c*(s+sp));assert shared>ind
 delta=QQ(1)/3**8;N=3**16;Ct=5*B(3).sqrt()/8;base=2*Ct*B.pi().sqrt()*(B(delta)/c).sqrt()+Ct*B.pi().sqrt()/(2*B(c).sqrt()*B(delta)**(QQ(3)/2))*B(2*N).log()/N
 rows.append({'c':str(c),'A_c':enc(A),'A_c_bound':'5/(2c)','quantile_cells':cell,'single_leg_sup_bound':enc(M),'single_leg_total_variation_bound':enc(variation),'exact_inverse_midpoint_rule_error_at_N81':enc(variation/81),'two_independent_X_legs_error_at_N81':enc(2*M*variation/81),'capped_Exp_auxiliary_error_each_leg':enc(base),'two_auxiliary_product_error_bound':enc(2*M*base+base**2),'shared_Exp_covariance_hostile':{'s':'1','sprime':'2','independent':str(ind),'shared':str(shared),'positive_defect':str(shared-ind)}})
out={'schema':'Theory400OriginalLawSteinComposition-v1','tests':[14,13,41,49,65],'rows':rows,
 'derivation':'For originalThorinL, A_c=-Lprime/L=5/(2c)Re[z exp(z)E1(z)], z=i sqrt(3c/4). ThedampedintegralSteinoperatorone^(-cx) is h_c(x)=(x-A_c)e^(-cx); independenttwolegsproduceh_c(x)h_c(y). Tonelliapplies topositivedampedsourceintegralsalthoughundampedfirstmomentdiverges.',
 'quantile_cost':'TheoriginalXquantileoracle enclosesactual Q_X(u). MonotonicityofQ transfers totalvariationofh_c to[0,1], boundedbyA_c+2/(ec). ExactquantilemidpointswouldgiveN^-1 variation error; theimplementedfiniteintervaloracle addssupremumofh overeachcertifiedbracket. Thisseparates anactualcheckedintervalinstancefromanunimplementedarbitraryaccuracycost theorem.',
 'independence':'Both auxiliaryintegrals requireE,EprimeindependentanddisjointfromX,Y. Sharednumeratorsmuststay sharedandsupplycovariance, notindependentproducts. Theliteralpositive-scalehostileproves this difference exactly.',
 'native_guard':'Originalquantileandcappedauxiliaryareseparatelycallable/checked instances. Actualretained-native loweringandoriginalphysicalclockremainunsupplied. Finiteatomictapes do not equaldiffuseX.',
 'automatic_promotions':0,'native_ports':0}
(D/'stein-quantile-compose-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('originaldampedtwoleg',len(rows),'sharedstreamhostiles positive')
