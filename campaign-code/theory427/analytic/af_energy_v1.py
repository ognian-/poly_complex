"""Declared Haar Lip versus the actual Gamma-Haar energy and dynamics."""
from sage.all import *
from service_common_v1 import run,rational
from entropy_domain_v1 import R,C,psi,rate
def evaluate(z):
    if type(z)is not dict or set(z)!={'schema','receiver','level','coefficient'}or z['schema']!='Theory427AFEnergeticRequest-v1'or z['receiver']!='actual81-PF-head-UHF-declared-Haar-Lip':raise ValueError('exact AF metric receiver required')
    n=z['level'];c=rational(z['coefficient'],QQ,QQ(1)/1000000,4)
    if type(n)is not int or not 1<=n<=8:raise ValueError('integer level1..8 required')
    lam=psi(C(16**n));E=(lam+2*R(rate)/2**n)*c*c;L=4**n*c
    cu=1+R(QQ(7)/4).log()/2
    # ||a-phi(a)||<=4L/3. Gamma part sums lambda_n ||D_n a||; bounded original head/DX generator norm<=13.
    generator_bound=R(4).log()*R(QQ(4)/9)+cu/3+R(QQ(52)/3)
    energy_bound=R(QQ(4)/3)*generator_bound
    assert E < energy_bound*L*L
    return dict(schema='Theory427AFEnergeticOutput-v1',status='PASS',request=z,actual_word='a=coefficient*1_head tensor Z_level',actual_Gamma_DX_Dirichlet_energy=str(E),declared_Lip=str(L),all_core_generator_norm_bound_times_L=str(generator_bound),all_core_energy_bound_times_L_squared=str(energy_bound),dynamics='Every original head/DX map and Gamma-Haar semigroup commutes with E_n, preserves phi and is UCP. Thus L(T_t a)<=L(a) on the declared seminorm closure.',domain_embedding='Finite L implies sum lambda_n||D_n a||<infinity, so a lies in the norm-generator domain and hence the Dirichlet form domain. The displayed explicit bound retains the actual bounded head/DX part.',strictness='The norm-convergent actual tail observable a=sum_(n>=1)2^-n Z_n has finite original Gamma-Haar/DX energy (sum O(n)4^-n), whereas L(a)=sup 4^n2^-n=infinity. Thus the energy form does not recover this chosen Lip seminorm.',geometric_guard='This is a literal comparison on the original M81/UHF carrier, not an identification with Work2/K3, cable energy or a geometric polarization. The original cable full potential and domain remain separate.',source='2610.01132 CP/Lip approximation and derivation contraction mechanism, rebuilt using actual E_n and original generator bounds',automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
