"""Exact finite checks for source-native guards; not analytic theorem proofs."""
from math import isqrt
from fractions import Fraction
from theory257_adjudication import install, json_data


def rank_one(t,d):
    if type(t) is not int or t <= 0 or t % 2 or type(d) is not int or d < 5:
        raise ValueError('positive even norm and integer degree at least five')
    bound=2*(d-2)
    count=lambda norm:2*isqrt(bound//norm)
    rows=[]
    for p in range(2,isqrt(t)+1):
        if any(p%q==0 for q in range(2,isqrt(p)+1)):continue
        if t%(p*p)==0 and (t//(p*p))%2==0:
            rows.append({'prime':p,'overlattice_norm':t//(p*p),
                         'before':count(t),'after':count(t//(p*p))})
    return {'norm':t,'degree':d,'threshold':bound,'prime_extensions':rows,
            'd_saturated':all(r['after']>r['before'] for r in rows),
            'full_geometric_eligibility_certified':False}


def receipt():
    positive,negative=rank_one(24,8),rank_one(56,8)
    assert positive['d_saturated'] and not negative['d_saturated']
    data=[]
    for n in [1,2,3,8,32,128,1024]:
        t=Fraction(1,n+1);vol=1-n*t*t;can=n*t
        assert 1-n*t>0 and vol>0 and can==1-t
        assert 0<1-vol<Fraction(1,n)
        data.append({'centers':n,'coefficient':str(t),'volume':str(vol),
                     'relative_canonical':str(can),'canonical_pairing':str(-3+can)})
    frobenius=[]
    def mul(a,b,p):return (a[0]*b[0]%p,(a[0]*b[1]+a[1]*b[0])%p)
    for p in (2,3,5,7):
        v=(1,0)
        for _ in range(p):v=mul(v,(0,1),p)
        assert v==(0,0) and (0,1)!=(0,0)
        frobenius.append({'p':p,'epsilon_nonzero':True,'epsilon_to_p':list(v)})
    return {'schema':'Theory304FiniteSourceReceivers-v1','rank_one':[positive,negative],
      'fujita_sequence':data,'fujita_limits':{'volume':'1','relative_canonical':'1','canonical_pairing':'-2'},
      'alpha_p':frobenius,'authority':'written geometric proof and finite rational checks; source H1 identification separate',
      'special_Fujita_existence_refuted':False,'automatic_promotions':0}

if __name__=='__main__':
    install('theory304-source-receivers.json',json_data(receipt()))
    print('PASS rank-one and dual-number guards; native volume/discrepancy sequence')
