"""A genuine positive trace-spectral receiver for unequal-slope Mellin packets."""
import sympy as s
from theory287_mellin import rational
from theory292_mellin import unequal_slope,pole_jet
from theory257_adjudication import install,json_data

def gamma_power(value):
    if type(value)is not dict or set(value)!={'shape','power','terms','time','coefficient','receiver'}:raise ValueError('exact gamma spectral fields')
    if value['coefficient']!='Q' or value['receiver']!='gamma-multiplication-positive-trace':raise ValueError('named positive trace receiver only')
    a,nu,t=map(rational,(value[k] for k in ('shape','power','time')));N=value['terms']
    if not s.Rational(1,2)<=a<=2 or not s.Rational(1,2)<=nu<=2 or t<=0:raise ValueError('shape,power in[1/2,2], time>0')
    if type(N)is not int or not 1<=N<=3:raise ValueError('literal1..3 terms')
    terms=[{'exponent':str((a+n)/nu),'coefficient':str((-1)**n*s.gamma((a+n)/nu)/(s.factorial(n)*nu*s.gamma(a)))} for n in range(N)]
    bound=s.gamma((a+N)/nu)/(s.factorial(N)*nu*s.gamma(a))*t**(-(a+N)/nu)
    return {'schema':'Theory293GammaSpectralCertificate-v1','input':value,
      'spectral_CDF':'lowergamma(a,lambda^(1/nu))/Gamma(a)',
      'Mellin_heat':'Gamma(s)*Gamma(a-nu*s)/Gamma(a); 0<Re(s)<a/nu',
      'trace_rank':1,'kernel_trace_rank':0,'spectral_power_exponent':str(a/nu),
      'determinant':str(s.exp(nu*s.polygamma(0,a))),
      'large_time_terms':terms,'absolute_remainder_bound':str(bound),
      'remainder_scope':'all real time>0; Taylor remainder of exp(-lambda)',
      'subfactor_or_group_Laplacian_identification':False,'L2_torsion_constructed':False,
      'automatic_promotions':0}

def example():return {'shape':'1','power':'1/2','terms':3,'time':'2','coefficient':'Q','receiver':'gamma-multiplication-positive-trace'}

def build():
    checks=[]
    for a in (s.Rational(1,2),s.Integer(1),s.Integer(2)):
      for nu in (s.Rational(1,2),s.Integer(1),s.Integer(2)):
       for n in range(3):
        # Independent Taylor coefficients of density versus signed crossed residues.
        direct=(-1)**n*s.gamma((a+n)/nu)/(s.factorial(n)*nu*s.gamma(a))
        residue=-pole_jet(1,1,1,nu,a,n)/s.gamma(a)
        assert s.simplify(direct-residue)==0
        checks.append({'shape':str(a),'power':str(nu),'n':n,'coefficient':str(direct)})
    # Elementary client nu=1: generalized binomial coefficients at infinity.
    for a in (s.Rational(1,2),s.Integer(1),s.Integer(2)):
        for n in range(3):assert s.simplify(s.gamma(a+n)/s.gamma(a)-s.rf(a,n))==0
    transfer=unequal_slope({'p':1,'q':1,'walls':3,'left_slope':'1','right_slope':'1/2',
      'relative_shift':'1','log_real':'0','log_imag_pi':'0','truncation':'2','branch':'supplied-log','coefficient':'Q'})
    install('theory293-mellin.json',json_data({'schema':'Theory293Mellin-v1','receiver':gamma_power(example()),
      'residue_Taylor_checks':checks,'actual_contour_transfer':transfer,'trace_normalization':'divide parent Gamma packet by Gamma(shape)',
      'sources':['https://dlmf.nist.gov/5.9.E1','https://dlmf.nist.gov/2.5'],
      'automatic_promotions':0}));print('PASS27 independent residue/Taylor checks and positive spectral receiver')
if __name__=='__main__':build()
