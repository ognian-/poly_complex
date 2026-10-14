"""A genuine geometric period normalizer produces a positive Fisher metric.
This is a real Euler-integral chart, not the original85-mark object map."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent;R=RealIntervalField(220)
# Import only completed callable definitions, not the parent's execution body.
ns={'__file__':str(D/'geometric_period_v1.py')};src=(D/'geometric_period_v1.py').read_text();exec(src[:src.index('P=PolynomialRing')],ns)
enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for z in [QQ(1)/9,QQ(1)/4,QQ(4)/9,QQ(3)/4]:
 vals=[R(*ns['enclosure'](z,160,j))for j in range(3)];F,Fp,Fpp=vals
 mean=3*Fp/F;second=QQ(9)/4*Fpp/F;g=second/9-(mean/3)**2
 assert g.lower()>0
 # z=a^-2, so the actual parameter metric is (dz/da)^2 g=4 z^3 g.
 rows.append(dict(z=str(z),mean_q=enc(mean),variance_q=enc(9*g),Fisher_z=enc(g),Fisher_a=enc(4*z**3*g),strict_positive=True))
out=dict(schema='Theory403GeometricPeriodFisherChart-v1',
 geometric_input='Actual C_a period afterx=t², z=a^-2: F(z)=int x^(-2/3)(1-x)^(-1/3)(1-zx)^(-1/3)dx/B(1/3,2/3).',
 normalized_density='p_z(x)=x^(-2/3)(1-x)^(-1/3)(1-zx)^(-1/3)/(B(1/3,2/3)F(z)),0<x<1,0<z<1.',
 score='S_z=(1/3)(x/(1-zx)-E_z[x/(1-zx)]).',
 metric='g_zz=E_z S_z²=Fsecond/(4F)-(Fprime/F)²>0; g_aa=4a^-6 g_zz.',
 exact_reason='Euler differentiation gives E q=3Fprime/F and E q²=(9/4)Fsecond/F; q is strictly nonconstant on a positive density, so its variance is positive.',
 checks=rows,
 connection='The actual period line also has positive Hermitian norm |I(a)|² and log derivativeIprime/I on this nonzero chart. It is distinct from the rank8 ruled coefficient metric and its global divisor extension.',
 guards=['This is a Fisher metric of a specified integral representation; changing the representation can change this metric.','It does not yet compare to the original85 marks, Work2 Gram, Cayley-Menger distances, cable state or global moduli metric.','No finite-field Witt specialization follows from a positive real metric.'],
 source='DLMF Euler integral plus conditional score/covariance calculus, executed on a genuine algebraic-family period.',automatic_promotions=0,native_ports=0)
(D/'period-metric-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('Four actual geometric-period Fisher metrics certified strictly positive')
