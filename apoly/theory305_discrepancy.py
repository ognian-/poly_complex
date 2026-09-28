"""Actual collinear blowup coefficient moments and exact residual bounds."""
from fractions import Fraction
from itertools import combinations


def moments(values):
    if type(values) is not list or not values:
        raise ValueError('nonempty exact rational coefficient list required')
    if any(type(x) not in (int,str,Fraction) for x in values):
        raise ValueError('no floating point or boolean coefficients')
    weights=list(map(Fraction,values))
    if any(t<=0 for t in weights) or sum(weights)>=1:
        raise ValueError('positive coefficients with sum below one required')
    n=len(weights);delta=sum(weights);epsilon=sum(t*t for t in weights)
    residual=sum((a-b)**2 for a,b in combinations(weights,2))
    assert n*epsilon-delta*delta==residual>=0
    return {'N':n,'volume':str(1-epsilon),'volume_deficit':str(epsilon),
            'relative_canonical':str(delta),'canonical_pairing':str(-3+delta),
            'cauchy_residual':str(residual),'effective_support':str(delta*delta/epsilon)}


def receipt():
    left=moments(['1/5','2/5']);right=moments(['11/25','2/25'])
    assert left['volume']==right['volume']=='4/5'
    assert Fraction(left['relative_canonical'])-Fraction(right['relative_canonical'])==Fraction(2,25)
    sequence=[moments([Fraction(1,n+1)]*n) for n in (1,2,8,32,128)]
    return {'schema':'Theory305CanonicalMomentResidual-v1','same_carrier_pair':[left,right],
            'equal_weight_sequence':sequence,'fixed_support_bound':'delta²<=N*epsilon',
            'authority':'exact coefficient identities and actual surface proof; independent review pending',
            'general_special_Fujita_existence_claimed':False,'automatic_promotions':0}


if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory305-discrepancy.json',json_data(receipt()))
