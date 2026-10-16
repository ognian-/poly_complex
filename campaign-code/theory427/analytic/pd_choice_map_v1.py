"""Operation-aware maps on the actual truncated PD receiver."""
from sage.all import *
from service_common_v1 import run
P=PolynomialRing(GF(3),'t');t=P.gen()
def coeffs(x):
    if type(x)is not list or not 1<=len(x)<=13 or any(type(v)is not int or not 0<=v<=2 for v in x)or(len(x)>1 and x[-1]==0):raise ValueError('canonical F3 coefficients, degree<=12 required')
    return P(x)
def evaluate(z):
    if type(z)is not dict or set(z)!={'schema','receiver','source_c','target_c','t_scale','t_shift','d_scale'}or z['schema']!='Theory427PDChoiceMapRequest-v1'or z['receiver']!='F3[t,d]/d27-Jd9-gamma3-choice':raise ValueError('exact PD receiver required')
    c1=coeffs(z['source_c']);c2=coeffs(z['target_c']);a,b,u=[z[k]for k in ['t_scale','t_shift','d_scale']]
    if any(type(v)is not int for v in [a,b,u])or a not in [1,2]or b not in [0,1,2]or u not in [1,2]:raise ValueError('invertible F3 affine/scaling map required')
    transported=P(c1(a*t+b));defect=transported-u**9*c2
    identity_complex_equal=(P.ideal(c1.derivative())==P.ideal(c2.derivative()))and(P.ideal(c1)==P.ideal(c2))
    if defect!=0:raise ValueError('gamma3 intertwining defect: '+str(defect))
    inva=GF(3)(a)**-1;invu=GF(3)(u)**-1
    assert P(c2(inva*(t-b)))-invu**9*c1==0
    return dict(schema='Theory427PDChoiceMapOutput-v1',status='PASS',request=z,map=f't -> {a}*t+{b}, d -> {u}*d',gamma3_defect=str(defect),inverse_map=f't -> {inva}*(t-{b}), d -> {invu}*d',identity_classical_filtered_complex_equal=identity_complex_equal,preserves_all_PD_operations=True,derivation='f(gamma3(d9))=c_source(a*t+b)u18*d18, gamma3_target(f(d9))=u27*c_target(t)*d18. Equality iff c_source(a*t+b)=u9*c_target(t). n2 follows from x²/2, n>=4 vanish, and scalar/additivity rules extend to all J.',operation_memory='c=1 and c=2 have identical ordinary/PD differential complexes and identical filtration ideals. Their identity map fails gamma3, but d->2d is an explicit PD isomorphism. Forgetting the operation loses the distinguished-map predicate, not abstract isomorphism of these two PD rings.',remaining='Original singular A map, Witt logarithmic coefficient-transition square, full crystalline/Nygaard/polarization/original95 and solid comparison remain. Underlying filtered deRham equality does not supply those maps.',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
