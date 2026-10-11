from sage.all import RealIntervalField, QQ
from pathlib import Path
from fractions import Fraction as Q
import json
P=Path(__file__).resolve().parent;R=RealIntervalField(256)

def rat(x):return Q(str(x))
def encl(x):return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def dyadic_mid(x,b=128):return QQ((x.center()*2**b).floor())/2**b
rows=[]
for u,seed,suffix in [(QQ(1)/16,379,'input'),(QQ(1)/8,17,'changed-input')]:
 eps=R(2)**-20;ts=[R(2)**(-20+QQ(3)*j/64) for j in range(513)];components=[];shapeerr=R(0);rateerr=R(0)
 for j in range(512):
  a=R(u)*( (-ts[j]).exp()-(-ts[j+1]).exp())/2;b=4*ts[j]*ts[j+1]/3;aq=dyadic_mid(a);bq=dyadic_mid(b)
  da=max(abs(a.lower()-aq),abs(a.upper()-aq));db=max(abs((1/b).lower()-1/bq),abs((1/b).upper()-1/bq))
  shapeerr+=R(9)/2*R(da)*R(min(b.lower(),R(bq).lower()))**(-R(1)/4)
  rateerr+=R(9)/2*R(aq)*R(db)**(R(1)/4)
  components.append({'shape':str(aq),'rate':str(bq),'label':f'actual-middle-cell-{j}'})
 low=R(9)/2*R(u)/1024
 cert={'receiver':'actual Theory375/376 changed low-continuum+512-atom law at declared u','u':str(u),'p':'1/4','low_continuum_omission_p_cost_upper':str(low.upper().exact_rational()),'shape_rounding_p_cost_interval':encl(shapeerr),'rate_rounding_p_cost_interval':encl(rateerr),'total_external_p_cost_upper':str((low+shapeerr+rateerr).upper().exact_rational()),'total_external_p_cost_decimal':float((low+shapeerr+rateerr).upper()),'Gamma_one_quarter_upper':'9/2','error_semantics':'coupling E|X_actual-X_finite|^(1/4); finite sample interval error is additional; no density, TV, score, moment>=1/2 or original-clock equality','source_rate_convention':'b_j=4*t_j*t_(j+1)/3; t_j=2^(-20+3j/64); a_j=u*(exp(-t_j)-exp(-t_(j+1)))/2'}
 d={'schema':'Theory379GammaMarginalInput-v1','components':components,'seed':seed,'absolute_error':'1/1000000000000','max_attempts':128,'receiver':cert['receiver'],'external_error_certificate':cert}
 (P/f'cusp-marginal-{suffix}-v1.json').write_text(json.dumps(d,indent=2)+'\n');rows.append(cert)
(P/'cusp-marginal-external-errors-v1.json').write_text(json.dumps(rows,indent=2)+'\n')
print(json.dumps(rows,indent=2))
