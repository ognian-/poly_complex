"""Exact local companion of a guarded diffuse flat/Gamma Mellin construction."""
from fractions import Fraction as F
from math import factorial
from theory357_diffuse import fixture,receive_packet

def certificate(a='1',x='2'):
    if type(a) is not str or type(x) is not str:raise ValueError('exact canonical rational strings')
    aa,xx=F(a),F(x)
    if str(aa)!=a or str(xx)!=x or aa<=0:raise ValueError('positive gap and canonical parameters')
    packet=fixture();packet.update(a=a,x=x)
    local=receive_packet(packet)['construction'];h=F(local['gap_squared'])
    assert h==xx**4+aa**2 and h>=aa**2
    return dict(automatic_promotions=0,carrier=packet['trace'],operator=packet['operator'],
        gap_squared=str(h),uniform_gap=str(aa**2),conditional_expectation=local['matrix_unit_actions'],
        mellin_convergence='Re(s)<0',branch='positive real logarithm of H_Q',
        integer_mellin_values={str(-n):str(F(factorial(n-1),1)/h**n) for n in range(1,5)},
        fixed_zero_sector='retained E_A; Mellin applied only to F_t-E_A',
        gapless_hostile_norm='a=0: sup_x>0 exp(-x^4/t)=1 for every t>0',
        proof='theory357-discovery-followups.md',
        authority='exact rational fibre; operator Mellin identity is written spectral analysis',
        positive_heat_FoxH_supplied=False,full_forcing_supplied=False)
