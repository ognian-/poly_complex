"""Changed operational clock fixtures plus independent analytic diagnostics.

Mpmath results are diagnostics, never rigorous enclosures or theorem proof.
Sage/FLINT author callables supply separately labelled outward finite evidence.
"""
from pathlib import Path
from fractions import Fraction as Q
import sys,json
import mpmath as mp
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory367/clock-object'))
import certified_cut_v1 as Cut
import exact_ports_v1 as Ports
mp.mp.dps=45

def kap(u,b):
    real=mp.log(b)+mp.euler+(mp.exp(b)*mp.e1(b)-mp.exp(-b)*mp.ei(b))/2
    return mp.exp(-u*real)*mp.sin(u*mp.pi*(1-mp.exp(-b))/2)/mp.pi
def original_psi(s):
    b2=3*s/4
    return mp.quad(lambda x: -mp.expm1(-x)/x*b2/(x*x+b2) if x else 1,[0,1,4,16,mp.inf])
def diag():
    out=[]
    for u in [mp.mpf('1.5'),mp.mpf('3')]:
        s=mp.mpf('2');lap=mp.exp(-u*original_psi(s))
        bycut=mp.quad(lambda t:kap(u,mp.exp(t))*(mp.mpf(8)/3)*mp.exp(2*t)/(s+mp.mpf(4)/3*mp.exp(2*t)),[-40,-8,-2,0,2,8,40])
        assert abs(lap-bycut)<mp.mpf('1e-22')
        out.append(dict(u=str(u),s=str(s),original_exponent_laplace=str(lap),signed_Stieltjes_laplace=str(bycut),absolute_difference=str(abs(lap-bycut)),diagnostic_only=True))
    assert kap(mp.mpf(3),mp.mpf(2))<0
    return out

def main():
    out=dict(schema='Theory367IndependentClockControls-v1',automatic_promotions=0,diagnostics=diag(),outward_changed_fixtures=[])
    for u,x in [(Q(3,2),Q(2)),(Q(3),Q(1,2))]:
        vals,rec=Cut.clock(u,x)
        assert vals['density'].lower()>0 and 0<vals['cdf'].lower()<vals['cdf'].upper()<1
        out['outward_changed_fixtures'].append(rec)
    value,mrec=Cut.continued_mellin(Q(3,2),Q(-5,4),rmax=Q(4096,3),tolerance=Q(1,10**7))
    assert mrec['meromorphic_continuation'] and not mrec['literal_moment']
    out['changed_nonliteral_Mellin']=mrec
    out['rational_metrics']=[]
    for r in [Q(1,32),Q(1,10),Q(1,7)]:
        c2=3*r*r/(1-3*r)**2;D=1+c2/2;delta=r*r/((1+3*r)**2*(1+c2))
        metric=Ports.invariant_ceiling(r);assert Q(metric['lambda_inv_trial_upper'])==9*(1-delta)/(1-c2*c2/4)
        anchored=Ports.normal_order_bound(r);uniform=Ports.normal_order_bound(r,'uniform');assert Q(anchored['order_M'])==3*Q(uniform['order_M'])
        control=Ports.cosine_nonlumpability(r);assert Q(control['difference'])>0
        out['rational_metrics'].append(dict(r=str(r),spectral=metric,anchored=anchored,uniform=uniform,cosine=control))
    # Different spectral truncation: five frequencies, with the same lost product.
    size=5;shift=[[int(i==j+1) for j in range(size)] for i in range(size)]
    prod=[[sum(shift[i][k]*shift[j][k] for k in range(size)) for j in range(size)] for i in range(size)]
    assert prod!=[[int(i==j) for j in range(size)] for i in range(size)]
    out['five_frequency_UCP_product_hostile']=dict(shift=shift,shift_times_adjoint=prod,multiplicative=False)
    (OUT/'clock-controls-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print(json.dumps({'diagnostics':out['diagnostics'],'changed_outward_cases':[(r['u'],r['x'],r['enclosures']['density']['display']) for r in out['outward_changed_fixtures']],'changed_Mellin':mrec['answer'],'rational_metric_cases':len(out['rational_metrics'])},indent=2))
if __name__=='__main__':main()
