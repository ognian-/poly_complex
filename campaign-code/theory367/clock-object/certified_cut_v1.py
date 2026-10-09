#!/usr/bin/env python3
"""Finite outward original-clock certificates; all mathematical proofs separate.
Run with the recorded absolute-path Sage exec recipe. Writes only in HERE.
"""
from pathlib import Path
import json, time
from sage.all import QQ, RealIntervalField, RealBallField, ComplexBallField, NaN
HERE=Path(__file__).resolve().parent
PREC=160
RF=RealIntervalField(PREC); RB=RealBallField(PREC); CB=ComplexBallField(PREC)


def enclosure(v):
    z=RF(v)
    return {"lower_rational":str(z.lower().exact_rational()),
            "upper_rational":str(z.upper().exact_rational()),"display":str(z),
            "precision_bits":PREC}


def real_enclosure(z):
    if not z.real().is_finite() or not z.imag().is_finite() or not z.imag().contains_zero():
        raise ArithmeticError("nonfinite or non-real quadrature; no certificate")
    return RF(z.real())


def cut_b(b,u,analytic=False):
    # Ei and E1 are both holomorphic on Re b>0. Never ignore branch guards.
    if not b.real()>0:
        return CB(NaN)
    B=b.log(analytic=analytic)+CB(RB.euler_constant())+(b.exp()*b.exp_integral_e(1)-(-b).exp()*b.Ei())/2
    return (-CB(u)*B).exp()*(CB(u)*CB.pi()/2*(1-(-b).exp())).sin()/CB.pi()


def integrate_log_b(func,lo,hi,tolerance,eval_limit=20000):
    lo,hi,tolerance=map(QQ,(lo,hi,tolerance))
    if not 0<lo<hi or not tolerance>0 or type(eval_limit) is not int or eval_limit<1:
        raise ValueError("positive ordered cutoff/tolerance and finite positive budget required")
    count=[0]
    def wrapped(t,analytic):
        count[0]+=1
        return func(t.exp(),analytic)
    cuts=[lo]
    while cuts[-1]<hi:
        cuts.append(min(hi,2*cuts[-1]))
    z=CB(0)
    for left,right in zip(cuts,cuts[1:]):
        z+=CB.integral(wrapped,CB(left).log(),CB(right).log(),
             abs_tol=RB(tolerance/(len(cuts)-1)),rel_tol=RB(tolerance),
             eval_limit=eval_limit,depth_limit=30,use_heap=True)
    return real_enclosure(z),count[0]


def clock(u,x,bmin=QQ(1)/2**24,bmax=8,tolerance=QQ(1)/10**10,eval_limit=20000):
    u,x,bmin,bmax,tolerance=map(QQ,(u,x,bmin,bmax,tolerance))
    if u<=0 or x<=0 or not 0<bmin<bmax or bmax<1 or tolerance<=0:
        raise ValueError("original clock requires u,x>0,0<bmin<bmax,bmax>=1,tolerance>0")
    beta=u/2;rlo=4*bmin*bmin/3;rhi=4*bmax*bmax/3
    # Proven global small-cut bound and large-cut bound, not asymptotic guesses.
    Ks=RF(u)*RF(u).exp()*RF(3).sqrt()/4
    Kl=(RF(u)/2).exp()*RF(QQ(4)/3)**RF(beta)/RF.pi()
    damp=(-RF(x*rhi)).exp()
    errors={"density":Ks*RF(QQ(2)/3)*RF(rlo)**RF(QQ(3)/2)+Kl*RF(rhi)**(-RF(beta))*damp/RF(x),
      "derivative":Ks*RF(QQ(2)/5)*RF(rlo)**RF(QQ(5)/2)+Kl*RF(rhi)**(-RF(beta))*(RF(rhi)/RF(x)+1/RF(x*x))*damp,
      "survival":2*Ks*RF(rlo).sqrt()+Kl*RF(rhi)**(-RF(beta)-1)*damp/RF(x)}
    vals={};calls={}
    for name,power,factor in [('density',2,QQ(8)/3),('derivative',4,-QQ(32)/9),('survival',0,QQ(2))]:
        def fun(b,analytic,power=power,factor=factor):
            return CB(factor)*b**power*cut_b(b,u,analytic)*(-CB(QQ(4)*x/3)*b*b).exp()
        z,n=integrate_log_b(fun,bmin,bmax,tolerance,eval_limit)
        e=errors[name].upper()
        if u<2:
            if name=='derivative':z=RF((z-RF(e)).lower(),z.upper())
            else:z=RF(z.lower(),(z+RF(e)).upper())
        else:z=RF((z-RF(e)).lower(),(z+RF(e)).upper())
        vals[name]=z;calls[name]=n
    vals['cdf']=1-vals['survival']
    if vals['density'].lower()>0:
        vals['score']=vals['derivative']/vals['density']
        weight=1-(-RF(x)).exp();wp=(-RF(x)).exp()
        vals['a1_selected_score']=wp/weight+vals['score']
    result={'schema':'Theory367FiniteOriginalCutCertificate-v1','u':str(u),'x':str(x),
       'bmin':str(bmin),'bmax':str(bmax),'tolerance':str(tolerance),'eval_limit':eval_limit,
       'positive_rate_mixture':u<2,'signed_cut_for_all_u':True,'original_law_unchanged':True,
       'finite_gamma_substitution':False,'automatic_promotions':0,
       'callback_evaluations':calls,'tail_absolute_error_bounds':{k:enclosure(v) for k,v in errors.items()},
       'enclosures':{k:enclosure(v) for k,v in vals.items()},
       'proof_authority':'Separate receiver-local cut proof; this receipt trusts Sage/FLINT outward balls',
       'random_sampler':False,'analytic_native_theorem':False}
    return vals,result


def psi(s,R=32,tolerance=QQ(1)/10**12,eval_limit=20000):
    s,R,tolerance=map(QQ,(s,R,tolerance))
    if s<0 or R<=0 or tolerance<=0:raise ValueError('s>=0 and positive R,tolerance required')
    if s==0:return RF(0),{'exact_zero':True,'s':'0'}
    b2=3*s/4
    def f(t,analytic):
        return (-t).hypergeometric([1],[2])*CB(b2)/(t*t+CB(b2))
    z=real_enclosure(CB.integral(f,0,R,abs_tol=RB(tolerance),rel_tol=RB(tolerance),eval_limit=eval_limit))
    tail=(1+RF(b2/(R*R))).log()/2
    answer=z+RF(((1-(-RF(R)).exp())*tail).lower(),tail.upper())
    return answer,{'schema':'Theory367FiniteOriginalPsiCertificate-v1','s':str(s),'R':str(R),
      'tail':enclosure(tail),'quadrature':enclosure(z),'answer':enclosure(answer),
      'exact_tail_sandwich':'(1-exp(-R))/2 log(1+3s/(4R^2)) <= tail <= 1/2 log(1+3s/(4R^2))',
      'automatic_promotions':0,'source_backend':'Sage/FLINT ComplexBallField integral with entire 1F1 removable-endpoint representation'}


def continued_mellin(u,w,rmin=QQ(1)/2**40,rmax=QQ(1024)/3,tolerance=QQ(1)/10**8,eval_limit=30000):
    u,w,rmin,rmax,tolerance=map(QQ,(u,w,rmin,rmax,tolerance))
    beta=u/2;r0=QQ(16)/3
    if not 0<u<2 or not -beta-1<w<QQ(1)/2 or w in [-beta,QQ(-1)] or not 0<rmin<r0<rmax:
        raise ValueError('thin time, declared extended strip, nonpole and positive ordered rates required')
    gamma=CB(w+1).gamma();A=(-CB(u)*CB(RB.euler_constant())).exp()*CB(QQ(4)/3)**CB(beta)/CB.pi()
    k=A*(CB.pi()*CB(beta)).sin()
    def integrand(b,analytic,subtract=False):
        if not b.real()>0:return CB(NaN)
        logr=CB(QQ(4)/3).log()+2*b.log(analytic=analytic)
        kap=cut_b(b,u,analytic)
        if subtract:kap-=k*(-CB(beta)*logr).exp()
        return 2*kap*(-CB(w)*logr).exp()
    blo=RF(RB(QQ(3)*rmin/4).sqrt()).lower().exact_rational()
    bhi=RF(RB(QQ(3)*rmax/4).sqrt()).upper().exact_rational()
    low,n0=integrate_log_b(lambda b,a:integrand(b,a),blo,QQ(2),tolerance,eval_limit)
    high,n1=integrate_log_b(lambda b,a:integrand(b,a,True),QQ(2),bhi,tolerance,eval_limit)
    center=RF(gamma.real())*(low+high+RF((k*CB(r0)**(-CB(beta+w))/CB(beta+w)).real()))
    Ks=RF(u)*RF(u).exp()*RF(3).sqrt()/4
    tail0=Ks*RF(rmin)**(RF(QQ(1)/2-w))/RF(QQ(1)/2-w)
    cutoff_b=RF(QQ(3)*rmax/4).sqrt()
    Bfloor=cutoff_b.lower().exact_rational()
    # Sharper actual-u omitted-tail coefficient, valid for every b>=Bfloor>=2.
    remainder_coefficient=RF(QQ(4)/3)*(RF(3*u/(Bfloor*Bfloor))).exp()*(3*RF(u)+RF(beta)*RF.pi()*RF(Bfloor*Bfloor)*(-RF(Bfloor)).exp())
    tail1=RF(A.real())*remainder_coefficient*RF(rmax)**(-RF(beta+1+w))/RF(beta+1+w)
    err=abs(RF(gamma.real()))*(tail0+tail1)
    ans=RF((center-err).lower(),(center+err).upper())
    literal=-beta<w<QQ(1)/2
    return ans,{'schema':'Theory367FiniteMeromorphicMellinCertificate-v1','u':str(u),'w':str(w),
        'rmin':str(rmin),'rmax':str(rmax),'extended_strip':f'{-beta-1}<Rew<1/2',
        'literal_moment':literal,'meromorphic_continuation':not literal,'positive_real_power_branch':True,
        'poles_excluded':['-u/2','-1'],'first_logarithmic_right_remainder_solved':False,
        'answer':enclosure(ans),'tail_absolute_error':enclosure(err),
        'compact_low_bracket_integral':enclosure(low),
        'compact_high_subtracted_integral':enclosure(high),
        'omitted_tail_remainder_coefficient':enclosure(remainder_coefficient),
        'callback_evaluations':n0+n1,'automatic_promotions':0,'random_sampler':False}


def main():
    started=time.monotonic();cases=[]
    for u,x in [(1,QQ(1)/4),(1,1),(1,4),(4,1)]:
        vals,receipt=clock(u,x)
        assert vals['density'].lower()>0
        assert 0<vals['cdf'].lower()<vals['cdf'].upper()<1
        cases.append(receipt)
    p,pr=psi(1);A=1-(-p).exp();assert A.lower()>0
    m,mr=continued_mellin(1,-QQ(3)/4)
    failures=[]
    for arg in [(0,1),(-1,1),(1,0)]:
        try:clock(*arg)
        except ValueError:failures.append(list(arg))
        else:raise AssertionError('invalid clock accepted')
    for arg in [(3,-QQ(3)/4),(1,-QQ(1)/2),(1,-1)]:
        try:continued_mellin(*arg)
        except ValueError:failures.append([str(x) for x in arg])
        else:raise AssertionError('invalid Mellin receiver accepted')
    out={'schema':'Theory367PracticalClockOperationalReceipt-v1','automatic_promotions':0,
      'cases':cases,'original_Psi_1':pr,'a1_u1_normalizer':enclosure(A),
      'continued_Mellin':mr,'hard_rejections':failures,'elapsed_seconds':time.monotonic()-started,
      'native_checker_calls_in_prospective_source':0,'proof_is_not_kernel_verified':True}
    (HERE/'operational-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n')
    print('PASS finite original-law one-dimensional density/CDF/score, all-u signed case, practical Psi and nonliteral continued Mellin')
    print('elapsed seconds:',round(out['elapsed_seconds'],3))
    for c in cases:print('u=',c['u'],'x=',c['x'],c['enclosures']['density']['display'],c['enclosures']['cdf']['display'])
    print('Psi(1)',p,'a1 normalizer',A,'continued Mellin(1,-3/4)',m)

if __name__=='__main__':main()
