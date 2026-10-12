from common_v1 import *
def run(d):
 strict(d,'schema delta receiver','Theory387ContactCritical-v1');de=rational(d['delta'])
 if not 0<de<=1 or d['receiver']!='closed-fixed-Heisenberg-original-Psi':raise ValueError('positive critical offset at most one')
 u=3+ri(de);h=1/ri(de).sqrt();s=u/2;pi=R.pi();C=h.sqrt()/(4*pi**ri(Q(3,2)));a=h/(4*pi);b=(h/pi).sqrt();g=pi*pi/h
 Khalf=b*R(2).sqrt()+2*a+C*R(2)**ri(Q(3,2))
 small=C/(s-ri(Q(3,2)))+a/(s-1)+b/(s-ri(Q(1,2)));large=Khalf*(-g/2).exp()*(1/g+1/g**2);Zupper=1+R(QQ(16)/9)*R(1).exp()*(small+large)
 return dict(status='checked-whole-spectrum-critical-majorant',scaling='u=3+delta, h=delta^(-1/2), 0<delta<=1',u=enc(u),h=enc(h),trace_upper=enc(Zupper),spectral_zeta_small_time_integral=enc(small),spectral_zeta_large_time_integral=enc(large),clock_bound='Psi(lambda)>=0.5log(3lambda/4)+EulerGamma; drop positive EulerGamma for the upper estimate',multiplicities='all signed central/Hermite modes and full toral lattice; zero mode retained as1',mass_loss='as delta->0, at least (2floor(sqrt(h)/(2pi sqrt(2)))+1)^2-1 toral modes have lambda<=1 and weight>=exp(-8); hence trace diverges and every fixed finite spectral set has probability tending0',original_geometric_state_map=False,global_source_isospectral_dichotomy_applies=False,automatic_promotions=0)
if __name__=='__main__':cli(run)
