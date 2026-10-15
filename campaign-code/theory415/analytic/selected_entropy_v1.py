"""Selected continuous GEM entropy with an internally constructed positive normalizer."""
from sage.all import QQ, RealBallField, ComplexBallField
from pathlib import Path
import importlib.util,json,sys
D=Path(__file__).resolve().parent
spec=importlib.util.spec_from_file_location('gem414',D.parents[1]/'theory414/analytic/gem_entropy_modulus_v1.py');gem=importlib.util.module_from_spec(spec);spec.loader.exec_module(gem)
R=RealBallField(220); C=ComplexBallField(220)
def psi1():
    z=C(QQ(3)/4).sqrt()
    return (z.log()+R.euler_constant()-z.cos()*z.Ci()-z.sin()*(z.Si()-C.pi()/2)).real()
def evaluate(req):
    if type(req) is not dict or set(req)!={'schema','receiver','u','a','n'} or req['schema']!='Theory415SelectedGEMEntropyRequest-v1' or req['receiver']!='original-continuous-GEM-Gamma-selection': raise ValueError('strict original selected GEM request required')
    u,a=map(gem.rat,[req['u'],req['a']]);n=req['n']
    if not QQ(1)/64<=u<=16 or not 0<a<=8 or type(n) is not int or not 1<=n<=100000: raise ValueError('u in[1/64,16], a in(0,8], integer n1..100000 required')
    alpha=u/2; delta=alpha/(2*(1+alpha)); p=QQ(1)/4
    B,M,tv=gem.constants(alpha,delta,p); tv*= (R(alpha)/(alpha+p))**(n-1)
    z=R(u)*psi1()/2
    # P(Z>=z)>=1-exp(-z), and P(a,z)>=exp(-z)*z^a/Gamma(a+1).
    lower=(-z).exp()*z**a/R(a+1).gamma()*(1-(-z).exp())
    if not tv<=lower/2: raise ValueError('truncation does not certify the selected normalizer floor')
    ell=lower/2; eps=4*tv/ell
    ans=gem.modulus(eps,B/ell**(1+delta),M/ell,delta,p)
    def interval(x): return [str(QQ(x.lower())),str(QQ(x.upper()))]
    return {'schema':'Theory415SelectedGEMEntropyOutput-v1','status':'PASS','request':req,'actual_normalizer_lower':interval(lower),'common_limit_and_truncation_floor':interval(ell),'selected_density_L1_upper':interval(eps),'differential_entropy_error_upper':interval(ans['value']),'display':{'normalizer_lower':str(lower),'entropy_error':str(ans['value'])},'normalizer_construction':'z=u Psi(1)/2; A_a >= exp(-z) z^a/Gamma(a+1) (1-exp(-z)). A_n>=A-TV, and the checked TV<=lower/2 supplies both floors.','scope':'Actual continuous Gamma-selected GEM densities. No supplied normalizer, density, discrete Shannon or quantum entropy assumption.','automatic_promotions':0,'native_composable':False}
if __name__=='__main__':
    try:
        if len(sys.argv)!=2: raise ValueError('one request file required')
        p=Path(sys.argv[1])
        if p.stat().st_size>4096: raise ValueError('oversized request')
        print(json.dumps(evaluate(json.loads(p.read_text(),object_pairs_hook=gem.unique)),indent=2))
    except (ValueError,TypeError,KeyError) as e:
        print(json.dumps({'status':'REJECT','reason':str(e),'automatic_promotions':0}));sys.exit(2)
