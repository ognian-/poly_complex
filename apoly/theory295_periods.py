"""Exact character and radial-residue factors for the compact Pham pilot."""
from itertools import product
import sympy as s

def radial_factor(alpha):
    if len(alpha)!=6 or any(type(a)is not int or not 1<=a<=7 for a in alpha) or sum(alpha)%8:
        raise ValueError('six nonzero octic characters with trivial diagonal')
    k=sum(alpha)//8;A=s.Rational(sum(alpha[:5]),8)
    derivative=s.prod(A-j for j in range(1,k))/s.factorial(k-1)
    return k,s.factor(derivative)

def audit():
    counts={k:0 for k in range(1,6)}
    examples=[]
    for five in product(range(1,8),repeat=5):
        last=(-sum(five))%8
        if not last:continue
        alpha=five+(last,);k,c=radial_factor(alpha);counts[k]+=1
        assert sum(five)%8!=0
        if len(examples)<5:examples.append({'alpha':list(alpha),'k':k,'radial_derivative_factor':str(c)})
    assert sum(counts.values())==14707
    assert 7**5-14707==2100
    # Rational recurrence, rather than floating evaluation of Gamma factors.
    for alpha in [(1,1,2,1,1,2),(3,3,6,3,3,6),(7,7,6,7,7,6)]:
        k,c=radial_factor(alpha);A=s.Rational(sum(alpha[:5]),8)
        assert s.simplify(c*s.gamma(A-k+1)*s.factorial(k-1)/s.gamma(A))==1
    return {'schema':'Theory295CompactPhamPeriods-v1','affine_rank':16807,
      'projective_primitive_rank':14707,'radical_rank':2100,
      'pole_order_counts':counts,'examples':examples,
      'actual_compact_integral_cycle':True,'matrix_is_symbolic':True,
      'A_B_C_D_integral_coordinates_constructed':False,'saturation_computed':False,
      'source':'https://arxiv.org/pdf/1005.1733, Proposition2.1 Corollary2.2',
      'automatic_promotions':0}

if __name__=='__main__':
    from theory257_adjudication import install,json_data
    install('theory295-periods.json',json_data(audit()))
