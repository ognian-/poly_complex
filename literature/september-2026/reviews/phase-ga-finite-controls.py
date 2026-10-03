"""Finite guard fixtures only; no stochastic, PDE or Mellin certification."""
from fractions import Fraction as F
from itertools import product
import json
def main():
    out=[]
    a={1,3};b={2,4};p=17
    counts=[sum(1 for x in a if (t-x)%p in b) for t in range(p)]
    assert sum(counts)==len(a)*len(b)==4
    out.append({"control":"finite cyclic reflected sum","pair_mass":sum(counts),"no_wrap_positive_window":True})
    # Identical centered task pilots do not average down variance.
    for n in range(2,7):
        second=sum(F((n*x)**2,n**2) for x in [-1,1])/2
        assert second==1
    out.append({"control":"task independence","identical_pilot_average_variance":1,"independent_n_pilots_variance":"1/n"})
    good=[F(-1,4),F(1,4)];mu=sum(good)/2;penalty=F(1)
    margin=F(99,100)*min(penalty-abs(x-mu) for x in good)
    assert F(1,2)<2*margin and 2>=2*margin
    out.append({"control":"strict Huber core budget","margin":str(margin),"good_count":2,"accepted_L":"1/2","rejected_L":2})
    # Three distinct central rational lines in dimension2.
    muV=1;muLines=[-1,-1,-1];mu0=-muV-sum(muLines)
    assert mu0==2
    out.append({"control":"arrangement versus multiplicative repetitions","distinct_lines":3,"mobius_origin":2,"repeated_form_changes_N_not_arrangement":True})
    p0=F(1,5);j=0
    while 2**(j+1)*p0<=F(1,4):j+=1
    assert 2**j*p0>F(1,8) and 3*(2**j*p0)>F(1,2)
    out.append({"control":"top dyadic endpoint","maximal_J":j,"u":str(2**j*p0),"false_one_eighth_bound":True,"beta_3_gate_fails":True})
    # Uniform[-1,1] quantiles have exact gap2u.
    gaps=[2*(F(1,32)*2**j) for j in range(4)]
    energy=sum(F(2**j,1)/g**2 for j,g in enumerate(gaps))
    assert energy==480
    out.append({"control":"dyadic uniform quantiles","gaps":[str(x) for x in gaps],"inverse_squared_Delta":str(energy)})
    out.append({"control":"finite intensity Poisson band","lambda":"log(2)","empty_probability":"1/2","nonempty_probability_one":False})
    # A finite nonnegative chain with a live state and an absorbing terminal.
    K=[[F(1,2),F(1,2)],[F(0),F(0)]];h=[F(1),F(0)]
    assert [sum(K[i][j]*h[j] for j in range(2)) for i in range(2)]==[F(1,2),F(0)]
    assert sum(K[0])==1 and K[0][0]==F(1,2)
    out.append({"control":"untransformed terminal","full_one_step_mass":1,"live_only_mass":"1/2","terminal_h":0})
    for N in range(5):
        exponents=list(range(-1,N+1))
        maxdepth=len(exponents)
        assert maxdepth==N+2
        for j in exponents:
            factors=[1-F(2)**(lam-j) for lam in exponents]
            value=F(1)
            for x in factors:value*=x
            assert value==0
    out.append({"control":"dilation annihilator","tested_N":[0,1,2,3,4],"deepest_argument":"x/alpha^(N+2)","printed_N_window_insufficient":True})
    eps=F(1,10);residual_exponent=4*(F(1,2)+eps/3)-(2+eps)
    assert residual_exponent==eps/3>0
    out.append({"control":"bootstrap radius exponent","residual_power":str(residual_exponent),"smallness_not_implied":True})
    gammas=[F(1,4),F(1,2),F(3,4)]
    assert [1-2*g>0 for g in gammas]==[True,False,False]
    assert all(1+g>0 for g in gammas)
    out.append({"control":"Euler profile coefficients","gammas":[str(g) for g in gammas],"swirl_decay_positive":[True,False,False],"swirl_free_q_decay_positive":True})
    print(json.dumps({"schema":"SeptemberFiniteGuardControls-v1","phase":"PhaseGA","controls":out,"authority":"exact finite fixtures only","automatic_promotions":0,"native_checker_calls":0},indent=2))
if __name__=="__main__":main()

