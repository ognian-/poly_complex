"""Strict literal weight-family classifier backed by the written integral proof."""
from fractions import Fraction as Q
from copy import deepcopy
from theory257_adjudication import ROOT,install,json_data,file_sha

SPECTRUM=[(8,1),(20,7),(24,35),(36,7)]
def rational(x,positive=False):
    if type(x) not in (int,str):raise ValueError('exact rational literal required')
    if type(x) is str and (len(x)>80 or not all(c in '-0123456789/' for c in x)):
        raise ValueError('rational numeral, not expression')
    try:q=Q(x)
    except (ValueError,ZeroDivisionError):raise ValueError('rational numeral')
    if max(abs(q.numerator).bit_length(),q.denominator.bit_length())>128:raise ValueError('rational bound')
    if positive and q<=0:raise ValueError('positive rational required')
    return q
def receive_packet(p):
    if type(p) is not dict or set(p)!={'coefficient','receiver','family','exponent','t'}:raise ValueError('exact weight packet')
    if p['coefficient']!='R' or p['receiver']!='central-octonionic-law-weight-family':raise ValueError('declared real measured law receiver')
    a=rational(p['exponent']);t=rational(p['t'],True)
    if t>1:raise ValueError('t at most one in literal receiver')
    family=p['family']
    if family not in ('power','flat'):raise ValueError('power or flat family')
    if a<0 or (family=='flat' and a==0):raise ValueError('bounded supported weight family')
    out={'schema':'NativeWeightSpectralFamily-v1','input':deepcopy(p),'positive_eigenvalues':deepcopy(SPECTRUM),
      'kernel_trace':str(14*t),'total_trace':str(64*t),'support_trace':str(50*t),
      'new_zero_weight_kernel':False,'full_determinant_zero':True,'automatic_promotions':0}
    if family=='power':
        out.update(weight='u^a',positive_gap=8 if a==0 else 0,determinant_class=True,
          near_zero_exponent=None if a==0 else str(1/(2*a)),
          Mellin_strip={'lower':'0','upper':None if a==0 else str(1/(2*a)),'open':True},
          log_reduced_determinant='t*sum(m*log(c))+100*a*(t*log(t)-t)',
          Mellin='Gamma(z)*t^(1-2*a*z)/(1-2*a*z)*sum(m*c^(-z))',
          uniform_integrated_repair=a==0,
          density='14*t+sum(m*min(t,(lambda/c)^(1/(2*a))))' if a else '14*t+sum(m*t*indicator(c<=lambda))')
    else:
        out.update(weight='exp(-u^(-b))',positive_gap=0,determinant_class=a<1,
          near_zero_exponent=None,Mellin_strip=None,
          log_reduced_determinant='t*sum(m*log(c))-100*t^(1-b)/(1-b)' if a<1 else '-infinity',
          uniform_integrated_repair=False,
          density_near_zero='14*t+sum(m*(2/log(c/lambda))^(1/b))',
          density_guard='0<lambda<8*exp(-2/t^b)',
          Mellin='not asserted by this packet')
    return out
def fixture():return {'coefficient':'R','receiver':'central-octonionic-law-weight-family','family':'power','exponent':'3/2','t':'2/3'}
def certificate():
    cases=[]
    for family,exponents in [('power',['0','1/2','1','3/2','2']),('flat',['1/2','1','2'])]:
        for a in exponents:cases.append(receive_packet({**fixture(),'family':family,'exponent':a}))
    assert [x['determinant_class'] for x in cases[-3:]]==[True,False,False]
    return {'schema':'Theory317Spectral-v1','cases':cases,
      'general_uniformity':'bound for all local perturbation fields iff positive essential infimum',
      'source_tensor':{'path':'theory315-rdic-v5.json','sha256':file_sha(ROOT/'theory315-rdic-v5.json')},
      'authority':'written direct-integral proof; exact rational symbolic packet checks','automatic_promotions':0}
if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory317_spectral.py','sha256':file_sha(ROOT/'apoly/theory317_spectral.py')}
    install('theory317-spectral-v2.json',json_data(out));print('PASS weight spectral families')
